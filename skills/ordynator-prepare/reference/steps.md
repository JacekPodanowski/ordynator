# Prepare: the steps

The order of a prepare run, step by step: git first, sync, for-me, owner notes, the state check, sorting, questions,
the overlap rule, writing `TODO/ORDYNATOR_PLAN.md` and the commit. Steps 8-9 (the QUICK inbox) and step 13 (the final summary)
have their own files, listed in the skill's index.

## Step 0: git first (every run, also in repos without `TODO/`)
Clean git with the skill's git-cleanup recipe (it holds the hard rules and the backup-first recipe). Read the
project `CLAUDE.md` for protected branches first. A clean repo (one main, no extra branches, worktrees or stashes) needs
only a one-line check. The git cleanup alone is the whole job when the owner only said "clean up git" / "git mess".
No `TODO/`: after git is clean, ask once whether to run `ordynator-setup`, and stop there if they say no.
An L2 plan without its L3 plan, or a repo with `TODO/` but no `__PROJECT_STAR__.md`: only notify the owner in the final
summary ("<plan> has no L3 yet", "no project star yet"); never write either here. Priorities follow the project star's order.

## Steps
1. **Sync.** (No remote: skip.) `git fetch`; if the tree is clean enough, `git pull --ff-only` (never stash/reset).
2. **`for-me` first.** Run the `ordynator-for-me` retry on `TODO/FOR_YOU.md` (each item once more by yourself), so the
   list the owner sees is already as short as possible. A plan whose waiting item got solved may leave `Waiting`.
3. **Owner notes first (PLAN_RULES "Owner notes").** Before sorting, grep every plan, `QUICK.md` and `FOR_YOU.md`
   (`grep -rniE "owner.?note" TODO`). Each note is integrated, handed to the plan it belongs to, or asked about in the step 7
   batch; handled notes are deleted. Report each in one line.
   **Keep their words:** the task made from a note follows their description closely (never a short summary) and carries their key
   sentences as a verbatim quote block under the task (PLAN_RULES "Owner notes"). Same for raw `QUICK.md` items you move into a plan.
   **A brain dump** (the owner's message holds many tasks): right here, before reading the plans, run the skill's
   brain-dump reference (the atom ledger, placing every item); the new plans and tasks are then sorted like the rest.
   **Then read only the title and the meta line** (the first line starting `**Status:**` within the first 12 lines; `ordynator/PLAN_FORMAT.md`) of every plan in `TODO/Now/` and `TODO/Future/`, plus `TODO/QUICK.md`.
   A legacy 3-line header (`**Status:**` directly under the title) is valid but old: read it the same way, and convert it to the one-header format when you touch the plan.
   Read a plan's body only to check Ready plans (open question, `TBD`, no `### Stage` blocks → move DOWN to `Brainstorm`
   with the reason in the status line). You may move a plan UP to Ready yourself when you have a good reason (its blocker
   is solved, e.g. the FOR_YOU item is done, and it has no open question, no `TBD`, stages): say so in the report as
   "<plan> is now Ready: <reason>". If it is one small step away, say "1 simple thing left: ..." and offer it as a one-click approval. (Read bodies also to collect each ready plan's `Files`.)
4. **State check: the status must match the real work, before anything is sorted or printed.** For every
   plan in `Now/` and `Future/`: a stage is done when its `### Stage` heading has `· done`. Count them. If the `Progress:` value
   says the same count, fine; if it differs, check `git log` for the missing stage's sha before changing it (a heading can
   lack its marker), and mention a real mismatch in one line. Then set the status:
   - every stage done, and the plan is `Ready`, `Running` (no live lane) or `Waiting` → `Done`.
   - only stages left that need the owner (`FOR_YOU.md`) → `Waiting`.
   - `Done` with a stage still open that an agent can do → `Ready`.
   - `Running` with a live lane: do not touch it.
   Keep `ORDYNATOR_PLAN.md`'s status column in step with the header. Each change is one report line: "<plan> is now Done: <reason>".
5. **Sort** each plan: Ready / Brainstorm / Waiting / future (`Future/`) (Done
   plans leave for `ordynator-document`). `Running` with no live lane = a dead run: set it back to `Ready` if its stages remain, and say so.
6. **Standing answers first.** Before asking anything, check the project's `CLAUDE.md` rules and the plans' "Decided"
   sections. What the owner answered before is not asked again.
7. **Questions, once, in one batch:**
   - missing priority (`?`): propose one per plan;
   - unclear `QUICK.md` notes: one question each;
   - **one-click approvals:** a plan that waits only on small questions: answer each yourself with a recommendation and show
     all together. Use AskUserQuestion (4 per box, several boxes in a row), or a numbered chat list if they prefer
     (`yes` / `no` / `explain`, `yes to all`, `explain the rest`). On accept, write the answers into the plan under
     "Decided" and set Ready. **Any pending brainstorm in a plan, even one that only blocks a later task, makes its status `Brainstorm`.** A real design question is not one-click: send it to `Brainstorm` (their `ordynator-new-idea`).
   - In solo/unattended mode do not ask: leave such plans as they are and list them as "waiting for you".
8-9. QUICK inbox triage and the quick-lane review (own file).
10. **Overlap.** Lanes whose `Files` overlap still run together: each lane commits its own files by pathspec as soon
   as a task is done, and a lane that needs a file another lane holds asks it and waits (`ordynator-lane`,
   "Collisions"); `Needs:` only for a real
   dependency on another lane's output, never for shared files. Lane
   letters A, B, C… per plan in order; Q for all ready quick items of one priority.
11. **Write `TODO/ORDYNATOR_PLAN.md`** (replace an old-format file wholesale; keep nothing but the table; an unsorted `?` priority counts as waiting for the owner in the intro counts) per PLAN_RULES §4 (the run table; one row per open leg of a plan's `Legs` table, its model in the Model column): the `Prepared:` line (date + short sha of HEAD) and the table. Order:
   priority, dependencies, shortest first. Waiting plans get lane `—` and their status.
12. **Commit** `TODO/` by pathspec (`git commit -m "TODO: prepare run table" -- <files>`). The `Prepared:` sha is HEAD
    *before* this commit; the run checks `git log <sha>..HEAD -- TODO/ ':!TODO/ORDYNATOR_PLAN.md'` for later plan changes.
13. Re-check the lists and print the final summary (own file).

## Mistakes to avoid
Building anything; rewriting a plan's content; moving a plan up to Ready without the owner's approval; asking what the
project already answered; touching a `Running` plan with a live lane.
