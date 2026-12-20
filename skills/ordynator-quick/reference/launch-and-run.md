# Quota, launching the groups and the run

The quota probe, the launch prompt per group, the first-wave table and ETA, and what to do on each group report.

## Quota
Use the same runtime and quota rules as the full run. Check before each wave and every five minutes.

## Launch: one subagent per group
- Launch up to five groups together within quota and available slots. Use each group's model.
  Claude Code uses `ordynator-lane`, `run_in_background: true`.
- Prompt, one line per group:
  `Quick group 2: items 4, 5. Plan: TODO/QUICK.md items 4, 5 only, in order. Repo: <path>. Do not edit TODO/QUICK.md: the run marks it. Other running groups: 1 (files …), 3 (files …).`
- First wave: one real markdown table in chat (not in a code block), one row per group, then one ETA line:

Agents are launched:

| Group | Items | Model | Files |
|---|---|---|---|
| 1 | 4, 5 | sonnet (GPT Sol) | .claude/skills/site-design, PROJECTS/*/TODO.md |
| 2 | 9 | haiku (GPT Luna) | FRONTEND/src/SITES/… |

ETA: ~25m (the longest group)

## While running
No polling, no chat. On a group report: `git log -1` to confirm each commit, then append `· done <sha>` to each finished
item's title line in `QUICK.md` (the run is the only writer of `QUICK.md`). `partly`: the unfinished items stay open for
the next run. `stopped`/failed: one retry of the group with the failure text; if it fails again, the failed item gets
`→ needs owner: <what failed, one line>` and the rest of the group is relaunched on its own.
Launch the next waiting group when a slot frees, with a quota reading first.
