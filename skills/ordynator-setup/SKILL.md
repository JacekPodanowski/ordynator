---
name: ordynator-setup
description: "Use on the first launch of Ordynator in a project (\"setup the ordynator\", \"ordynator setup\", \"set up the todo\"): reads the environment, creates __PROJECT_STAR__.md, TODO/ and one rule block in the agent file."
model: haiku
---

# Ordynator setup

1. **Look first.** A folder whose `___NORTH_STAR___.md` has a `## ROADMAP` and no `TODO/` is already set up (North Star
   mode, `ordynator/PLAN_RULES.md` §6): never create `TODO/`, a project star or an agent-file block there; set up
   each project inside its own folder. Does `TODO/` exist? A legacy root `TODO.md`, `Now/`, or an old `TODO/PLAN.md` (`git mv` it to
   `TODO/ORDYNATOR_PLAN.md`)? Never lose or rewrite existing tasks: move them (keep text, ids, links) and list what you moved.
2. **Read the environment** from the repo and your own session; never guess, ask only what you cannot read, one batch:
   - **Agent:** Claude Code (background subagents: parallel lanes) or another agent (one plan at a time, in-session).
   - **Agent file:** `CLAUDE.md` for Claude Code, else the file your agent loads (`AGENTS.md`, `GEMINI.md`, …).
   - **Working branch:** `git symbolic-ref --short refs/remotes/origin/HEAD`, else the current branch (`main`,
     `master`, `trunk`, …). **Remote:** `git remote` empty → nothing is pushed. No git repo → ask, then `git init`.
   - **Shell** (PowerShell, bash, zsh), **test command**, **ship command** (package files, Makefile, CI, docs).
3. **Create what is missing** (only what is missing):
   - `__PROJECT_STAR__.md` at the repo root (L1, layout in `${CLAUDE_SKILL_DIR}/../ordynator/PLAN_FORMAT.md`):
     seeded from the L0 `___NORTH_STAR___.md` section if one exists, and the plans in `TODO/Now/`; never invent initiatives
   - `TODO/Now/`, `TODO/Future/`, `TODO/Done/` (each with a one-line `README.md` if empty)
   - `TODO/ORDYNATOR_PLAN.md` (header line `Prepared: never` and the empty table from `${CLAUDE_SKILL_DIR}/../ordynator/PLAN_RULES.md` §4)
   - `TODO/QUICK.md` ("Raw notes. Paste from the phone; `ordynator-prepare` sorts them.")
   - `TODO/FOR_YOU.md` ("Waiting for you" heading)
   - `TODO/README.md`: layout in 6 lines + which docs hold durable knowledge + test command, ship command, live systems.
4. **One rule block in the agent file** (replace any old todo-skills section). Its `Environment` line is how every
   Ordynator skill adapts to this project: it wins over the skills' defaults (`main`, push, parallel lanes) and
   survives skill updates, so never edit the skills themselves. Write only facts from step 2; drop a field not found.
```
## TODO/ and Ordynator
__PROJECT_STAR__.md (L1) sets the project's priorities; TODO/ORDYNATOR_PLAN.md is the run table and the claim board; plans live in TODO/Now, Future, Done (format and run rules: PLAN_FORMAT.md and PLAN_RULES.md in the ordynator skill folder).
Before editing code, check the Running rows of TODO/ORDYNATOR_PLAN.md: a file owned by a running lane is not yours; the owner's own session always keeps its files.
Skills: ordynator-new-idea (brainstorm), ordynator-prepare (sort), ordynator (run), ordynator-for-me, ordynator-document.
Environment (wins over the skills' defaults): agent <Claude Code: parallel lanes | its name: one plan at a time, in-session>; working branch `<name>` (where the skills say `main`); push <to origin | none: no remote>; shell <name>; test `<cmd>`; ship `<cmd>`.
```
   The environment changes later (a renamed branch, another agent): edit that one line.
5. Commit by pathspec (`TODO: set up Ordynator`). Report in 3 lines, one of them the environment found.

## Your setup
Empty in the public package. This user's own facts go here: their computer and OS, shell, hardware, servers,
paths, accounts and habits with this skill. When a step needs one that is missing, find it on the machine or ask
the user once, then write it here as a short line, so the rest of this skill stays the same for everyone.
