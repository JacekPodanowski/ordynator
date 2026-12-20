# Launching lanes and keeping the run going

Which lanes start, the launch prompt, the first-wave table and ETA, what to do on each lane report, collisions,
retries, what may go on the owner's list, and how commands for the owner are written.

## Launch
**Every lane that is Ready with no unmet `Needs` at the highest priority still open** (strict priority,
`PLAN_RULES.md` §3: Medium waits until every High plan is Done or truly blocked, Low waits for Medium; free slots stay
empty rather than take lower work; lane Q is exempt. At most the quota limit at once, max 3 planned, the rest of that
level start as slots free), together. Claude Code uses `run_in_background: true`, `subagent_type: ordynator-lane` (`ordynator:ordynator-lane` as a plugin; definition
`agents/ordynator-lane.md` two levels above this skill;
if that type is not found, use `general-purpose` with prompt prefix "Read the ordynator-lane.md agent file (path above) and follow
its body as your rules."). Prompt, one line:
`Lane A1. Plan: TODO/Now/SHIP_PLAN.md. Repo: <path>. Stages: 1-2. Other lanes now: B (files …), Q (files …).`
Set the Claude Agent call’s `model:` to the leg’s model (`opus` (GPT Astra)/`sonnet` (GPT Sol); effort stays the agent's medium).
**Plans run in legs.** The plan's `Legs` table (above its Goal) is the order: each leg a fresh lane (A1, A2…) on its
model, launched the moment the previous leg reports `leg-done`, with no check of your own (the next leg re-runs the
handover `Verify:` itself; your context stays small for a long run). No `Legs` table: count the open stages
(top-level `- [ ]` items under Stages; an old plan's `Task N` counts the same): 1-5 → one lane on the meta `Model`;
more → legs of about 5 split evenly at a stage boundary. Why (measured on 27 real lanes, 2026-12-13): a fresh lane
starts at 60-100k context, a long one drags 250-430k through every turn; splitting the long ones cut their cost 21-29%,
re-reads included.
Set the plan's status to `Running`, its meta line's `**Lane:** A2 · agent <agentId>` (the id the Agent call returns)
and the table cell to `running`; commit those cells by pathspec. The agent id is how a later Ordynator finds the lane
if this run dies (`## Recovering a dead run` below).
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
No polling, no chat. On a lane report: `git log -1` to check the commit exists, set the cell to `done <sha>`, push
`main`, and append ` · 5h a→b% · Nm` to the `1 · done` the lane wrote in the plan's Legs cell (the 5h quota at the
leg's launch and now, latest reading, Claude uses `~/.claude/ordynator_usage.json`; the minutes it ran; `alone` if no
other lane ran meanwhile; `TIMES.md` is calibrated from these), committed by pathspec
(`partly`/`stopped` as reported; `leg-done` → launch the next leg), launch what became ready (a quota reading first).
Any lane whose `Needs` is now done starts at once if its priority level is open (`PLAN_RULES.md` §3); truly blocked plans
(brainstorm, waiting for the owner) hold no level back. Higher work became Ready while a lower lane runs: soft-stop the
lower lane (the quota reference, "Stopping lanes") and launch the higher one.
- **USER lanes** (the owner's order mid-run): add a row `USER1 | <what> | high | <model> | — | ~time | running`, launch
  with the prompt `Lane USER1. Task: <the owner's words, verbatim>. Repo: <path>. Other lanes now: …` (a plan path
  instead when the work has one), on Sonnet (GPT Sol) unless the work needs Opus (GPT Astra) (`PLAN_RULES.md` §1). Its report is handled
  like any lane's.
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

## Recovering a dead run
Claude Code only. The script only reads and sums up; a dead lane is never resumed, a fresh lane takes over its leg.
**At the start of every run**, one summary of the lanes that died without a report in the last 48 h:
`python <ordynator skill>/scripts/ordynator_tail.py --killed --repo <repo root>` (project mode: only this repo's lanes;
North Star mode: no `--repo`, every repo). Per line: agent id, lane and plan, why it died, uncommitted files. A plan
from it that is not `Done` relaunches its open leg as below; one already finished by a later lane is skipped.
**A plan still `Running`** with an agent id not of this run: `ordynator_tail.py <agentId> --state` (one line):
- `active Nm ago` → another session still runs it: leave it.
- `killed: usage_limit_reached …`, `stopped without a report` or the transcript is gone → relaunch that leg as a fresh
  lane, its prompt ending `Recover: python "<ordynator skill>/scripts/ordynator_tail.py" <agentId>` (full path): the
  lane reads the tail itself and finishes the dead lane's uncommitted work first. Not counted as the retry.
- `finished: STATUS …` → handle it as a normal report.

Don't resume the old agent or the old Ordynator session — its context is cold, so its first turn re-buys 70-250k at
cache-write price and every later turn drags it — instead a fresh lane picks up from the plan, git and the tail.

## Finished lanes
- When a lane finishes its plan it sets the plan `Done` (`PLAN_FORMAT.md`). The `ORDYNATOR_PLAN.md` row says `done <sha>`.

## Mistakes to avoid
Doing a task yourself · polling · reading code or full reports · launching a non-Ready plan · launching a lower priority while a higher plan is still open, or filling a free slot with it · holding back a ready lane of the open level for file overlap or unknown quota (lanes settle file collisions themselves) ·
pushing from a lane · chatting while lanes work.
