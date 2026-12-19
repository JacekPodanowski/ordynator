# Ordynator

A token efficient parallel agent manager for coding agents, built for Claude Code. Tell it an idea: it brainstorms it
with you into a plan, sorts your board, runs every ready plan as a parallel background lane within your quota (cheap
models for mechanical work, long plans in short legs, no re-reading), and folds what got built back into the docs.

==================================================

## Install: paste this to your agent

```
Install Ordynator from https://github.com/JacekPodanowski/ordynator
Claude Code: claude plugin marketplace add JacekPodanowski/ordynator, then claude plugin install ordynator@ordynator
Any other agent: copy the repo's skills/ folders to where you load skills from.
Then run the ordynator-setup skill: adjust it to this environment and tell me what it created.
```


## How it works

`ordynator-setup` gives your project this board:

```
your-project/
├── __PROJECT_STAR__.md      # what matters now in this project: initiatives, priorities, up next
├── CLAUDE.md                # gains one short rule pointing agents at the board
└── TODO/
    ├── README.md            # the layout in 6 lines, your test and ship commands, live systems
    ├── ORDYNATOR_PLAN.md    # the run table and claim board: which lane owns which plan and files
    ├── QUICK.md             # raw inbox: paste small notes from your phone, prepare sorts them
    ├── FOR_YOU.md           # only what truly needs you: a login, a secret, a decision
    ├── Now/                 # active plans, one .md per plan, each with a machine-read **Status:** line
    ├── Future/              # plans for later, never launched
    └── Done/                # finished plans, after their lasting facts moved into your docs
```

- **A new idea:** say "new idea: …". `ordynator-new-idea` brainstorms it with you, finds the real problem behind it,
  proposes the simplest solution that ends it, and writes a plan in `TODO/Now/` a builder can run without asking again.
- **Prepare:** `ordynator-prepare` cleans git to one `main` with no lost work, sorts every plan and quick note into
  Ready / Brainstorm / Waiting / Future, asks all open questions in one batch, and writes the run table.
- **Run:** "Ordynator run". `ordynator` launches every ready plan as a background lane (`ordynator-lane`, Sonnet), up
  to five at once, ordered by priority, then dependencies, then shortest first. Lanes commit per stage, settle file
  collisions between themselves and report in three lines. Long plans run in legs of ~5 stages, each a fresh lane.
- **After:** `ordynator-document` checks finished plans against the code, writes what lasts into the docs and moves
  the plan to `Done/`. `ordynator-for-me` retries everything parked in `FOR_YOU.md` and leaves only what needs you.
  `ordynator-quick` runs only `QUICK.md`.
- **`md`:** how every Markdown file is written (plans, README, docs, `SKILL.md`), with its line limits and the machine
  contracts code reads in `skills/md/RULES.md`. To have it load on every `.md` edit, copy that file to
  `~/.claude/rules/md.md`.


## It adapts to your environment

`ordynator-setup` reads your project before it writes anything: which agent you run, the working branch (`main`,
`master`, `trunk`, …), whether there is a remote to push to, your shell, test and ship commands. It writes what it
found as one `Environment` line in your agent file (`CLAUDE.md`, `AGENTS.md`, …), and every Ordynator skill follows
that line over its defaults. The skills themselves stay untouched, so updates never undo it; your setup changes, you
edit one line.

- Git is the one hard need: lanes commit by pathspec and never push; the run pushes the working branch, if there is a
  remote. No repo yet: setup offers to create one.
- Plans follow `skills/ordynator/PLAN_FORMAT.md`; run rules: `PLAN_RULES.md`; stage time estimates: `TIMES.md`.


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
