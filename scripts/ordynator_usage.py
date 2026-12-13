"""Status line script: reads the statusline JSON on stdin, writes rate limits to
~/.claude/ordynator_usage.json, prints one short line."""
import json, os, sys, time

def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        data = {}
    rl = (data or {}).get("rate_limits") or {}
    out = {
        "five_hour": rl.get("five_hour"),
        "seven_day": rl.get("seven_day"),
        "written_at": int(time.time()),
    }
    path = os.path.join(os.path.expanduser("~"), ".claude", "ordynator_usage.json")
    try:
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(out, f)
        os.replace(tmp, path)
    except Exception:
        pass
    def pct(k):
        v = out.get(k)
        p = v.get("used_percentage") if isinstance(v, dict) else None
        return "?" if p is None else f"{round(p)}%"
    print(f"5h {pct('five_hour')} · week {pct('seven_day')}")

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
