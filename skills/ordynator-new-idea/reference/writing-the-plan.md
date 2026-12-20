# Writing the plan, the builder check, finishing (steps 7-9)

The L2 plan sections, models per task, the builder-check prompt and how to sort its answers, and when a plan is Ready.

## 7 · Write the plan
Only after they agree with the problem and the direction. Write an L2 plan per `ordynator/PLAN_FORMAT.md`: title, 1-2 sentence summary, the divider (50 `=`), the meta line, then the sections
`1 · Goal` (the core problem, a `Success` line: how anyone can see the problem is gone, and an `Anti-goals` line: what would
make it a failure even if it works), `2 · Today` (the `Systems it touches` list from step 6, systems it touches), `3 · Decisions` (their answers
and your calls, your calls marked "my call"), `4 · Risks`, `5 · Open Questions`, `6 · Stages` and `7 · Done When`; `Linked plans`
if any. Stages carry `Model`, time (from TIMES.md), `Needs`, exact `Files` and `Verify:`.
**Then the `Legs` table** under the meta lines, above the Goal (`PLAN_FORMAT.md`): give each stage its model by
`PLAN_RULES.md` §1, group back-to-back stages of one model into legs, then optimise: fold any switch under ~30m into
the neighbouring leg, put the design work in one early leg, keep each leg ≤ ~5 stages and ending stable. A short
one-model plan is one row. The `Why` cell says in a few words why that model (tangled, must look great, clear build).
The meta `Model` is the model of the biggest leg.
Turn every owner note into stages or Decisions lines (keep their key words verbatim, PLAN_RULES "Owner notes"), then delete the note.
Only part ready: split into two plans. Few tests: only the one or two that guard a real risk.

**Haiku (GPT Luna) helpers: only when it really pays off.** A task inherits its leg's model. Give a task
a cold Haiku (GPT Luna) helper only when its work is big and simple **and** needs little context the lane already holds (a sweep
over many files, an index, a long test or screenshot run, about 15 minutes or more). Never for a short task that follows
the lane's own work: the cold model must re-read everything and ends up costing more. *Example (BLOG_MODULE,
2026-11-07):* the closing "write `DOCS/BLOG.md`" task stays with the Sonnet (GPT Sol) lane that built the blog; a fresh Haiku (GPT Luna) would
re-read thousands of lines for ten minutes of writing.

## 8 · Builder check
Before handing the plan over, dispatch one fresh Sonnet (GPT Sol) subagent with this prompt (fill the path):

```
You are a senior engineer on this project. You must build the plan at [PLAN_PATH] and cannot talk to its author.
Read it, open the files it names and check the commands and paths are real.
Report only what you would still need answered before building, where a wrong guess would matter, ranked by
importance: missing steps, files or commands that do not exist, and existing systems the change will affect that the
plan does not list (cleanup jobs, health checks, ship, docs, admin endpoints, backups). Skip wording nitpicks and
anything a sensible builder could decide alone. If nothing important is left, say "nothing important left".
```

Sort what comes back: **answered already** (put the answer in the plan), **minor** (settle it yourself, mark it "my
call"), **theirs** (changes what gets built: one more batch, most important first). That is the only extra round.

## 9 · Finish
Status `Ready` only with no open questions, no `TBD`, and their approval of the plan; otherwise `Brainstorm` or `Waiting`.
Never touch a `Running` plan; write only your own plan file. Commit it by pathspec. Tell the owner in 2 lines what was written,
its status, and the calls you made that they may want to check. Do not run it: `ordynator-prepare` then `ordynator` do.
