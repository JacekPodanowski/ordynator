# Preparing every quick task

The steps before any launch: sync, owner notes, triaging raw notes, sorting each item (ready / needs owner / done
already), skipping overlap with running plans, and grouping ready items.

1. `git fetch`; clean tree → `git pull --ff-only` (never stash/reset). Tree dirty: fetch only, say so in one line.
2. Go solo (unattended, as `ordynator`: the `yolo` skill in solo mode if you have one). No questions.
3. Owner notes (any style, `grep -niE "owner.?note" TODO/QUICK.md`) are top priority: handle them per PLAN_RULES "Owner notes" and delete them once done.
   Read `TODO/QUICK.md` in full and the `Running` rows of `TODO/ORDYNATOR_PLAN.md` (their `lane:` and `Files`). Do not read plan bodies.
4. **Triage the owner's raw notes first.** `QUICK.md` is the owner's inbox: an item with no bold `→` line is a raw
   note. For each one decide: (a) small and clear → give it a `→` line, it stays; (b) it belongs to an existing plan
   (grep `TODO/Now/` and `TODO/Future/` for the topic) → add it to that plan (a task, or a line in its notes) and mark the
   note `· moved to <PLAN>`; (c) bigger idea, no plan → write a short new plan in `TODO/Future/` (status `Notes` or
   `Brainstorm`, per `ordynator/PLAN_FORMAT.md`) and mark the note `· moved to <file>`; (d) unclear → `→ needs owner: <question>`.
   Keep the meaning of the note; never delete it unmarked. Commit plan edits and `QUICK.md` by pathspec.
5. Go through **every** item with no `· done` on its title line, and sort it:
   - **ready:** one clear action, files known or easy to find, no owner decision, no live or risky step. Give it its
     bold `→` line if it has none or it is stale: `**→ <model> · <time> · files: <paths>**` (model `haiku` (GPT Luna) first,
     `sonnet` (GPT Sol) only for real code). Read the files named, to be sure of the list.
   - **needs owner:** a decision, login, secret or live step: set `**→ needs owner: <one question>**`. It stays out of this run.
   - **done already:** the work is in `git log` or the file already has the change: mark it `· done <sha>`, do not launch it.
5. Write the bold lines and done marks in `QUICK.md` (one commit by pathspec, `TODO: quick prepare`). Nothing else in `QUICK.md`
   changes; no item is deleted.
6. **Overlap with running plans:** an item whose `files:` touch a `Files` path of a `Running` plan is left out, named in
   the report ("skipped: runs after lane A").
7. **Group the ready items.** Two items go in the same group when they share a file in `files:` or are about the same
   area (same site, same skill, same docs). Items that touch nothing in common are separate groups. Within a group the
   items run in order, one subagent. A group holds at most 3 items; a related 4th item starts a new group, which waits for
   the previous group only if they share a file. Each group takes the model of its most demanding item (`sonnet` (GPT Sol) over `haiku` (GPT Luna)).
8. Nothing ready? Say "No quick tasks ready" with the skipped items and why. Stop.
