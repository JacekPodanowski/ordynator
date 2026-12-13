# Launching lanes and keeping the run going

Which lanes start, the launch prompt, the first-wave table and ETA, what to do on each lane report, collisions,
retries, what may go on the owner's list, and how commands for the owner are written.

## Launch
**Every lane that is Ready with no unmet `Needs`, of any priority** (priority only sets the order; max 5 at once, the
rest start as slots free), in **one message**, `run_in_background: true`, `subagent_type: ordynator-lane`
(if that type is not found, use `general-purpose` with prompt prefix "Read the ordynator-lane.md agent file (path in the ordynator SKILL.md) and follow
its body as your rules."). Prompt, one line:
`Lane A. Plan: TODO/Now/SHIP_PLAN.md. Repo: <path>. Other lanes now: B (files …), Q (files …).`
**Long plans run in legs.** Count the plan's open stages (top-level `- [ ]` items under Stages; an old plan's
`Task N` counts the same, its sub-checkboxes do not): 1-5 → one lane; more → legs of about 5 (6-10: 2 legs,
11-15: 3, 16+: 4, split evenly at a stage boundary). The prompt gets `Stages: 1-5.`; each leg is a fresh lane (A1, A2…),
launched the moment the previous leg reports `leg-done`. Why (measured on 27 real lanes, 2026-12-13): a fresh lane
starts at 60-100k context, a long one drags 250-430k through every turn; splitting the long ones cut their cost 21-29%,
re-reads included.
Set the plan's status to `Running` + `lane: A` and the table cell to `running`; commit those cells by pathspec.
Lane Q (QUICK) may influence other plans: `prepare` already reviewed it (`ordynator-prepare/reference/quick-inbox.md`, step 9); if QUICK.md changed since `Prepared:`, re-review before launching Q. Q uses the same agent; its plan is `TODO/QUICK.md` and it ticks only its own items.
First wave: show only a real markdown table written directly in the chat (NOT inside a code block, with a header
separator row, so it renders as a table), then one ETA line:

Agents are launched:

| Lane | Plan | Stages | Time |
|---|---|---|---|
| A | SHIP_PLAN | 5 | ~40m |
| Q | QUICK | 3 | ~15m |

ETA: ~40m (longest running lane; lanes with `Needs` add their own time after the lane they wait for)

ETA = the longest chain (a lane plus the lanes that `Needs` it). Lanes run in parallel, never added by priority level.

## While running
No polling, no chat. On a lane report: `git log -1` to check the commit exists, set the cell to `done <sha>`
(`partly`/`stopped` as reported; `leg-done` → launch the next leg), launch what became ready. Any lane whose `Needs` is now done starts at once, whatever its
priority; waiting plans (brainstorm/owner) block nothing.
- **"How is it going?"**: read the meta line of each running plan; answer one real markdown table (not in a code block): Lane, Plan, Stages left, ~Time left. Nothing else.
- **Collisions** are settled by the lanes (rule: first holder keeps the file; the owner's own session always keeps it). `partly`
  because of waiting → relaunch after the other lane is done.
- **Turn cap:** a lane stops at 300 turns (`maxTurns`, real lanes: median 36, peak 226) and comes back marked partial: launch
  a fresh leg for the rest (never resume: that keeps the big context); it does not count as the retry.
- **One retry:** a failed lane is relaunched once with the failure text; then the plan is `Waiting` and the reason goes
  into `TODO/FOR_YOU.md` (what, why, smallest action).
- Lane `FOR OWNER` items → `FOR_YOU.md` too.
- **What may go on the owner's list:** only a login, a secret, a paid/legal consent, a real decision, or
  looking at the result with their own eyes (a visual "does it feel right" check). **Never** tests, builds, scripts,
  Docker/service restarts or "run these commands": an acceptance stage (e.g. "Stage 11") is run by an agent. Docker is
  paused or a test fails? Fix it or start it yourself (try two ways), and if it truly cannot be done, park the
  *blocker* (e.g. "unpause Docker Desktop"), never the test commands.
- **Commands for the owner match their shell** (your CLAUDE.md says which). Each command is a
  full path or starts from the repo root, one code block per command, tested to parse.

## Finished lanes
- When a lane finishes its plan it sets the plan `Done` (`PLAN_FORMAT.md`). The `ORDYNATOR_PLAN.md` row says `done <sha>`.

## Mistakes to avoid
Doing a task yourself · polling · reading code or full reports · launching a non-Ready plan · holding back a ready lane for priority, file overlap or unknown quota (lanes settle file collisions themselves) ·
pushing from a lane · chatting while lanes work.
