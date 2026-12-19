---
name: ordynator-new-idea
description: "Use for any brainstorm, new idea or design session: turns the owner's message, notes or a linked doc into a READY plan in TODO/Now/ or TODO/Future/. Finds the core problem, picks the simplest solution that ends it, lists every existing system the change touches. Our own brainstorming skill; never load superpowers:brainstorming. Never turns a message away for holding several ideas: it splits them itself into linked plans. Triggers: \"new idea\", \"new plan\", \"brainstorm\", \"design session\", \"turn these notes into a plan\", \"I have an idea\", \"let's design\", \"plan this\", \"turn my notes into a plan\", \"let's think about\""
model: opus
---

# Ordynator new-idea (brainstorm → plan)

Finds the problem behind the owner's request, the simplest thing that ends it for good, and writes it down as a plan a
builder can run without asking them again.


## Rules
- **North Star mode** (the folder of a `___NORTH_STAR___.md` with a `## ROADMAP`, no `TODO/`): a plan for one project
  goes to that project's `TODO/Now/`; a cross-project plan is a root plan next to the North Star. Either way add or
  update its roadmap item (tag and place in the order, `ordynator/PLAN_RULES.md` §6).
- **The request names a solution; find the problem behind it.** You are the owner's advisor, not a note-taker: if their solution
  is wrong or the best move is to build nothing, say so with the reason in a line.
- **Never load `superpowers:brainstorming`:** its one-question-at-a-time and "describe it to me" parts do not fit this flow.
- **Best = ends the core problem, works the best, fewest moving parts.** "Do nothing" and "a one-line change" are
  always on the table; no temporary fixes.
- **Size it first:** a quick clear task → just do it; a small change → agree the direction in chat, then build; a
  project → the full flow, ending in a plan. Several problems in one message → split them yourself, one plan each, linked; never send the owner elsewhere.
- **Edit the plan that already owns the area; do not breed plans.** Look in `TODO/Now/` and `TODO/Future/` first. A new
  plan that replaces an old one takes over only what it needs and deletes the old plan (`reference/sizing.md`).
- **Nothing gets built during the brainstorm:** reading, recon and a throwaway test are fine; product code waits for
  their yes.
- **Never ask what is already answered** (the project `CLAUDE.md`, `TODO/README.md`, related plans' `Decided`).
- **Quick recon, not an audit:** cite `path:line`, never design from memory; test an unknown with a throwaway script.
- **One message: the core problem, then the questions,** one numbered batch, each with your recommendation; only
  questions that change what gets built; no process talk.
- **Think wide privately, propose one winner,** with one line per dropped candidate.
- **Never skip the systems it touches:** grep for every job, check, ship step and doc that creates, reads, watches or
  describes the thing; each hit becomes a task or "no change needed".
- **Write the plan only after they agree** with the problem and the direction; "sounds good" approves the direction,
  not the plan.
- **One builder check** by a fresh Sonnet subagent before handing over; that is the only extra round.
- **`Ready` only with no open questions, no `TBD` and their approval.** Never touch a `Running` plan; commit only your
  own plan file by pathspec; do not run it.


## When you need more
reference/mindset.md            # the advisor stance in full, what "best" means, the red-flag thoughts table
reference/sizing.md             # step 0: the three sizes, several problems and linked plans, editing the owning plan, what may happen before their yes
reference/discovery.md          # steps 1-4: what to read, how deep the recon goes, the throwaway test, diagnosing the core problem, the first message and its rules
reference/proposal.md           # steps 5-6: candidates and scoring, what the proposal holds, the systems-it-touches questions and the R2 example
reference/writing-the-plan.md   # steps 7-9: the L2 plan sections, model per task, the builder-check prompt and sorting its answers, finishing and status

- Plan format, run rules, times: `PLAN_FORMAT.md`, `PLAN_RULES.md`, `TIMES.md` in `${CLAUDE_SKILL_DIR}/../ordynator/`.
- Owner notes: `grep -rniE "owner.?note" TODO` (PLAN_RULES "Owner notes"); plans then run with `ordynator-prepare`
  and `ordynator`.

## Your setup
Empty in the public package. This user's own facts go here: their computer and OS, shell, hardware, servers,
paths, accounts and habits with this skill. When a step needs one that is missing, find it on the machine or ask
the user once, then write it here as a short line, so the rest of this skill stays the same for everyone.
