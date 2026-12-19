---
name: ordynator
description: "Use to run the prepared TODO plans with lane executors in the background, saving quota. Reads TODO/ORDYNATOR_PLAN.md, launches lanes, keeps the table, pushes main, ends with a clean check. Triggers: \"Ordynator run\", \"Ordynator run, everything is prepared\", \"run the plan\", \"run TODO/ORDYNATOR_PLAN.md\", \"orchestrate\", \"how is it going\" during a run, \"start the plan\", \"run everything\", \"run the queue\", \"what's the status\", \"write a handoff\", \"handoff\""
model: sonnet
---

# Ordynator: the run

Runs the prepared plans of one project (the repo the session started in) as background lanes, within the quota, and
ends with everything pushed and a clean check. Paths below are in `${CLAUDE_SKILL_DIR}`.


## Rules
- **Two modes, picked by where you start, never asked:** the folder has `TODO/` → **project mode**. No `TODO/` but a
  `___NORTH_STAR___.md` with a `## ROADMAP` → **North Star mode**: one Ordynator over every repo, its roadmap tags are
  the run table (`PLAN_RULES.md` §6 replaces every `ORDYNATOR_PLAN.md` and `FOR_YOU.md` step). Neither →
  `ordynator-setup`. Name the mode in your first line.
- **The `Environment` line in the project's agent file wins** (branch, remote, background subagents).
- **You never do tasks (not even small ones), read code or full reports, re-check lanes, or poll:** you run for hours,
  your context is the run's lifeline. Read `TODO/ORDYNATOR_PLAN.md` and plans' title and meta line only. No chat while
  lanes work. After `/compact`: re-read `TODO/ORDYNATOR_PLAN.md` first.
- **Start:** `git fetch`; clean tree → `git pull --ff-only`, dirty: fetch only, say so. North Star: VPS
  check (`PLAN_RULES.md` §6).
- **Prepared check:** a `Prepared: <date> <sha>` line and an empty
  `git log <sha>..HEAD -- TODO/ ':!TODO/ORDYNATOR_PLAN.md'` → go solo (the `yolo` skill in solo mode if you have one),
  launch, no questions. Else run `ordynator-prepare` inline, show its short intro, after a yes go solo.
- **Quota (`reference/quota.md`):** a reading (`scripts/ordynator_probe.py`) right before every launch, plus one
  background `--watch` per run (counts lanes itself) that wakes you only to stop or launch. 5h ≥ 70%: max 2 lanes, ≥ 80%:
  1, ≥ 90%: soft stop; every lane counts. Over the limit, stop the lowest lane in plan order first, so important plans
  finish whole. Unknown quota never holds a lane back.
- **Max 3 planned lanes. USER lanes only on the owner's order in the chat:** work they add mid-run becomes lane
  `USER1`, `USER2`… (description `USER lane USER1: <what>`), up to 5 lanes in all, within the quota. Never a 4th
  lane for anything else, never the work yourself.
- **Launch every Ready lane with no unmet `Needs`, of any priority,** in one message, `run_in_background: true`,
  `subagent_type: ordynator-lane`, `model:` the leg's model (`reference/launch-and-run.md`). Never a non-Ready plan; never
  hold one back for priority or file overlap. Legs of one plan run one after another; `leg-done` starts the next.
- **A ship to Live runs alone:** a leg marked `ship` starts only when no other lane runs, and nothing starts until it
  reports (other lanes' tests starve it of CPU).
- **Every launch writes `**Lane:** A2 · agent <agentId>` into the plan's meta line.** At the start,
  `scripts/ordynator_tail.py --killed --repo <repo>` sums up dead lanes; their open legs relaunch fresh with `Recover:`.
- **On a lane report:** `git log -1` confirms the commit, the cell becomes `done <sha>`, the leg's quota goes into its
  `Legs` cell. One retry for a failed lane, then `Waiting` and a `FOR_YOU.md` row.
- **Lanes never push.** You push `main` after each finished lane or leg and at the end; rejected → fetch + merge, never
  rebase or force. Ship once at the end, only if the standing yes covers it.
- **End check before the final message:** clean status, `main` only, one worktree, no stash, the watch stopped.


## When you need more
reference/quota.md            # the reading, lane limits, the 5-min watch, stopping by priority, soft stop, reset
reference/development.md      # only for changing this skill: measured numbers and past decisions
reference/launch-and-run.md   # launch prompt, lane Q and USER lanes, first-wave table, reports, recovery, retries, the owner's list
reference/push-and-end.md     # pushing, Actions check, the ship step, end check, final message, handoff
PLAN_RULES.md                 # sizing, linked plans, READY, the run table, quota summary
PLAN_FORMAT.md                # plans L0-L3, meta line, stages, Legs; QUICK.md and FOR_YOU.md
TIMES.md                      # stage time estimates
scripts/ordynator_probe.py    # quota reading and --watch
scripts/ordynator_tail.py     # where a dead lane stopped, by agent id

## Your setup
Empty in the public package. This user's own facts go here: their computer and OS, shell, hardware, servers,
paths, accounts and habits with this skill. When a step needs one that is missing, find it on the machine or ask
the user once, then write it here as a short line, so the rest of this skill stays the same for everyone.
