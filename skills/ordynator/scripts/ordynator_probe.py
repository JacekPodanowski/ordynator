"""Reads the current 5h / weekly usage with one tiny Haiku call (`claude -p`, stream-json rate_limit_event)
and writes ~/.claude/ordynator_usage.json in the same format as ordynator_usage.py. Prints one line.
Usage: python <ordynator skill>/scripts/ordynator_probe.py   (takes ~5-10 s; on any error prints 'unknown' and leaves the file alone)"""
import json, os, subprocess, sys, tempfile, time

def main():
    try:
        r = subprocess.run(
            ["claude", "-p", "ok", "--model", "haiku", "--output-format", "stream-json",
             "--verbose", "--no-session-persistence"],
            capture_output=True, text=True, encoding="utf-8", timeout=90, cwd=tempfile.gettempdir(), shell=(os.name == "nt"))
    except Exception:
        print("unknown"); return
    win = None
    for line in r.stdout.splitlines():
        try:
            ev = json.loads(line)
        except Exception:
            continue
        if ev.get("type") == "rate_limit_event":
            w = (ev.get("rate_limit_info") or {}).get("unifiedWindows")
            if w:
                win = w
    if not win:
        print("unknown"); return
    def conv(k):
        v = win.get(k)
        if not isinstance(v, dict) or v.get("utilization") is None:
            return None
        return {"used_percentage": round(v["utilization"] * 100, 1), "resets_at": v.get("resetsAt")}
    out = {"five_hour": conv("five_hour"), "seven_day": conv("seven_day"), "written_at": int(time.time())}
    path = os.path.join(os.path.expanduser("~"), ".claude", "ordynator_usage.json")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(out, f)
    os.replace(tmp, path)
    p = lambda k: "?" if not out[k] else f"{out[k]['used_percentage']}%"
    def left(k):
        r = (out[k] or {}).get("resets_at")
        if not r:
            return ""
        m = max(0, int(r - time.time())) // 60
        return f" (resets in {m // 60}h {m % 60:02d}m)" if m >= 60 else f" (resets in {m}m)"
    print(f"5h {p('five_hour')}{left('five_hour')} · week {p('seven_day')}{left('seven_day')}")

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
