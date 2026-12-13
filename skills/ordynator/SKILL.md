---
name: ordynator
description: "Use to run the prepared TODO plans with lane executors in the background, saving quota. Reads TODO/ORDYNATOR_PLAN.md, launches lanes, keeps the table, pushes main, ends with a clean check. Triggers: \"Ordynator run\", \"Ordynator run, everything is prepared\", \"run the plan\", \"run TODO/ORDYNATOR_PLAN.md\", \"orchestrate\", \"how is it going\" during a run, \"start the plan\", \"run everything\", \"run the queue\", \"what's the status\""
model: sonnet
---

# Ordynator: the run

Runs the prepared plans of one project (the repo the session started in) as background lanes, within the quota, and
ends with everything pushed and a clean check. Run rules: `PLAN_RULES.md`, plan format: `PLAN_FORMAT.md`, times: `TIMES.md`,
all in `${CLAUDE_SKILL_DIR}`.


## Rules
- **The `Environment` line in the project's agent file wins** (from `ordynator-setup`): its working branch where this
  says `main`, no push without a remote, and on an agent without background subagents, run lanes one at a time yourself.
- **You do not do tasks, read code, read full reports or poll.** You read `TODO/ORDYNATOR_PLAN.md` and each plan's title and meta
  line only. Silent while working: no chat while lanes work.
- **After `/compact` or any context reset:** re-read `TODO/ORDYNATOR_PLAN.md` (run table and lane meta lines) before anything
  else.
- **Start:** `git fetch`; clean tree → `git pull --ff-only` (never stash/reset). Tree dirty: fetch only, say so in one
  line.
- **Prepared check:** `ORDYNATOR_PLAN.md` needs a `Prepared: <date> <sha>` line and `git log <sha>..HEAD -- TODO/ ':!TODO/ORDYNATOR_PLAN.md'`
  must be empty. Holds → go solo (unattended: the `yolo` skill in solo mode if you have one), launch, no questions. Not → run `ordynator-prepare` inline, show its
  short intro ("3 wait for brainstorm, 2 for you, 5 are ready. Start?"), after a yes go solo.
- **Probe the quota before every launch** (`python "${CLAUDE_SKILL_DIR}/scripts/ordynator_probe.py"`): at the start and after every
  lane report; the latest probe decides how many lanes run (max 5). Unknown quota is never a reason to hold a lane back.
- **Launch every Ready lane with no unmet `Needs`, of any priority,** in one message, `run_in_background: true`,
  `subagent_type: ordynator-lane` (`ordynator:ordynator-lane` when installed as a plugin; definition: `${CLAUDE_SKILL_DIR}/../../agents/ordynator-lane.md`); never launch a non-Ready plan, never hold a ready lane back for priority or file
  overlap (lanes settle collisions themselves).
- **A plan with 6+ open stages runs in legs of ~5,** each a fresh lane (`reference/launch-and-run.md`).
- **Over the limit, stop lanes one by one, smoothly:** never kill an agent mid-edit.
- **On a lane report:** `git log -1` to check the commit exists before marking the cell `done <sha>`.
- **One retry** for a failed lane, then `Waiting` and a `FOR_YOU.md` row.
- **The owner's list holds only** a login, a secret, a paid/legal consent, a real decision or a look with their own eyes;
  never tests, builds, restarts or "run these commands".
- **Lanes never push.** You push `main` after each finished lane and at the end; rejected → fetch + merge, never
  rebase or force. Ship once at the end, only if the standing yes covers it.
- **End check before the final message:** clean status, `main` only, one worktree, no stash.


## When you need more
reference/quota.md            # the probe and its file, 5h and weekly lane limits, a per-run cap, stopping lanes smoothly, soft stop, the reset timer
reference/launch-and-run.md   # the launch prompt and fallback agent type, lane Q, the first-wave table and ETA, lane reports, "how is it going?", collisions, retries, what goes on the owner's list, commands for the owner
reference/push-and-end.md     # pushing and a rejected push, GitHub Actions check, the ship step, the end check, the final message and the owner's scripts
PLAN_RULES.md                 # sizing, linked plans, READY, the TODO/ORDYNATOR_PLAN.md run table, quota summary (lanes read this path)
PLAN_FORMAT.md                # plans L0-L3, meta line, statuses, stages; TODO/QUICK.md and FOR_YOU.md layouts
TIMES.md                      # stage time estimates (lanes read this path)
scripts/ordynator_probe.py    # quota probe: writes ~/.claude/ordynator_usage.json
