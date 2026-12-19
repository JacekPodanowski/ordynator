---
name: md
description: How to write any Markdown file people and agents read - plans, README, VISION, DESIGN, docs, TODO, QUICK, FOR_YOU, SKILL.md. Use when creating, rewriting or reshaping an .md file, or turning notes into a plan or doc. Not for code comments or generated files.
---

# Markdown

The shared rules for every `.md` file; open only the reference of the type you write (it never repeats these).


## Rules
- **Header:** `# Title`, a blank line, one or two plain sentences on what the file is for (a plan names its level),
  then a divider of 50 `=` signs with a blank line above and below, then the type's meta lines. Never `---` or `***` as
  a divider. No header: raw notes, generated files, `TODO/ORDYNATOR_PLAN.md`.
- **Short, plain, skimmable,** for a raw editor; only what an agent cannot learn from the code; the current truth in the
  present tense. No filler, no changelog, no "(owner, date)" tags: git holds the history.
- One thought per bullet; a rule whose reason is not obvious reads `Don't X — instead Y — because Z`.
- No Markdown tables and no drawn ASCII boxes in docs people read (plans, README, VISION, DESIGN, TODO, DOCS); tables
  are fine in `SKILL.md`, skill references and machine contracts.
- **Owner's words:** turning notes into a plan or doc keeps every concrete detail and their key sentences verbatim as a
  quote. An open question is `**→ needs owner:**` in the file and is always asked in the chat.
- **Length:** the soft and hard limits are the table in the `md` rule (`~/.claude/rules/md.md`; `RULES.md` beside this
  file in a package). Over the limit: trim, compact or split, never cut silently.
- Old files are brought up to these rules only while you really work on them, never by a sweep.


## When you need more
reference/shared-rules.md # the full rules above: header, Scope & Rules, spacing, backticks, owner's words, budgets
File types: open only the one you write. Plans (North Star L0, Project Star L1, L2, L3), `TODO/QUICK.md` and `FOR_YOU.md` are
Ordynator's board: their format is `PLAN_FORMAT.md` in the `ordynator` skill folder.
reference/doc.md         # system doc in DOCS/ (Checked, Code)
reference/readme.md      # README.md
reference/vision.md      # VISION.md
reference/design.md      # DESIGN.md
reference/site-todo.md   # client site TODO.md with HISTORY
reference/notes-logs.md  # idea files, raw notes, rolling logs
reference/skill.md       # SKILL.md: frontmatter, body budget (card ~300 or ~600 words), references, checks
reference/development.md # changing this skill itself (not read while writing)

## Your setup
Empty in the public package. This user's own facts go here: their computer and OS, shell, hardware, servers,
paths, accounts and habits with this skill. When a step needs one that is missing, find it on the machine or ask
the user once, then write it here as a short line, so the rest of this skill stays the same for everyone.
