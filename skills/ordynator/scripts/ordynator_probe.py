"""Quota probe and watch for Ordynator.

  python ordynator_probe.py                          one reading: `5h 41% (resets in 2h 10m) · week 9% (...) · limit none`
  python ordynator_probe.py --codex                    one Codex reading, no Claude fallback
  python ordynator_probe.py --watch [--target M]
        run with run_in_background, once per run: every 5 min it reads the quota and counts the running lanes itself
        (ordynator_tail.running_lanes: every repo and session, the quota is one pool), so launches and finished lanes
        never need a restart. Silent while nothing needs doing; exits with one line (the reading + a verdict) when
        the lane limit drops below the running lanes (STOP), or, with --target (parked lanes after a soft stop), when
        the limit allows more than run now and fewer than M run (LAUNCH). Ends by itself after 5h10m.

The Claude reading comes from ~/.claude/ordynator_usage.json when it is under 4 min old (the status line writes it for free),
otherwise from one tiny Haiku call (`claude -p`, stream-json rate_limit_event, ~5-10 s), which refreshes the file.
Lane limit (reference/quota.md): 5h <70% none · 70-80% 2 · 80-90% 1 · >=90% 0; week <80% none · 80-90% 1 · >=90% 0;
the lower wins; unknown never throttles. 'none' = no quota cap: Ordynator's own caps (3 planned, 5 with USER) hold."""
import json, os, subprocess, sys, tempfile, time

PATH = os.path.join(os.path.expanduser("~"), ".claude", "ordynator_usage.json")
FRESH_S, EVERY_S, LIFE_S = 240, 300, 5 * 3600 + 600
NONE = 99


def codex_windows(snapshot):
    """Match by duration, since the order and available windows can vary."""
    out = {}
    for key in ("primary", "secondary"):
        window = snapshot.get(key)
        if not isinstance(window, dict):
            continue
        duration, used = window.get("windowDurationMins"), window.get("usedPercent")
        if type(used) not in (int, float) or not 0 <= used <= 100:
            continue
        name = "five_hour" if duration == 300 else "seven_day" if duration == 10080 else None
        if name:
            reset = window.get("resetsAt")
            if type(reset) is not int or not 0 < reset < 253402300800:
                reset = None
            out[name] = {"used_percentage": used, "resets_at": reset}
    return out


def codex_usage():
    """Read the signed-in Codex CLI's account limits. No model turn or Claude cache."""
    import shutil
    import threading

    exe = shutil.which("codex.exe" if os.name == "nt" else "codex")
    if not exe:
        raise RuntimeError("Codex CLI missing from PATH")
    with subprocess.Popen([exe, "app-server"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL, cwd=tempfile.gettempdir(),
                          creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)) as server:
        def send(**message):
            server.stdin.write(json.dumps(message).encode() + b"\n")
            server.stdin.flush()

        def result(request_id):
            for raw in server.stdout:
                reply = json.loads(raw)
                if reply.get("id") != request_id:
                    continue
                if "error" in reply:
                    raise RuntimeError("Codex rejected " + ("initialize" if request_id == 1 else "rateLimits/read"))
                return reply.get("result") or {}
            raise RuntimeError("Codex app-server timed out or exited")

        # Local reads took under a second. Allow for a slow network.
        deadline = threading.Timer(15, server.kill)
        deadline.start()
        try:
            send(id=1, method="initialize", params={"clientInfo": {"name": "ordynator", "version": "1.0"}})
            result(1)
            send(method="initialized", params={})
            send(id=2, method="account/rateLimits/read")
            windows = codex_windows(result(2).get("rateLimits") or {})
            if not windows:
                raise RuntimeError("no Codex 5h or weekly limit available")
            return windows
        finally:
            deadline.cancel()
            if server.poll() is None:
                server.terminate()


def probe():
    try:
        r = subprocess.run(
            ["claude", "-p", "ok", "--model", "haiku", "--output-format", "stream-json",
             "--verbose", "--no-session-persistence"],
            capture_output=True, text=True, encoding="utf-8", timeout=90, cwd=tempfile.gettempdir(),
            shell=(os.name == "nt"))
    except Exception:
        return None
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
        return None

    def conv(k):
        v = win.get(k)
        if not isinstance(v, dict) or v.get("utilization") is None:
            return None
        return {"used_percentage": round(v["utilization"] * 100, 1), "resets_at": v.get("resetsAt")}
    out = {"five_hour": conv("five_hour"), "seven_day": conv("seven_day"), "written_at": int(time.time())}
    tmp = PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(out, f)
    os.replace(tmp, PATH)
    return out


def usage():
    try:
        with open(PATH, encoding="utf-8") as f:
            u = json.load(f)
        if time.time() - u.get("written_at", 0) < FRESH_S and (u.get("five_hour") or u.get("seven_day")):
            return u
    except Exception:
        pass
    return probe()


def pct(u, k):
    v = (u or {}).get(k)
    return v.get("used_percentage") if isinstance(v, dict) else None


def limit(u):
    """The most lanes the quota allows (NONE = no quota cap)."""
    lim = NONE
    f, w = pct(u, "five_hour"), pct(u, "seven_day")
    if f is not None:
        lim = min(lim, 0 if f >= 90 else 1 if f >= 80 else 2 if f >= 70 else NONE)
    if w is not None:
        lim = min(lim, 0 if w >= 90 else 1 if w >= 80 else NONE)
    return lim


def line(u):
    if not u:
        return "unknown · limit none"

    def part(k, name):
        v = u.get(k)
        if not isinstance(v, dict) or v.get("used_percentage") is None:
            return f"{name} ?"
        s, r = f"{name} {v['used_percentage']}%", v.get("resets_at")
        if r:
            m = max(0, int(r - time.time())) // 60
            s += f" (resets in {m // 60}h {m % 60:02d}m)" if m >= 60 else f" (resets in {m}m)"
        return s
    lim = limit(u)
    return f"{part('five_hour', '5h')} · {part('seven_day', 'week')} · limit {'none' if lim == NONE else lim}"


def watch(target):
    assert target is None or target >= 0, "--target must be a number >= 0"
    from ordynator_tail import running_lanes
    end = time.time() + LIFE_S
    while time.time() < end:
        u, running = usage(), running_lanes()
        lim = limit(u)
        if u and lim < running:
            print(f"{line(u)} · STOP {running - lim} lane(s): {running} running, limit {lim}")
            return
        if u and target is not None and running < target and lim > running:
            print(f"{line(u)} · LAUNCH up to {min(lim, target) - running} lane(s)")
            return
        time.sleep(EVERY_S)
    print(f"{line(usage())} · watch ended after 5h10m: start a new one if lanes still run")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    if "--codex" in a or os.environ.get("CODEX_THREAD_ID"):
        if a not in ([], ["--codex"]):
            sys.exit("Codex: use --codex alone and wait for agents between readings")
        try:
            windows = codex_usage()
        except (RuntimeError, ValueError, OSError, AttributeError) as error:
            reason = str(error) if isinstance(error, RuntimeError) else type(error).__name__
            print(f"{line(None)} ({reason})")
            sys.exit(1)
        reset = windows.get("five_hour", {}).get("resets_at")
        print(line(windows) + (f" · 5h reset UTC {time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(reset))}" if reset else ""))
    elif "--watch" in a:
        assert "--running" not in a, "--running is gone: the watch counts running lanes itself"
        watch(int(a[a.index("--target") + 1]) if "--target" in a else None)
    else:
        print(line(usage()))
