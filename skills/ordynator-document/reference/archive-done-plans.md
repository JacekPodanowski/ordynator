# Part Done: archive finished plans

The steps for the "Done" scope: move finished plans, write what lasts into the docs, delete the plan. Never edits active
plans, except dead links to a moved plan.

## Which plans move
Move to `Done/` only plans with `Status: Done` (meta line).

## Steps
For each plan with status `Done` (meta line):
1. `git mv` it to `TODO/Done/`; update its row in `TODO/ORDYNATOR_PLAN.md` and fix links to it in other plans (not in Running ones:
   list those).
2. Write the lasting behaviour (what the system now does, decisions that matter, commands) into the project's reference
   docs named in `TODO/README.md`. **Check each statement against the code** (`path:line`); never copy plan text blindly.
   Keep it current-state, no story: git holds the history.
3. Times: read the `took Xm` notes. Update a cell in `ordynator/TIMES.md` only if real times differ
   clearly (more than about 30%) over several stages. Also collect the `Legs` cells' `5h a→b%` (legs that ran alone)
   into the "Quota per hour" line of `TIMES.md` once there are ~10.
4. Commit docs + move by pathspec. Only after that commit, delete the plan from `Done/` (second commit), unless many plans
   still link to it (then keep it in `Done/` and say so). A plan with knowledge not yet documented is never deleted.
5. Report in 3 lines: plans archived, docs changed, anything not documentable (→ `FOR_YOU.md`).

## Lean docs: no doc mess
- Prefer no new doc. First update the doc that already covers the topic: a line or a short paragraph, not a new section.
- Take only what lasts and matters: how the system works now, rules an agent must follow, decisions that are costly to
  rediscover, live facts (hosts, key names, commands). Leave out task lists, timings, history, test output, screenshots,
  how it was built step by step, and anything the code already shows.
- A new doc file only after asking the owner once, briefly: its name, why no existing doc fits, and the 3-5 lines it will
  hold. No yes, no file.
- A finished plan with nothing lasting is simply deleted from `Done/` (git keeps it). Fewer, shorter docs always win.
