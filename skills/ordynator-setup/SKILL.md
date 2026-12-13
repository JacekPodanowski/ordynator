---
name: ordynator-setup
description: "Use on the first launch of Ordynator in a project (\"setup the ordynator\", \"ordynator setup\", \"set up the todo\"): creates __PROJECT_STAR__.md, TODO/ and one rule in CLAUDE.md."
model: haiku
---

# Ordynator setup

1. **Look first.** Does `TODO/` exist? A legacy root `TODO.md`, `Now/`, or an old `TODO/PLAN.md` (`git mv` it to
   `TODO/ORDYNATOR_PLAN.md`)? Never lose or rewrite existing tasks: move them (keep text, ids, links) and list what you moved.
2. **Create what is missing** (only what is missing):
   - `__PROJECT_STAR__.md` at the repo root (L1, layout in `${CLAUDE_SKILL_DIR}/../ordynator/PLAN_FORMAT.md`):
     seeded from the L0 `___NORTH_STAR___.md` section if one exists, and the plans in `TODO/Now/`; never invent initiatives
   - `TODO/Now/`, `TODO/Future/`, `TODO/Done/` (each with a one-line `README.md` if empty)
   - `TODO/ORDYNATOR_PLAN.md` (header line `Prepared: never` and the empty table from `${CLAUDE_SKILL_DIR}/../ordynator/PLAN_RULES.md` §4)
   - `TODO/QUICK.md` ("Raw notes. Paste from the phone; `ordynator-prepare` sorts them.")
   - `TODO/FOR_YOU.md` ("Waiting for you" heading)
   - `TODO/README.md`: layout in 6 lines + which docs hold durable knowledge + test command, ship command, live systems
     (ask the owner only for what you cannot read from the repo; one batch).
3. **One short rule in the project's `CLAUDE.md`** (replace any old todo-skills section):
```
## TODO/ and Ordynator
__PROJECT_STAR__.md (L1) sets the project's priorities; TODO/ORDYNATOR_PLAN.md is the run table and the claim board; plans live in TODO/Now, Future, Done (format and run rules: PLAN_FORMAT.md and PLAN_RULES.md in the ordynator skill folder).
Before editing code, check the Running rows of TODO/ORDYNATOR_PLAN.md: a file owned by a running lane is not yours; the owner's own session always keeps its files.
Skills: ordynator-new-idea (brainstorm), ordynator-prepare (sort), ordynator (run), ordynator-for-me, ordynator-document.
```
4. Commit by pathspec (`TODO: set up Ordynator`). Report in 3 lines.
