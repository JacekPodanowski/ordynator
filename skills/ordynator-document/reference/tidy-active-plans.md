# Part Now: tidy active plans

The steps for the "Now" scope: fix headers, progress and dead links in active plans. Never moves or archives anything.

For each plan in `Now/` and `Future/` (skip `Running` plans: their files belong to a lane; report instead of editing):
1. **Header vs body.** If the meta-line status (`ordynator/PLAN_FORMAT.md`) contradicts the
   body (header `Brainstorm` but body `BUILT`/`LIVE`/`Done`, or all stages ticked): set it right. Fully built, no open
   work = `Done` (then it is a Done-part candidate, only archive it if Done is in scope). Decided and buildable =
   `Ready`. A real open design question stays `Brainstorm`: name it. **Any pending brainstorm (an open question, `TBD`,
   a "decision required before Stage N" note) means the status is `Brainstorm`, even if earlier tasks are built; set the
   meta line to Brainstorm and the body status line to match.**
2. **Progress and estimates.** A missing `Progress` or no `Model`/time on open stages means the plan is not in the
   Ordynator format (plain `- [ ]` checkboxes are not stages). Convert the open stages to the standard blocks
   (`ordynator/PLAN_FORMAT.md`: model, time, needs, files, Verify), set
   `Progress: <done>/<total>` from `ordynator/TIMES.md`. Convert a legacy 3-line header to the
   one-header format. Mark every estimate as a guess. Do not change what the tasks say.
3. **Dead links** to other plans, docs or files: fix them.
4. Commit by pathspec; refresh `TODO/ORDYNATOR_PLAN.md` rows and the counts on its first line (or tell the owner to run
   `ordynator-prepare`).
5. Report in 3 lines: plans changed, plans still needing a brainstorm (and the question), Running plans skipped.
