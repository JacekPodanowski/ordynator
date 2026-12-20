# `SKILL.md` and its files

A skill is loaded only when its description matches the task, then read in full: every line costs every agent that
loads it.

```
---
name: vps-ops
description: Checks and tunes the team's VPS (status, memory, logs, deploy limits). Use when asked to review the VPS, ssh into it, or tune Docker limits. Not for app code changes.
---

# VPS ops

One sentence: what the skill gets done.


## Rules
- Don't X — instead Y — because Z.


## When you need more
reference/limits.md     # what each container may use, and how to change a limit
scripts/vps_report.sh   # read-only health snapshot (never bulk-read scripts/)


## Your setup
Empty in the public package. This user's own facts go here: their computer and OS, shell, hardware, servers,
paths, accounts and habits with this skill. When a step needs one that is missing, find it on the machine or ask
the user once, then write it here as a short line, so the rest of this skill stays the same for everyone.

## Frontmatter
- `name` + `description`: 1-3 short sentences, about 150-300 characters: what it does, `Use when ...` with the trigger
  words, what it is not for. Never a summary of the steps: every description is preloaded at every session start.
- Other fields only with a reason: `model`, `allowed-tools`, `paths` (globs that auto-activate it; relative to the
  session's start folder, Claude Code only), `disable-model-invocation` (only for skills that must never start on their
  own), `context: fork`. Content that must apply every time a file type is touched belongs in a rule in
  `~/.claude/rules/`.

## Body
- **Shape:** one sentence on what it gets done; `## Rules`; `## When you need more`; `## Developing this skill` (only
  when it has no development reference); `## Your setup` last (locally only if it has content; the public package always has it).
  No persona intro, no history.
- **Budget by how it is used** (frontmatter not counted; 650 is the hard line `scripts/skill_check.mjs` enforces).
  The body is read in full on every load; the detail an agent needs only for some tasks goes to `reference/*.md`,
  which costs nothing until opened.
  - **A card, about 300 words,** when agents load it on their own during routine work and most loads use only part of
    it (a ship, a test run, a screen, an `.md` file): only what every load needs, the rest in references.
  - **Up to about 600 words** only when every load uses nearly every rule: a skill the owner starts by name for a whole
    session, or a build that follows the whole method (a brainstorm, an Ordynator run, a story animation).
  - Unsure: count how often it loads (`Skill` calls in `~/.claude/projects/*/*.jsonl`, last 30 days); the most loaded
    skills are cards.
- **`## Rules`** holds what prevents real mistakes: each rule one line with its reason. A rule an agent must know
  before it knows which reference to open stays here; when a check shows agents missing a rule, it moves back here.
- **`## When you need more`:** one line per reference (and script): the path plus the question it answers, so an agent
  picks the right one without opening the others. Add a plain line never to glob or bulk-read big folders.
- **References:** named by what they answer (`reference/train.md`, never `details.md`); one level deep (a reference
  never sends the reader to another reference); a contents list at the top of any reference over 100 lines.
- **Every skill has a development place:** how to change the skill, kept apart from how to use it. A short skill with
  no references: a section `## Developing this skill`; any other: a reference named `development`, indexed as not
  read during normal use. It holds: (1) rules stay general: a lesson becomes the principle behind it, serving every future
  case, while the concrete case sits beside it as a dated example, never as the rule; (2) where each kind of lesson
  goes (this skill, a parent or sibling skill, a project's own file); (3) the evidence behind the rules (measurements,
  prime examples, dated); (4) what was tried and dropped, and why. Model: the Ordynator skill's development reference. A skill
  gets one when it is next changed, never in a sweep; `skill_check.mjs` lists the skills still without one.
- **Move, never cut:** slimming a skill moves every passage into a reference. A passage that looks dead (outdated,
  repeated elsewhere) stays and goes on a list for the owner with the reason; it is deleted only after their yes.
- **Propose before you write:** a new or changed rule in any skill goes to the owner as a short numbered list first
  (each rule, its reason, where it goes); write only the ones they say yes to.
- **Opus (GPT Astra) writes and reviews skills.** Slimming one: compare the old `SKILL.md` (`git show HEAD:<path>`) with the new
  files passage by passage, so nothing is lost, then read the new `SKILL.md` as a reviewer.
- **Check:** `node <md skill>/scripts/skill_check.mjs [skill folder]` lists every skill over budget, every
  missing, orphan or nested reference. Then give a fresh Haiku (GPT Luna) agent a real task that needs a reference: a miss means
  the index line or a rule is wrong.
- Tables are fine where a lookup reads better than a list.
- **Two layers, so any skill packages as is:** the body stays universal, so another developer could use it unchanged.
  General personal facts (who the owner is, their PC, shell, servers, standing approvals) live only in the global
  `CLAUDE.md`; never repeat them in a skill. A skill's own personal facts (its paths, aliases, the owner's habits with
  it) live only in its last section `## Your setup`, in `SKILL.md` or a reference. Packaging empties those sections
  to a "fill this in locally" note (and adds one to every SKILL.md), so each user's agent writes their own facts
  there; it fails on any personal hit: `scripts/package_skills.py`. Paths to a sibling skill: `${CLAUDE_SKILL_DIR}/../<skill>/`
  in `SKILL.md` (works installed by hand and as a plugin).
- A rule that must hold every time belongs in a hook, not in skill text.

## Your setup
Empty in the public package. This user's own facts go here: their computer and OS, shell, hardware, servers,
paths, accounts and habits with this skill. When a step needs one that is missing, find it on the machine or ask
the user once, then write it here as a short line, so the rest of this skill stays the same for everyone.
