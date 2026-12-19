"""Where did a lane stop? Reads lane transcripts and sums them up; it never resumes or changes anything.

  python ordynator_tail.py <agentId> --state   one line: killed by a limit / finished / stopped / active (for Ordynator)
  python ordynator_tail.py <agentId>           the state, the launch prompt, its last words, its last 12 actions and the
                                               files it edited that are still uncommitted (for the lane that takes over)
  python ordynator_tail.py --killed [--repo <path>] [--hours 48]
        every ordynator lane that died without a report: agent id, lane and plan, why, uncommitted files. A project
        run passes its repo (only its own lanes); North Star mode passes none (every repo).

The agent id is in the plan's meta line (`**Lane:** A2 · agent <id>`). Transcripts live in
~/.claude/projects/<project>/<session>/subagents/agent-<id>.jsonl (kept cleanupPeriodDays, 30 by default)."""
import glob, json, os, subprocess, sys, time
from datetime import datetime

ROOT = os.path.join(os.path.expanduser("~"), ".claude", "projects", "*", "*", "subagents")


def find(aid):
    hits = glob.glob(os.path.join(ROOT, f"agent-{aid}*.jsonl"))
    if len(hits) != 1:
        sys.exit(f"ordynator_tail: {len(hits)} transcripts match agent '{aid}' (need exactly 1)")
    return hits[0]


def short(name, inp):
    for k in ("file_path", "command", "pattern", "description", "prompt"):
        if k in inp:
            return f"{name} {str(inp[k]).splitlines()[0][:110]}"
    return name


def meta_of(path):
    try:
        return json.load(open(path[:-6] + ".meta.json", encoding="utf-8"))
    except Exception:
        return {}


def read(path):
    meta = meta_of(path)
    r = dict(prompt="", last_text="", acts=[], edited=[], last_ts=None, killed=None, handback=None)
    for raw in open(path, encoding="utf-8"):
        try:
            e = json.loads(raw)
        except Exception:
            continue
        if e.get("timestamp"):
            r["last_ts"] = e["timestamp"]
        msg = e.get("message") or {}
        if e.get("type") == "user" and not r["prompt"] and isinstance(msg.get("content"), str):
            r["prompt"] = msg["content"].splitlines()[0][:300]
        if e.get("type") != "assistant":
            continue
        if e.get("apiError"):
            info = (e.get("apiErrorParams") or {}).get("rate_limit_info") or {}
            t = info.get("resetsAt")
            r["killed"] = f"killed: {e['apiError']} ({info.get('rateLimitType', '?')}" + \
                          (f", resets {datetime.fromtimestamp(t).strftime('%H:%M')})" if t else ")")
            continue
        r["killed"] = None  # a later real turn means it went on after the error
        for c in msg.get("content") or []:
            if c.get("type") == "text" and c["text"].strip():
                r["last_text"] = c["text"].strip()
            elif c.get("type") == "tool_use":
                inp = c.get("input") or {}
                if c.get("name") == "SubagentHandback":  # the lane's report went back to its Ordynator
                    r["handback"] = next((str(v) for v in inp.values() if isinstance(v, str) and v.strip()), "report")
                r["acts"].append(short(c.get("name", "?"), inp))
                fp = inp.get("file_path")
                if c.get("name") in ("Edit", "Write") and fp and fp not in r["edited"]:
                    r["edited"].append(fp)
    ts = r["last_ts"]
    age = (time.time() - datetime.fromisoformat(ts.replace("Z", "+00:00")).timestamp()) / 60 if ts else 1e9
    if r["killed"]:
        r["state"], r["dead"] = r["killed"], True
    elif r["handback"] or (meta.get("finished") and "STATUS" in r["last_text"]):
        rep = (r["handback"] or r["last_text"]).strip().splitlines() or ["report"]
        r["state"], r["dead"] = "finished: " + rep[0][:120], False
    elif age < 10:
        r["state"], r["dead"] = f"active {age:.0f}m ago (a live lane: leave it alone)", False
    else:
        r["state"], r["dead"] = f"stopped without a report, idle {age:.0f}m", True
    return r


def uncommitted(files):
    dirty = []
    for fp in files:
        try:
            out = subprocess.run(["git", "-C", os.path.dirname(fp) or ".", "status", "--porcelain", "--", fp],
                                 capture_output=True, text=True, timeout=20).stdout.strip()
        except Exception:
            out = "?"
        if out:
            dirty.append(fp)
    return dirty


def norm(p):
    return os.path.normcase(os.path.normpath(p.replace("/c/", "C:/", 1) if p.startswith("/c/") else p)).rstrip("\\/")


def in_repo(prompt, repo):
    if not repo:
        return True
    i = prompt.find("Repo: ")
    if i < 0:
        return False
    return norm(prompt[i + 6:].split(" ")[0].rstrip(".,")) == norm(repo)


def killed(hours, repo):
    since = time.time() - hours * 3600
    found = 0
    for path in sorted(glob.glob(os.path.join(ROOT, "agent-*.jsonl")), key=os.path.getmtime):
        if os.path.getmtime(path) < since or meta_of(path).get("agentType") != "ordynator-lane":
            continue
        r = read(path)
        if not r["dead"] or not in_repo(r["prompt"], repo):
            continue
        found += 1
        aid = os.path.basename(path)[6:-6]
        dirty = uncommitted(r["edited"])
        print(f"{aid} · {r['state']} · {r['last_ts'][:16].replace('T', ' ')} UTC")
        print(f"  {r['prompt'][:160]}")
        print(f"  uncommitted: {len(dirty)}" + (f" ({', '.join(os.path.basename(f) for f in dirty)})" if dirty else ""))
    where = f" in {repo}" if repo else " in all repos"
    print(f"{found} dead lane(s){where}, last {hours} h" if found else f"no dead lanes{where}, last {hours} h")


def running_lanes(window_min=30):
    """Ordynator lanes running now, in any repo or session (the quota is one pool): no report, not killed by a
    limit, transcript written in the last `window_min` minutes (a lane inside a long test run writes nothing for a
    while, so the window is wider than read()'s 10-minute 'active')."""
    since = time.time() - window_min * 60
    n = 0
    for path in glob.glob(os.path.join(ROOT, "agent-*.jsonl")):
        if os.path.getmtime(path) < since or meta_of(path).get("agentType") != "ordynator-lane":
            continue
        r = read(path)
        if not r["killed"] and not r["state"].startswith("finished"):
            n += 1
    return n


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "--killed":
        opt = lambda k, d: a[a.index(k) + 1] if k in a else d
        killed(int(opt("--hours", 48)), opt("--repo", None))
        return
    r = read(find(a[0]))
    print(f"STATE {r['state']}")
    if "--state" in a:
        return
    print(f"PROMPT {r['prompt']}")
    print(f"LAST WORDS {r['last_text'][:600]}")
    print("LAST ACTIONS")
    for x in r["acts"][-12:]:
        print(f"  {x}")
    dirty = uncommitted(r["edited"])
    print("UNCOMMITTED " + (", ".join(dirty) if dirty else "none (everything it edited is committed)"))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
