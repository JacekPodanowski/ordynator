---
name: md
description: How to write any Markdown file people and agents read - plans, README, VISION, DESIGN, docs, TODO, QUICK, FOR_YOU, SKILL.md. Use when creating, rewriting or reshaping an .md file, or turning notes into a plan or doc. Not for code comments or generated files.
---

# Markdown

The shared rules for every `.md` file; open only the reference of the type you write (it never repeats these).

## Header

```
# Title

One or two plain sentences: what this file is and what it is for (a plan names its level: "L2 plan for ...").

==================================================

<meta lines of the type, if it has them>
```

- A blank line under the title, then the summary.
- Every divider is 50 `=` signs with a blank line above and below: the one under the summary and any between big
  sections. Never `---` or `***` as a divider (without the blank line above, `=` turns the line above into a heading).
  YAML frontmatter keeps exactly `---`. Older files with `---` or 40 `=` are fine.
- `> **Scope & Rules:**` (2-4 sentences or short bullets) goes under the meta lines only in files with rules of their
  own (`___NORTH_STAR___.md`, `__PROJECT_STAR__.md`, `TODO/QUICK.md`, rolling logs).
- No header at all: raw notes, generated files, `TODO/ORDYNATOR_PLAN.md`.

## Writing

- Written for a raw editor: short, plain, skimmable. People and agents read the same file; never split one topic into a
  human file and an agent file.
- Write only what an agent cannot learn from the code. No filler, no intro persona, no changelog, no "(owner, date)"
  tags: git holds the history. State the current truth in the present tense.
- Spacing: two blank lines above every `##` heading; one blank line above each bold group label in a list
  (`**[CURRENT] ...**`); no blank lines between the bullets of one group.
- One thought per bullet. Break any line that turns into a wall (~300+ characters).
- A rule whose reason is not obvious reads `Don't X — instead Y — because Z`, so edge cases can be judged.
- Backticks only for paths, commands, routes and code names, never for ordinary words or statuses. Bold sparingly.
- No Markdown tables in docs people read (plans, README, VISION, DESIGN, TODO, DOCS): use lists. Tables are fine in
  `SKILL.md`, skill `reference/` files and machine contracts.
- No drawn ASCII box diagrams. A file tree (`├──` / `└──` with a `# comment` per line) is fine.

## Owner's words

- When you turn raw notes into a plan or doc, keep every concrete detail and the owner's key sentences verbatim as a quote
  (typos kept). Never smooth their meaning away. When you propose something better, keep their version visible next to
  yours with the trade-off.
- An open question in a file is marked `**→ needs owner:**` (`**→ needs client:**` in a site TODO). The question itself
  is always asked in the chat. Work parked mid-session goes to `FOR_YOU.md`.

## Length budgets (soft)

The soft and hard limits (every `CLAUDE.md`, stars, L2 and L3 plans, README / VISION / DESIGN, `SKILL.md`, docs) are
the table in the `md` rule (`~/.claude/rules/md.md`; `RULES.md` beside this file in a package). Also: rolling logs keep
the last 15-20 entries, a site TODO `## HISTORY` the last 10. Over the limit: trim, compact or split, never cut silently.

## Old files

Bring an old file up to these rules only while you really work on it, never by a sweep. A structural change: propose
an edit to this skill. A new kind of `.md` with no reference below: propose a layout to the owner; until then, these rules.

## Types (`reference/`)
Open only the one you write. Plans (North Star L0, Project Star L1, L2, L3), `TODO/QUICK.md` and `FOR_YOU.md` are
Ordynator's board: their format is `PLAN_FORMAT.md` in the `ordynator` skill folder.
reference/doc.md         # system doc in DOCS/ (Checked, Code)
reference/readme.md      # README.md
reference/vision.md      # VISION.md
reference/design.md      # DESIGN.md
reference/site-todo.md   # client site TODO.md with HISTORY
reference/notes-logs.md  # idea files, raw notes, rolling logs
reference/skill.md       # SKILL.md: frontmatter, ~600-word body, references, checks
