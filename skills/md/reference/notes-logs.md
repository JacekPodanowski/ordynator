# Idea files, raw notes, rolling logs

- **Idea file:** `# Title`, a summary, free sections; no timelines, no checkboxes.
- **Raw notes** (dictated, like `rozwazania.md`): no header and no rules. Never rewrite them: turn them into a plan (the
  plan layout) and keep the note until the owner deletes it.
- **Rolling log** (`SHIP/SHIP_LOG.md`, `SHIP/SHIP_ERRORS.md`): the header plus `> **Scope & Rules:**`, then entries,
  newest first, capped at 15-20. The full history lives in `.jsonl` or git. Ship error blocks keep their heading
  `# Ship: <kind> in <phase> (<date>)` (`TOOLS/ship_failure.mjs` reads it).
