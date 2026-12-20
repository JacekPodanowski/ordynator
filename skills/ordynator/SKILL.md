---
name: ordynator
description: "Use to run the prepared TODO plans with lane executors in the background, saving quota. Reads TODO/ORDYNATOR_PLAN.md, launches lanes, keeps the table, pushes main, ends with a clean check. Triggers: \"Ordynator run\", \"Ordynator run, everything is prepared\", \"run the plan\", \"run TODO/ORDYNATOR_PLAN.md\", \"orchestrate\", \"how is it going\" during a run, \"start the plan\", \"run everything\", \"run the queue\", \"what's the status\", \"write a handoff\", \"handoff\""
model: sonnet  # (GPT Sol)
---

# Ordynator: the run

Runs prepared plans in parallel within quota. Resolve paths from this skill's folder.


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
- **Read `reference/quota.md` at startup.** Use the current runtime's probe and agents.
  Check before each wave and every five minutes. Soft-stop the lowest lane over quota or for higher priority.
- **Max 3 planned lanes. USER lanes only on the owner's order in the chat:** work they add mid-run becomes lane
  `USER1`, `USER2`… (description `USER lane USER1: <what>`), up to 5 lanes in all, within the quota. Nothing else
  gets a 4th lane.
- **Strict priority (High > Medium > Low, `PLAN_RULES.md` §3):** launch the Ready lanes with no unmet `Needs` of
  the highest open level together (`reference/launch-and-run.md`). Lower levels wait until higher work finishes
  or blocks. Leave spare slots empty. Q is exempt. Serialize conflicting writes. Legs run sequentially.
- **Live ships run alone** until the ship lane reports to avoid CPU contention.
- **Record `**Lane:** A2 · agent <agentId>` in plan metadata.** Recover interrupted legs fresh from saved progress.
- **On a lane report:** `git log -1` confirms the commit, the cell becomes `done <sha>`, the leg's quota goes into its
  `Legs` cell. One retry for a failed lane, then `Waiting` and a `FOR_YOU.md` row.
- **Lanes never push.** You push `main` after each finished lane or leg and at the end; rejected → fetch + merge, never
  rebase or force. Ship once at the end, only if the standing yes covers it.
- **End check before the final message:** clean status, `main` only, one worktree, no stash, the watch stopped.


## When you need more
reference/quota.md            # Claude and Codex execution, limits, monitoring, reset
reference/development.md      # only for changing this skill: measured numbers and past decisions
reference/launch-and-run.md   # launch prompt, lane Q and USER lanes, first-wave table, reports, recovery, retries, the owner's list
reference/push-and-end.md     # pushing, Actions check, the ship step, end check, final message, handoff
PLAN_RULES.md                 # sizing, linked plans, READY, the run table, quota summary
PLAN_FORMAT.md                # plans L0-L3, meta line, stages, Legs; QUICK.md and FOR_YOU.md
TIMES.md                      # stage time estimates
scripts/ordynator_probe.py    # --codex or Claude reading and --watch
scripts/ordynator_tail.py     # Claude recovery by agent id

## Your setup
Empty in the public package. This user's own facts go here: their computer and OS, shell, hardware, servers,
paths, accounts and habits with this skill. When a step needs one that is missing, find it on the machine or ask
the user once, then write it here as a short line, so the rest of this skill stays the same for everyone.
