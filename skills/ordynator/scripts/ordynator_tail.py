"""Where did a lane stop? Reads one lane's transcript by its agent id (written in its plan's meta line as `agent <id>`).

  python ordynator_tail.py <agentId> --state   one line: killed by a limit / finished / idle Xm / active (for Ordynator)
  python ordynator_tail.py <agentId>           the state, the launch prompt, its last words, its last 12 actions and the
                                               files it edited that are still uncommitted (for the recovering lane)

Transcripts live in ~/.claude/projects/<project>/<session>/subagents/agent-<id>.jsonl (kept cleanupPeriodDays, 30 by default)."""
import glob, json, os, subprocess, sys, time
from datetime import datetime


def find(aid):
    hits = glob.glob(os.path.join(os.path.expanduser("~"), ".claude", "projects", "*", "*", "subagents", f"agent-{aid}*.jsonl"))
    if len(hits) != 1:
        sys.exit(f"ordynator_tail: {len(hits)} transcripts match agent '{aid}' (need exactly 1)")
    return hits[0]


def short(name, inp):
    for k in ("file_path", "command", "pattern", "description", "prompt"):
        if k in inp:
            return f"{name} {str(inp[k]).splitlines()[0][:110]}"
    return name


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    path = find(a[0])
    meta = {}
    try:
        meta = json.load(open(path[:-6] + ".meta.json", encoding="utf-8"))
    except Exception:
        pass
    prompt, last_text, acts, edited, last_ts, killed = "", "", [], [], None, None
    for raw in open(path, encoding="utf-8"):
        try:
            e = json.loads(raw)
        except Exception:
            continue
        if e.get("timestamp"):
            last_ts = e["timestamp"]
        msg = e.get("message") or {}
        if e.get("type") == "user" and not prompt and isinstance(msg.get("content"), str):
            prompt = msg["content"].splitlines()[0][:300]
        if e.get("type") != "assistant":
            continue
        if e.get("apiError"):
            info = (e.get("apiErrorParams") or {}).get("rate_limit_info") or {}
            r = info.get("resetsAt")
            killed = f"killed: {e['apiError']} ({info.get('rateLimitType', '?')}" + \
                     (f", resets {datetime.fromtimestamp(r).strftime('%H:%M')})" if r else ")")
            continue
        killed = None  # a later real turn means it went on after the error
        for c in msg.get("content") or []:
            if c.get("type") == "text" and c["text"].strip():
                last_text = c["text"].strip()
            elif c.get("type") == "tool_use":
                acts.append(short(c.get("name", "?"), c.get("input") or {}))
                fp = (c.get("input") or {}).get("file_path")
                if c.get("name") in ("Edit", "Write") and fp and fp not in edited:
                    edited.append(fp)
    age = (time.time() - datetime.fromisoformat(last_ts.replace("Z", "+00:00")).timestamp()) / 60 if last_ts else 1e9
    if killed:
        state = killed
    elif meta.get("finished") and last_text.startswith("STATUS"):
        state = "finished: " + last_text.splitlines()[0]
    elif age < 10:
        state = f"active {age:.0f}m ago (a live lane: leave it alone)"
    else:
        state = f"stopped without a report, idle {age:.0f}m"
    print(f"STATE {state}")
    if "--state" in a:
        return
    print(f"PROMPT {prompt}")
    print(f"LAST WORDS {last_text[:600]}")
    print("LAST ACTIONS")
    for x in acts[-12:]:
        print(f"  {x}")
    dirty = []
    for fp in edited:
        try:
            out = subprocess.run(["git", "-C", os.path.dirname(fp) or ".", "status", "--porcelain", "--", fp],
                                 capture_output=True, text=True, timeout=20).stdout.strip()
        except Exception:
            out = "?"
        if out:
            dirty.append(fp)
    print("UNCOMMITTED " + (", ".join(dirty) if dirty else "none (everything it edited is committed)"))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
