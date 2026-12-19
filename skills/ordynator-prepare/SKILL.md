---
name: ordynator-prepare
description: "Use before an Ordynator run, or to clean up git: cleans branches, worktrees and stashes to one main with no lost work, then sorts TODO plans and QUICK.md notes into READY / brainstorm / waiting / future, writes TODO/ORDYNATOR_PLAN.md and prints the run command. Also turns a raw brain dump (one message with many tasks, maybe many projects) into plans and quick tasks with a model each; ordynator-new-idea is the focused one (designs ideas to the end). Never builds. Triggers: \"prepare\", \"prepare for launch\", \"clean up git\", \"git mess\", \"git conflicts\", \"sort the plans\", \"what's ready\", \"process QUICK\", \"brain dump\", \"new tasks\", \"here is everything\", a long message listing many tasks"
---

# Ordynator prepare and git cleanup

Cleans git to one `main`, then sorts the project's `TODO/` board into ready lanes and a short list for the owner, and prints
the run command. Work in the repo the session started in; its `TODO/` is the board.


## Rules
- **North Star mode** (the folder of a `___NORTH_STAR___.md` with a `## ROADMAP`, no `TODO/`): prepare is the inline
  step of `PLAN_RULES.md` §6 (git cleanup per repo on the roadmap, tags fixed to the truth); no file is written.
- **Never closes old plans:** archiving and deleting `Done` plans is the separate `ordynator-document` run, the cherry on top.
  Docs of new work are still written while building.
- **You sort the work; you never build it,** and never rewrite a plan's content.
- **Read `${CLAUDE_SKILL_DIR}/../ordynator/PLAN_RULES.md` first** (plans, the run table, quick notes; it wins over anything
  remembered). Plan format: `PLAN_FORMAT.md`, times: `TIMES.md`, both next to it.
- **Git first, every run** (also in repos without `TODO/`), with `reference/git-cleanup.md`; "clean up git" / "git
  mess" alone = only that.
- **Prepare always includes `for-me`:** never skip it, never report it as not run. Retry every `FOR_YOU.md` item (two
  routes each) before sorting; a refused retry (classifier, deny rule) is not worked around.
- **Check before you show:** nothing goes on a printed list unchecked: done → delete; fast → just do it; not fast → a
  plan or a `QUICK.md` task. Only a login, secret, decision or deny rule stays "Waiting for you".
- **Owner notes first** (`grep -rniE "owner.?note" TODO`), and keep the owner's words: a task from a note follows
  their description closely, with their key sentences as a verbatim quote.
- **Any pending brainstorm makes a plan `Brainstorm`,** even one that only blocks a later task.
- **Ask once, in one batch,** after checking the project's `CLAUDE.md` and the plans' "Decided" sections; in
  solo/unattended mode ask nothing and list them as waiting. Never move a plan up to Ready without approval or a
  solved blocker you name.
- **A brain dump: prepare is the wide skill, new-idea the focused one:** a message with many mixed tasks becomes an atom ledger, every
  atom placed, nothing lost, a model per item by importance (a small logo polish is Opus): `reference/brain-dump.md`.
- **QUICK.md is the owner's raw inbox:** triage every item, never delete a note; a dash note in a title is an order.
- **The summary is three parts and nothing else** (after a brain dump, the dump table first); never print the sha, lane descriptions or detail paragraphs.
- **Names, not IDs:** always the site/plan/user name, looked up first.


## When you need more
reference/git-cleanup.md          # step 0: hard rules and the backup-first recipe for branches, worktrees, stashes (other skills read this path)
reference/steps.md                # the run in order (also: read only title + meta line, status must match the work, never touch a live Running plan): sync, for-me, owner notes, the state check table, sorting, the question batch, overlap and lane letters, writing ORDYNATOR_PLAN.md, the commit and the Prepared sha
reference/quick-inbox.md          # steps 8-9: triaging QUICK.md notes, dash notes and the ship-error file, the bold → line format, reviewing the quick lane against plans
reference/brain-dump.md           # a raw message with many tasks: what counts as a dump, the atom ledger, where each item goes, models, the dump table
reference/for-you-and-summary.md  # for-me and "check before you show" in full, which gated items are auto-approved, standing approvals, the exact final summary with its example

reference/development.md          # how to change this skill (not read during a run)

- Blocked items: `TODO/FOR_YOU.md`. The run command it prints: `Ordynator run, everything is prepared`.

## Your setup
Empty in the public package. This user's own facts go here: their computer and OS, shell, hardware, servers,
paths, accounts and habits with this skill. When a step needs one that is missing, find it on the machine or ask
the user once, then write it here as a short line, so the rest of this skill stays the same for everyone.
