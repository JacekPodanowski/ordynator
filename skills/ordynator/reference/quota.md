# Quota: how many lanes may run

The probe, the 5h and weekly lane limits, a per-run cap, stopping lanes smoothly, the soft stop and the reset timer.
`ordynator-quick` uses the same rules.

First run `python <ordynator skill folder>/scripts/ordynator_probe.py` (one tiny Haiku call, ~5 s, prints `5h 41% · week 9%`): at the
start of the run and after every lane report, before launching anything. It writes `~/.claude/ordynator_usage.json`
(`five_hour`/`seven_day` `.used_percentage`, `written_at`, epoch seconds); read that. If the probe prints `unknown`,
fall back to the file, and treat one older than 15 min or missing as unknown.
- **5h lane limit:** < 65%: normal (max 5 lanes). ≥ 65%: max 3. ≥ 75%: max 2. ≥ 85%: max 1.
- **Per-run quota cap (optional):** the owner may set a cap for one run only ("stop at 60% of 5h", "stop at
  50% weekly"). It is an order for this run, never a change to this skill: keep it in the session, do not edit the skill. A cap
  works as an extra soft stop (the rules below) at that percentage for that window, on top of the normal limits; when both
  apply, the lower one wins. It ends with the run; the next run uses the normal limits unless they set a cap again.
  The probe also prints the time left until each window resets (`5h 83.0% (resets in 1h 05m) · week 42.0% (resets in ...)`);
  always show that in the quota line you report.
- **Check every 5 minutes:** while lanes run and no agent has finished in the last 5 minutes, run the
  probe again (use a 5-minute wait, e.g. `ScheduleWakeup`/Monitor, never a tight poll) and re-apply the limit above.
- **Over the limit: stop agents one by one, smoothly.** If more lanes run than the limit allows, pick the lane that is
  least far along (or the least blocking), `SendMessage` it: "finish or park the current step safely, commit by pathspec what
  is finished and tested, leave nothing half-edited, mark Progress honestly, report in 3 lines". Wait for its report before
  stopping the next, until the count fits. Never kill an agent mid-edit. Set the stopped plan back to Ready (or `partly`) in
  the table. When the quota drops below the limit again, relaunch lanes up to the limit.
- **Weekly lane limit:** < 80%: up to 5 lanes. 80% to 90%: max 3. The effective limit is the lower of the
  5h limit and the weekly limit.
- **Soft stop at ≥ 90% (5h or weekly), or at the per-run cap:** no new lanes or tasks; running lanes finish their current
  task and report (stop them one by one as above). After a 5h soft stop use the reset timer below.
- Unknown: do NOT throttle. Launch every ready lane anyway (up to 5 at once); Claude Code waits and continues on a limit.
  Unknown quota is never a reason to hold a lane back. Never ask the owner whether to launch.
- **Adjust the plan at the start and after every agent:** probe the quota first thing at the start of
  the run and size the first wave from it (same re-plan as below, before any lane launches). Then each time any lane or helper finishes, probe the quota before
  doing anything else, then re-plan from the new number: how many lanes to start now, which to start first (shortest or
  most-blocking), which to defer, and whether to tell running lanes to stop. Write the new numbers and the decision as one
  line in the `ORDYNATOR_PLAN.md` run table. No fixed schedule: the latest probe decides.
- **After a 5h soft stop: set a timer for the reset and continue by itself.** Read `five_hour.resets_at`
  from `~/.claude/ordynator_usage.json`, schedule the wake-up for that time plus 1 minute (`ScheduleWakeup`, delay clamped to
  60-3600 s; if the reset is further away, chain wake-ups of up to 3600 s), and say it in the chat in one short message, for
  example: "Quota 91%. All lanes parked. Waiting for the 5h reset, I continue at 14:32. This is a good moment to compact
  (/compact)." Use the local clock time of the reset. When the timer fires: probe, then relaunch lanes up to the limit and
  carry on. Weekly soft stop: end with a report (the weekly reset is too far away to wait for).
