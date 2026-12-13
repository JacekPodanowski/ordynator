# Ordynator run mechanics (for every skill that sorts or runs plans)

Plan format: `PLAN_FORMAT.md` next to this file (header, meta line, statuses, stages). Ordynator reads only a plan's
title and its meta line (the first line starting `**Status:**` within the first 12 lines). Values are matched case-blind.

## 1 · Sizing

- Most plans are one lane of Sonnet stages. A section goes to a Haiku helper only when it is big and simple (a sweep or
  index over many files, a long test or screenshot run, about 15 minutes of mechanical work or more). Never split for the
  sake of it. Never use a helper for anything under about 10 minutes.
- A stage's time comes from `TIMES.md`. A whole plan is the sum of its stages; never "a day" or "a few days".
- `Files` must be exact so `prepare` can check overlap between lanes.

## 2 · Linked plans

When two plans meet (one builds a part that lands in the other), both carry a `## Linked plans` section under the
header: one line per link, `- [OTHER](OTHER.md): why, which stages`. Links are always two-way. The plan that receives
the part keeps a stage in place, marked `**By:** [OTHER](OTHER.md) Stage N · not built by this lane` instead of the
Model line, with `Verify: OTHER Stage N is done`. A lane skips `By:` stages and ticks them only when the other stage is
done; they do not count in its Progress or time. A real dependency across plans is `**Needs:** OTHER Stage N`.
`prepare` checks that every link has its partner and every `By:`/`Needs:` names a real stage.

## 3 · READY

- Ready means no open question, no `TBD`, at least one stage.
- Ready is set by `new-idea` at the end of a design, by `prepare` after their one-click approval of its proposed answers,
  **or by `prepare` on its own when it has a good reason**: the blocker is gone (a `FOR_YOU` item or a Waiting/Brainstorm
  question got solved or was already decided in the plan or their earlier answers) and the plan now has no open question,
  no `TBD` and has stages. `prepare` always says so: "<plan> is now Ready: <reason>".
- One small step from Ready (e.g. one simple item left for the owner): `prepare` names that step in its report
  ("1 simple thing left: ...") and offers it as a one-click approval.
- `prepare` moves a Ready plan down (to Brainstorm with the reason) if it finds an open question, a `TBD`, or no stages.
- Only part ready: `new-idea` splits it into two plans (plan-level status only; no per-stage gates).
- **Owner notes** in any file are handled first (any form, `grep -niE "owner.?note"`): do the note, or turn it into a
  task with the owner's key sentences kept verbatim as a quote, then delete the note.
- Priority only orders the launch queue (High first). It never holds a ready lane back: every Ready lane with no unmet
  `Needs` starts at once. Waiting plans (Brainstorm, Waiting) hold nothing back.

## 4 · The run table `TODO/ORDYNATOR_PLAN.md`

The Ordynator plan: which lane runs what, never the project's priorities (those live in `__PROJECT_STAR__.md`).

A machine contract: one table, written only by `prepare` and by Ordynator (a one-cell edit per event). It is the claim
board too. Keep the first line starting `Prepared:` and the table columns exactly. Status words in the table may be
lowercase; matching is case-blind.

```markdown
Prepared: 2026-11-06 a1b2c3d · Ready: 5 · Brainstorm: 3 · Waiting for you: 2 · Future: 4

| Lane | Plan | Priority | Model | Stages | Est | Status |
|---|---|---|---|---|---|---|
| A | [SHIP_PLAN](Now/SHIP_PLAN.md) | high | sonnet | 0/5 | ~40m | ready |
| Q | [QUICK 1,3,4](QUICK.md) | high | haiku | 0/3 | ~15m | ready |
| — | [BLOG_MODULE](Now/BLOG_MODULE.md) | high | — | — | — | brainstorm |
```

- `Prepared:` carries the date and the short sha of HEAD when prepared.
- Order: priority, then dependencies, then shortest first.
- Lanes whose `Files` overlap still run together (first holder keeps a file, the other does its other stages first and
  reports `partly`). Use `Needs:` only for a real dependency (needs the other lane's output), not for shared files.
- All ready quick tasks of one priority go into one Haiku lane `Q` (Sonnet only for a quick task that writes real code).
  Lane Q is the one exception to "lanes never edit `QUICK.md`": it ticks its own items and adds `done <sha> · took Xm`.
  Its count is the number of its unticked items. `prepare` writes the files of each quick item it puts in Q.
- `QUICK.md` items get a bold line directly under the title: `**→ lane Q · haiku · 5m · files: …**` or
  `**→ needs owner: <one question>**`.
- A quick note is ready when it is one clear action, the files are known or easy to find, and it needs no owner decision
  and no live or risky step. Give each quick task a model, Haiku first.
- A plan's final check stage (tests, routing scripts, Docker) is an agent stage, never a `FOR_YOU.md` item. Only a look
  with the owner's own eyes or a real decision is theirs. Commands handed to the owner match their shell.

## 5 · Quota (summary; the run applies it)

Source: `~/.claude/ordynator_usage.json` (`five_hour`, `seven_day`, each `used_percentage`, plus `written_at`), written
by the status line script `hooks/ordynator_usage.py`. Data older than 15 minutes counts as unknown.

- 5-hour: below 65% up to 5 lanes; 65% max 3; 75% max 2; 85% max 1. Weekly: below 80% up to 5; 80-90% max 3. The
  lower of the two wins.
- 90% of either: soft stop (no new lanes or tasks; running lanes finish their current task and report). The last 10%
  is the owner's.
- Unknown (file missing or older than 15 min): no throttle, up to 5 lanes; Claude Code waits and continues at a limit.
- 5-hour soft stop: the run waits for the reset and continues. Weekly soft stop: the run ends with a report.
