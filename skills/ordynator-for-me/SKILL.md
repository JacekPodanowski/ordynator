---
name: ordynator-for-me
description: "Use for TODO/FOR_YOU.md (\"for me\", \"what is waiting for me\", \"my list\"): retries each item yourself, then explains what is really left in simple steps."
model: sonnet  # (GPT Sol)
---

# Ordynator for-me

Goal: the list the owner sees is as short as possible. Read `TODO/FOR_YOU.md` (project) and fix it in place. In the
folder of a `___NORTH_STAR___.md` with a `## ROADMAP` (no `TODO/`), the list is its `→ <owner>:` lines: same steps,
fixed in the North Star (`ordynator/PLAN_RULES.md` §6).

1. **Retry every item yourself** (and per the autonomy rules in your CLAUDE.md, if any): try at least two routes (an API, a CLI, an existing
   token, a script, another path). Stay inside the fences: no `.env` reading, no secrets through chat, no GitHub Actions
   without a yes, no live/paid steps without the owner's approval, nothing a deny rule blocks. Solved → mark it done with one
   line (what, date, sha) or delete it.
2. **What is left**, in numbered steps, in plain words. Each step is one link, one click path, or one ready command in a
   code block (a ready script with its full path when a deny rule is the blocker; never text for the owner to copy). Say why you could not do it.
3. Keep entries short: no story, only the current state. Commit `FOR_YOU.md` by pathspec.
4. Answer in chat: "Nothing for you" or the short numbered list.

**Standing approvals** in your CLAUDE.md (read-only server checks, for example) are used, never listed or asked.
Writes, restarts and secrets stay fenced.
**Names, not IDs:** always write the site/plan/user name, never a bare ID; look it up first.
**Logins:** a real third-party sign-in is the owner's only and optional, never a `FOR_YOU.md` item while tests can run
stubbed. The agent runs everything else.

## Your setup
Empty in the public package. This user's own facts go here: their computer and OS, shell, hardware, servers,
paths, accounts and habits with this skill. When a step needs one that is missing, find it on the machine or ask
the user once, then write it here as a short line, so the rest of this skill stays the same for everyone.
