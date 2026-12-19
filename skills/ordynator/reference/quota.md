# Quota: how many lanes may run

The reading, the lane limit, the 5-minute watch, stopping lanes by priority, the soft stop and the reset.
`ordynator-quick` uses the same rules.


## Reading
`python <ordynator skill>/scripts/ordynator_probe.py` prints `5h 72% (resets in 1h 05m) · week 31% (resets in …) ·
limit 2`. It reads the status line's file (`~/.claude/ordynator_usage.json`) when it is under 4 minutes old, else makes
one tiny Haiku call (~5-10 s). Show this line whenever you report the quota.


## The lane limit (every lane counts: planned, USER and Q)

| 5h used | Week used | Lanes at most |
|---|---|---|
| < 70% | < 80% | no quota cap: 3 planned, up to 5 with USER lanes |
| 70-80% | — | 2 |
| 80-90% | 80-90% | 1 |
| ≥ 90% | ≥ 90% | 0: soft stop |

The lower of the two windows wins. Unknown quota never throttles (Claude Code waits and continues at a limit).
**Per-run cap (optional):** the owner may say "stop at 60% of 5h" for one run: an extra soft stop at that number for
that window, kept in the session, never written into this skill; it ends with the run.


## When to read it
- **Right before every launch** (a first wave, a next leg, a relaunch, a USER lane): one reading decides how many start.
  Not after a lane report as such: the next launch reads it anyway.
- **Every 5 minutes while lanes run, by the watch.** Start it once, right after the first launch, with
  `run_in_background`: `python <ordynator skill>/scripts/ordynator_probe.py --watch`. It counts the running lanes
  itself each time (every `ordynator-lane` transcript with no report, not killed, written in the last 30 min, in any
  repo or session: the quota is one pool), so launches and finished lanes need no restart. It stays silent while
  nothing needs doing and ends with one line only when you must act: `STOP n` (then start a new one after the stops),
  or after 5h10m. Keep exactly one; stop it (`TaskStop`) at the end of the run.
  Don't use a timer or ScheduleWakeup instead — the watch wakes you only when something changed — so your context lasts
  the whole run.


## Stopping lanes: by priority, one by one
When the limit drops below the lanes running, stop the **lowest** lane first: the last running row of the run table
(the table is in priority and plan order); USER lanes go last. The important plans then finish whole instead of every
plan moving a bit and stopping halfway. `SendMessage` it: "finish your current stage, commit by pathspec what is
finished and tested, leave nothing half-edited, mark Progress, report `partly`". Wait for its report before stopping
the next. Never kill a lane mid-edit. Its row goes back to `ready`; when the limit allows, it relaunches as a fresh leg (a new
`**Lane:**` agent id) from its first unticked stage.


## Soft stop and the reset
- **Soft stop** (≥ 90% or the per-run cap): no new lanes; stop the running ones as above. The last 10% is the owner's.
- **5h soft stop:** start the watch with `--watch --target <lanes you want>` (ready lanes up to 3, plus USER lanes); it
  ends with `LAUNCH up to n` after the reset.
  Say it in one line: "Quota 91%. Lanes parked, I continue after the reset at 14:32. A good moment to /compact."
- **Weekly soft stop:** end the run with the report (the reset is days away).
