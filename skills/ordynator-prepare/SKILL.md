---
name: ordynator-prepare
description: "Use before an Ordynator run, or to clean up git: cleans branches, worktrees and stashes to one main with no lost work, then sorts TODO plans and QUICK.md notes into READY / brainstorm / waiting / future, writes TODO/ORDYNATOR_PLAN.md and prints the run command. Never builds. Triggers: \"prepare\", \"prepare for launch\", \"clean up git\", \"git mess\", \"git conflicts\", \"sort the plans\", \"what's ready\", \"process QUICK\""
model: sonnet
---

# Ordynator prepare and git cleanup

Cleans git to one `main`, then sorts the project's `TODO/` board into ready lanes and a short list for the owner, and prints
the run command. Work in the repo the session started in; its `TODO/` is the board.


## Rules
- **North Star mode** (the folder of a `___NORTH_STAR___.md` with a `## ROADMAP`, no `TODO/`): prepare is the inline
  step of `PLAN_RULES.md` §6 (git cleanup per repo on the roadmap, tags fixed to the truth); no file is written.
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
- **Read only the title and meta line** of each plan; a body only to check a Ready plan or collect its `Files`.
- **The status must match the real work** (`· done` stage headings vs `Progress:`, `git log`) before anything is
  sorted. Never touch a `Running` plan with a live lane.
- **Any pending brainstorm makes a plan `Brainstorm`,** even one that only blocks a later task.
- **Ask once, in one batch,** after checking the project's `CLAUDE.md` and the plans' "Decided" sections; in
  solo/unattended mode ask nothing and list them as waiting. Never move a plan up to Ready without approval or a
  solved blocker you name.
- **QUICK.md is the owner's raw inbox:** triage every item, never delete a note; a dash note in a title is an order.
- **A ship-error file, if the project's `CLAUDE.md` names one,** is triaged next to QUICK.md; each open block becomes a quick task or part of a plan, a fixed one is removed.
- **Review the quick lane against the plans** before launch: never let Q and a plan write the same file at once.
- **Auto-approve gated items:** a step an agent can do that waits only for the owner's yes is treated as approved; never
  park an item as "say <phrase>".
- **The summary is three parts and nothing else;** never print the sha, lane descriptions or detail paragraphs.
- **Standing approvals in your CLAUDE.md** (read-only server checks, for example) are used, never listed or asked.
- **Names, not IDs:** always the site/plan/user name, looked up first.


## When you need more
reference/git-cleanup.md          # step 0: hard rules and the backup-first recipe for branches, worktrees, stashes (other skills read this path)
reference/steps.md                # the run in order: sync, for-me, owner notes, the state check table, sorting, the question batch, overlap and lane letters, writing ORDYNATOR_PLAN.md, the commit and the Prepared sha
reference/quick-inbox.md          # steps 8-9: triaging QUICK.md notes and dash notes, the bold → line format, reviewing the quick lane against plans
reference/for-you-and-summary.md  # for-me and "check before you show" in full, which gated items are auto-approved, the exact final summary with its example

- Blocked items: `TODO/FOR_YOU.md`. The run command it prints: `Ordynator run, everything is prepared`.
