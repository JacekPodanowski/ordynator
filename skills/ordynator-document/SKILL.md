---
name: ordynator-document
description: "Use to document finished plans (\"document\", \"ordynator document\", \"archive done plans\"): verifies they are complete, writes lasting behaviour into the docs, removes the plan, tidies active ones."
model: sonnet  # (GPT Sol)
---

# Ordynator document

Checks that finished plans are really done, moves what lasts into the project docs, removes the plan, and tidies the
active plans.


## Rules
- **North Star mode** (the folder of a `___NORTH_STAR___.md` with a `## ROADMAP`, no `TODO/`): the plans are the root
  plans next to it; lasting behaviour goes into the docs of the repo the plan built in, then the plan is removed, its
  roadmap item deleted and its North Star subtask ticked (`ordynator/PLAN_RULES.md` §6).
- **Scope first:** cleanup has two parts. **Now** tidies the active plans in `TODO/Now/` (and `Future/`) and never moves
  or archives anything; **Done** archives finished plans and never edits active plans, except dead links to a moved
  plan; or **both**. If the owner's words name the scope ("clean the Now plans", "archive the done ones", "everything"), use
  it; if not, **ask once, before touching anything**, with a recommendation: "Now plans, Done plans, or both?". Never
  assume "both": a Done plan can be linked from many places.
- **Owner notes first** (PLAN_RULES "Owner notes") in any plan you touch: integrate or delete them, never archive
  them.
- **Skip `Running` plans:** their files belong to a lane; report them instead of editing.
- **A plan a newer plan replaces is not documented:** carry what matters into it (files changed and what is done, one line each; decisions, traps, open tasks; nothing lost, no task list), delete
  the old plan; docs are written from the finished code, never from change history (`reference/archive-done-plans.md`).
- **Only `Status: Done` plans move** to `Done/`; a pending brainstorm (open question, `TBD`) means `Brainstorm`, even
  when earlier stages are built.
- **Check every doc statement against the code** (`path:line`); never copy plan text blindly.
- **Delete a plan only after the docs commit,** and never while it holds knowledge not yet documented.
- **Prefer no new doc:** a new doc file only after the owner's yes (name, why no doc fits, its 3-5 lines).
- Docs sweeps over many files go to a Haiku (GPT Luna) helper; you decide and verify. Commit by pathspec.
- Read `TODO/README.md` for which docs hold durable knowledge. For git mess (branches, worktrees, stashes) use
  `ordynator-prepare` instead.


## When you need more
reference/tidy-active-plans.md    # Part Now: fixing header vs body status, Progress and estimates, dead links, the 3-line report
reference/archive-done-plans.md   # Part Done: which plans move, the archive steps, TIMES.md updates, when to delete, lean docs (what to write, what to leave out)

- Plan format, run rules and stage times: `PLAN_FORMAT.md`, `PLAN_RULES.md`, `TIMES.md` in
  `${CLAUDE_SKILL_DIR}/../ordynator/`. Blocked items go to `TODO/FOR_YOU.md`.

## Your setup
Empty in the public package. This user's own facts go here: their computer and OS, shell, hardware, servers,
paths, accounts and habits with this skill. When a step needs one that is missing, find it on the machine or ask
the user once, then write it here as a short line, so the rest of this skill stays the same for everyone.
