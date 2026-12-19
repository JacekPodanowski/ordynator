# Developing the md skill

How this skill is changed. Not read while writing a file.

## Rules stay general
- A lesson from one file becomes a rule for its whole file type (one layout reference per type), or for every file
  when it holds for all of them (the skill body). The file that taught it is a dated example, never the rule.
- A new file type gets its own layout reference only after the owner's yes (the global `md` rule says so).
- Length budgets change only with a reason seen in real files (a budget every file of a type breaks is wrong; one file
  breaking it needs compacting).

## Where a lesson goes
| The lesson holds for | It goes to |
|---|---|
| every Markdown file | this skill's body |
| one file type | that type's layout reference here |
| how skills are written | the skill layout reference here, and `skill_check.mjs` when a script can check it |
| one project's docs | that project's `CLAUDE.md` or docs index |

## Decisions
- **This skill is a card** (2026-12-19, owner's yes): agents load it on their own for any `.md` write and use only
  part of it, so the body keeps the short form of the shared rules plus the index; their full text moved, unchanged, to
  the shared-rules reference; nothing cut.
- **Every skill has a development place** (2026-12-16, after a design session whose lessons had no obvious home):
  a section in a short skill, `reference/development.md` in one with references; the checker lists the skills still
  without one as a note, not a problem, so no unrelated commit is blocked. Model: Ordynator's measured-numbers file.
