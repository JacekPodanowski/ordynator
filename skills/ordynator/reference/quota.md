# Quota and lane control

Use your runtime throughout, including Quick. These instructions override tool examples elsewhere.
Read before each launch wave (including retries and USER) and every five minutes during work.
Show the probe line when reporting usage. Record the latest 5h reading per leg, ? if unavailable.

## Shared limits
Count every lane, including Q and USER. Take the lowest limit across both windows and available slots.
Unknown usage adds no cap. Keep up to three planned lanes, five total with USER. Break ties in board order.

| Used | 5h | Week |
|---|---|---|
| <70% | unrestricted | unrestricted |
| 70–<80% | 2 | unrestricted |
| 80–<90% | 1 | 1 |
| ≥90% | 0 | 0 |

An owner's run-specific cap (e.g. 60% of 5h) adds a soft stop for that window this run only.
Over limit or higher priority ready: stop the last running row first, USER last, Q exempt from priority only.
Message one at a time: "Finish your current stage, test and commit finished work by pathspec, leave no partial
edits, update Progress, report partly." Wait for its report before the next stop. Never kill mid-edit.
Mark ready and relaunch fresh from the first unticked stage when eligible.

At zero slots from quota, park all lanes. Weekly stop ends the run with a report. For 5h, tell the owner
the reset time, wait and recheck before relaunch. Reserve the last 10% for the owner.

## Codex
- Run `python "<ordynator folder>/scripts/ordynator_probe.py" --codex` using the signed-in CLI.
  Request access if sandboxed. Never use Claude's cache, watch, transcripts or fallback.
- `list_agent_models` once. Opus (GPT Astra), Sonnet (GPT Sol), Haiku (GPT Luna).
  Pass the latest available non-legacy family ID to `spawn_agent`, unique name, `fork_turns="none"`,
  `reasoning_effort="medium"` for every subagent. If unavailable omit the model ID and disclose.
- Send the usual prompt, project rules, claims and absolute role path
  (`~/.claude/agents/ordynator-lane.md` or package `agents/ordynator-lane.md`). Tell agents to follow its body. The
  coordinator alone updates the board and pushes. Reserve room for Q. Count helpers against free slots. Serialize overlapping writes.
- Track this run's IDs via `list_agents`. Use `wait_agent` until reports or the next check (remaining ms).
  Keep the deadline across reports. Soft-stop with `send_message`. At 5h stop use `clock.sleep`
  until reset (five minutes if unknown), recheck on wake and wait again if still capped. Requires an open session.
- On restart check live owners, commits and checked stages. Leave live or uncertain claims alone.
  Give confirmed interrupted work to fresh agents with remaining stages and paths. Preserve edits.

## Claude Code
- Recover via `scripts/ordynator_tail.py --killed --repo <repo>` (omit repo in North Star mode).
- `python "<ordynator folder>/scripts/ordynator_probe.py"` reads `~/.claude/ordynator_usage.json`
  from the status line if under four minutes old, else one Haiku (GPT Luna) call (~5–10s).
- After launch run one probe with `--watch`, `run_in_background: true`. It counts unreported, unkilled
  lane transcripts active within 30 minutes across repos and sessions. No timers or polling.
  On `STOP n` use `SendMessage`, then restart the watch. Renew after 5h10m if needed.
- Parked for 5h: suggest `/compact`, replace watch with `--watch --target <desired lanes>`,
  wait for `LAUNCH up to n`. Stop the watch with `TaskStop` at run end.
