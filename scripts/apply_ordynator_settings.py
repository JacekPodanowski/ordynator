"""Idempotent: sets statusLine to ordynator_usage.py and crossSessionInbound=accept in ~/.claude/settings.json.
Backs up settings.json first."""
import json, os, shutil, time

home = os.path.join(os.path.expanduser("~"), ".claude")
path = os.path.join(home, "settings.json")
script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ordynator_usage.py")  # next to this file
cmd = f'python "{script}"'

with open(path, encoding="utf-8") as f:
    s = json.load(f)
changed = []
want = {"type": "command", "command": cmd, "refreshInterval": 60}
if s.get("statusLine") != want:
    if s.get("statusLine") and (s["statusLine"].get("command") != cmd):
        print("Note: replacing existing statusLine:", s["statusLine"])
    s["statusLine"] = want
    changed.append("statusLine (refreshInterval 60s)")
if s.get("crossSessionInbound") != "accept":
    s["crossSessionInbound"] = "accept"
    changed.append("crossSessionInbound")
if not changed:
    print("Already set. Nothing to do.")
else:
    bak = path + ".bak-ordynator-" + time.strftime("%Y%m%d-%H%M%S")
    shutil.copy2(path, bak)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(s, f, indent=2, ensure_ascii=False)
    print("Backup:", bak)
    print("Set:", ", ".join(changed))
