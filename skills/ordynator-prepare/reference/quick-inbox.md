# QUICK.md triage and the quick-lane review (prepare steps 8-9)

How to triage the owner's raw `QUICK.md` notes (dash notes in titles, moving notes into plans, the bold `→` line format)
and how to check a quick item against the Ready and Running plans before launch. Unclear items go into the one
question batch of step 7.

8. **QUICK.md is the owner's raw inbox.** They drop ideas there unsorted. Triage every item without a bold
   `→` line: a small clear task gets its `→` line; a note that belongs to an existing plan is added to that plan (task or
   notes line) and the note is marked `· moved to <PLAN>`; a bigger idea with no plan becomes a new plan in `TODO/Future/`
   (status `Notes`/`Brainstorm`) marked `· moved to <file>`; unclear → `→ needs owner`. Keep the meaning, lose nothing.
   **Read every title line first.** The owner often writes an instruction straight into a QUICK title after a
   dash, e.g. `# 2 Shared TopBar component (first use: Meet screen) - this one is app bar plan, move it` or
   `# 6 Selected_works ... - this should go to the blog module plan`. List the titles (`grep -n "^# " TODO/QUICK.md`) and look
   for such a dash note on each. It is an order: do it now (move the item into the named plan as a task or notes line, mark
   the item `· moved to <PLAN>`, or whatever the note says), then remove the dash note from the title. Unclear which plan or
   what they mean: ask once in the step 7 batch. Never leave a dash note standing.
   Format of an item:
   Each item is: title line (`# 3 name`), then the annotation in **bold** on the very next line, e.g.
   `**→ lane Q · haiku · 5m · files: TODO/LANDING.md, CLAUDE.md**` (GPT Luna), then the description. Never put it below the
   description. A quick item without priority gets `medium` in the table (or the priority written after `→`). Every quick task stays in lane Q and names its own model (`haiku` (GPT Luna), `sonnet` (GPT Sol) or `opus` (GPT Astra)). Simple, clear notes: handle them yourself (add `→ lane Q · <model> · 5m` and note files). Unclear: add
   `→ needs owner: <one question>`. Never delete a note. Model by importance: Haiku (GPT Luna) only for the mega easy, Sonnet (GPT Sol) or Opus (GPT Astra) for real code or anything important.
9. **Quick lane influences other plans: review it before the real launch.** A QUICK item can change files, behaviour or
   decisions a plan relies on (a rename, a dependency bump, a shared component, a doc a plan also edits). For every
   quick item that goes into Q or its own lane, compare its files and effect with the `Files` and goals of every
   Ready and Running plan. Overlap or influence: add a one-line note in the plan's `Decided` section (it still runs in parallel); use `Needs: <lane>` only if
   it truly depends on that plan's output, or send it to `needs owner`. Show the result in the intro
   ("Q touches SHIP_PLAN files: runs after lane A"). Never let Q and a plan write the same file at once.

## The ship-error file
- **A ship-error file, if the project's `CLAUDE.md` names one,** is triaged next to QUICK.md; each open block becomes a quick task or part of a plan, a fixed one is removed.
