# Ordynator

Plan-driven orchestration for Claude Code: turn an idea into a plan, sort the project's board, run every ready plan as
a parallel background lane within your quota, and fold what got built back into the docs.

==================================================

## The flow

`ordynator-new-idea` → plan in `TODO/Now/` → `ordynator-prepare` → `TODO/ORDYNATOR_PLAN.md` → `ordynator` (lanes) →
`ordynator-document`

- **`ordynator-new-idea`**: a brainstorm that finds the problem behind the request, proposes one winner and writes a
  plan a builder can run without asking again. Ends with one check by a fresh agent.
- **`ordynator-prepare`**: cleans git to one `main` with no lost work, then sorts every plan and quick note into
  Ready / Brainstorm / Waiting / Future from one machine-read line (`**Status:**`), asks its open questions in one batch
  and writes the run table.
- **`ordynator`**: launches every ready plan as a background lane (`ordynator-lane`, Sonnet), up to five at once,
  throttled by your 5-hour and weekly usage. Lanes commit per stage, settle file collisions between themselves, and
  report in three lines. Long plans run in legs of ~5 stages, each a fresh lane.
- **`ordynator-quick`**: runs only `TODO/QUICK.md`, the inbox for small notes.
- **`ordynator-for-me`**: retries everything parked for you and leaves only what truly needs you (a login, a secret,
  a decision).
- **`ordynator-document`**: checks finished plans against the code, writes what lasts into the docs, archives the plan.
- **`ordynator-setup`**: first run in a project: creates `__PROJECT_STAR__.md`, `TODO/` and one rule in `CLAUDE.md`.


## Install

In Claude Code:

```
/plugin marketplace add JacekPodanowski/ordynator
/plugin install ordynator@ordynator
```

Then, in your project: "set up the ordynator", "new idea: …", "prepare", "Ordynator run".

As a plugin the skills and agents are namespaced (`ordynator:ordynator-prepare`, `ordynator:ordynator-lane`); the
skills know both forms. To install by hand instead, copy `skills/*` to `~/.claude/skills/` and `agents/*` to
`~/.claude/agents/`.


## What it assumes

- A git repository with `main` as the working branch. Lanes commit by pathspec and never push; the run pushes `main`.
- Plans in `TODO/` follow `skills/ordynator/PLAN_FORMAT.md` (stars, L2 concept plans, L3 build plans, `QUICK.md`,
  `FOR_YOU.md`). Run rules: `PLAN_RULES.md`; stage time estimates: `TIMES.md`.
- Your `CLAUDE.md` holds what is yours: your shell, standing approvals (what agents may do without asking), how you
  ship. The skills read it and never repeat it. Without it they ask, once, in one batch.
- Work that needs you lands in `TODO/FOR_YOU.md`, never in the middle of a run.


## Quota

Before each launch `skills/ordynator/scripts/ordynator_probe.py` makes one tiny Haiku call (~5 s) and reads your
5-hour and weekly usage into `~/.claude/ordynator_usage.json`. Below 65% of the 5-hour window up to five lanes run; the
limit steps down to one at 85%, and at 90% the run soft-stops. Unknown usage never holds a lane back.

Optional: `python scripts/apply_ordynator_settings.py` sets a status line (`scripts/ordynator_usage.py`) that keeps the
same file fresh between probes. It edits `~/.claude/settings.json` after a backup; run it again after a plugin update.


## Token defaults

- The helper agent (Haiku) skips `CLAUDE.md` (`omitClaudeMd`) and carries the four file-safety rules it needs itself.
- Lanes cap at 300 turns, helpers at 60; a capped lane gets a fresh leg, never a resume.
- Plans with 6+ open stages run in legs of ~5 stages: measured 21-29% cheaper on long plans, re-reads included.


## Licence

MIT, see `LICENSE`.
