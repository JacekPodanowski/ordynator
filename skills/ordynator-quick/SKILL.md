---
name: ordynator-quick
description: "Use to run only the quick tasks in TODO/QUICK.md: prepares every quick task, then launches each ready one as its own background subagent, leaving the big plans alone. Triggers: \"Ordynator quick\", \"quick run\", \"run the quick notes\", \"run QUICK only\", \"run only the quick tasks\", \"do the quick notes\", \"quick lane only\""
model: sonnet
---

# Ordynator quick: a run of QUICK.md only

Prepares every item in `TODO/QUICK.md`, runs the ready ones in background groups, marks them done and clears them, in
one project (the repo the session started in).


## Rules
- **North Star mode** (the folder of a `___NORTH_STAR___.md` with a `## ROADMAP`, no `TODO/`): the tasks are its
  `QUICK TASKS`, each run in the repo it names, deleted from the North Star when done; one that waits for the owner's
  look stays with a `→ <owner>:` line until they confirm (`ordynator/PLAN_RULES.md` §6).
- **Quota, push, ship and end-check rules are those of `ordynator`:** `ordynator/reference/quota.md` and
  `ordynator/reference/push-and-end.md`; follow them as written. Quick-note rules and the annotation format:
  `${CLAUDE_SKILL_DIR}/../ordynator/PLAN_RULES.md` (section 4) and `ordynator-prepare/reference/quick-inbox.md`.
- **No plan (`Now/`, `Future/`) is launched, and `TODO/ORDYNATOR_PLAN.md` is not touched.** Silent while working; no polling.
- **The unit is a group of related quick tasks = one subagent.** Group by shared files and topic, at most 3 items a
  group; never one subagent for everything, never one per item unless it stands alone. Each item gets its own done mark.
- **Prepare every item before any launch;** never skip the preparation. Go solo, as `ordynator` does: no questions.
- **Owner notes first** (`grep -niE "owner.?note" TODO/QUICK.md`), per PLAN_RULES "Owner notes".
- **QUICK.md is the owner's inbox:** triage raw notes (no bold `→` line) first; keep the meaning, never delete a note unmarked.
- **A ship-error file is a second inbox** if the project's `CLAUDE.md` names one: read it next to QUICK.md and run its open blocks the same way; remove a block once fixed.
- **An item with `needs owner` never runs;** an item touching a `Running` plan's `Files` is skipped and named.
- **The run is the only writer of `QUICK.md`:** subagents never edit it and never push.
- **Two subagents never write one file at once.**
- **Done items leave `QUICK.md`** only when tested and needing no look from the owner; otherwise ask once at the end.
- **A run that changed only docs or `TODO/` does not ship.**


## When you need more
reference/prepare.md          # step 1 in full: sync, triage of raw notes (a-d), sorting ready / needs owner / done already, the bold → line, overlap with running plans, grouping rules
reference/launch-and-run.md   # quota, the per-group launch prompt (agent, model, max 3), the first-wave table and ETA, handling group reports, retries
reference/push-and-clear.md   # push and ship, clearing done items from QUICK.md (remove vs keep and ask), the final message, mistakes to avoid

- Quota probe: `python "${CLAUDE_SKILL_DIR}/../ordynator/scripts/ordynator_probe.py"`. Lane agent: `ordynator-lane` (`ordynator:ordynator-lane` as a plugin).
- Plan format: `${CLAUDE_SKILL_DIR}/../ordynator/PLAN_FORMAT.md`.

## Your setup
Empty in the public package. This user's own facts go here: their computer and OS, shell, hardware, servers,
paths, accounts and habits with this skill. When a step needs one that is missing, find it on the machine or ask
the user once, then write it here as a short line, so the rest of this skill stays the same for everyone.
