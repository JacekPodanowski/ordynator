# Ordynator

Plan-driven orchestration for Claude Code. Tell it an idea: it brainstorms it with you into a plan, sorts your board,
runs every ready plan as a parallel background lane within your quota, and folds what got built back into the docs.

==================================================

## Install: paste this to your agent

```
Install the Ordynator plugin for Claude Code from https://github.com/JacekPodanowski/ordynator
Run: claude plugin marketplace add JacekPodanowski/ordynator
Then: claude plugin install ordynator@ordynator
Then set it up in this project with the ordynator-setup skill, and tell me what it created.
```

Or type it yourself in Claude Code: `/plugin marketplace add JacekPodanowski/ordynator`, then
`/plugin install ordynator@ordynator`, then "set up the ordynator".

### Other agents (Codex, Gemini CLI, Cursor, Copilot, OpenCode, …)

Every skill is a plain `SKILL.md` in the open [Agent Skills](https://agentskills.io) format, so any agent that reads
skills can use them. Install with the cross-agent [skills CLI](https://github.com/vercel-labs/skills):

```
npx skills@latest add JacekPodanowski/ordynator            # pick your agents when asked
npx skills@latest add JacekPodanowski/ordynator -a codex   # or name one: codex, gemini-cli, cursor, …
```

Or paste this to your agent:

```
Install the Agent Skills from https://github.com/JacekPodanowski/ordynator into this project:
copy every folder under skills/ into the folder where you load skills from, keeping each folder whole.
Then set up the board with the ordynator-setup skill and tell me what it created.
```

What works where:

| Part | Claude Code | Other agents |
|---|---|---|
| `ordynator-setup`, `-new-idea`, `-prepare`, `-document`, `-for-me`, `md` | full | full |
| Plan format, board, `QUICK.md`, `FOR_YOU.md` | full | full |
| `ordynator`, `ordynator-quick` (the run) | parallel background lanes | one plan at a time, in your session |
| Quota probe and status line | yes | no (Claude-only usage data) |

Elsewhere, `${CLAUDE_SKILL_DIR}/../<skill>/` means the sibling skill folder, and the lane rules from `agents/` apply
to your own session.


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
- Plans follow `skills/ordynator/PLAN_FORMAT.md` (stars, L2 concept plans, L3 build plans, `QUICK.md`, `FOR_YOU.md`).
  Run rules: `PLAN_RULES.md`; stage time estimates: `TIMES.md`.
- Your `CLAUDE.md` holds what is yours: your shell, standing approvals (what agents may do without asking), how you
  ship. The skills read it and never repeat it. Without it they ask, once, in one batch.
- As a plugin the skills and agents are namespaced (`ordynator:ordynator-prepare`); the skills know both forms. To
  install by hand instead, copy `skills/*` to `~/.claude/skills/` and `agents/*` to `~/.claude/agents/`.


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
