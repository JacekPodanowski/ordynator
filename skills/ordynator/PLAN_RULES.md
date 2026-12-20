# Ordynator run mechanics (for every skill that sorts or runs plans)

Plan format: `PLAN_FORMAT.md` next to this file (header, meta line, statuses, stages). Ordynator reads only a plan's
title and its meta line (the first line starting `**Status:**` within the first 12 lines). Values are matched case-blind.

## 1 · Sizing, models and legs

- **Opus** (GPT Astra) for hard or tangled work: designing or building a system (a ship system, a new architecture), debugging
  that already failed more than once, and anything that must look or read great (showcase UI, a one-page site,
  campaign texts, films, skills and rules). **Sonnet** (GPT Sol) for clear work: building from a precise plan, tests, deploys,
  and the "test it" stage after an Opus (GPT Astra) build. **Haiku** (GPT Luna) only as a helper inside a lane: a big simple step (a sweep
  or index over many files, a long test or screenshot run, about 15 minutes of mechanical work or more), never under
  about 10 minutes.
- **A leg** is a run of back-to-back stages on one model, at most ~5 stages, each a fresh lane. Legs of one plan
  run one after another, never side by side. The plan's `Legs` table (`PLAN_FORMAT.md`) holds them.
- **Split only when it pays.** A fresh lane re-reads 60-100k of context, so: a stage on another model under ~30m
  joins the leg next to it and runs on that leg's model (a leg's model is never raised or lowered for one short
  stage; a short stage that truly needs Opus (GPT Astra), like a showcase screen, may stay its own short leg); a short
  plan on one model is one lane; design work sits together in one leg, early, so the build legs follow a settled
  design. A Sonnet (GPT Sol) leg over ~5 stages splits at a stable stage boundary.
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
- **Strict priority (High > Medium > Low):** the plan's meta `Priority`, or its North Star roadmap section. A plan
  launches only when no higher-priority plan is still Ready, Running or has a next leg to start; every higher plan is
  Done or truly blocked (Brainstorm, Waiting / `waiting` for the owner, or `Needs` unmet by work that cannot run). Free
  quota slots stay empty rather than take lower work. Within the open level, every Ready lane with no unmet `Needs`
  starts at once. A lower lane already running gets a soft stop (`reference/quota.md`) when higher work becomes Ready
  or the quota is tight, and relaunches later as a fresh leg. Lane Q is exempt (it always runs besides) unless the plan
  or roadmap says otherwise.

## 4 · The run table `TODO/ORDYNATOR_PLAN.md`

The Ordynator plan: which lane runs what, never the project's priorities (those live in `__PROJECT_STAR__.md`).

A machine contract: one table, written only by `prepare` and by Ordynator (a one-cell edit per event). It is the claim
board too. Keep the first line starting `Prepared:` and the table columns exactly. Status words in the table may be
lowercase; matching is case-blind.

```markdown
Prepared: 2026-11-06 a1b2c3d · Ready: 5 · Brainstorm: 3 · Waiting for you: 2 · Future: 4

| Lane | Plan | Priority | Model | Stages | Est | Status |
|---|---|---|---|---|---|---|
| A1 | [SHIP_PLAN](Now/SHIP_PLAN.md) | high | opus (GPT Astra) | 1-2 | ~1h | done d4e5f6 |
| A2 | [SHIP_PLAN](Now/SHIP_PLAN.md) | high | sonnet (GPT Sol) | 3-5 | ~40m | ready |
| Q | [QUICK 1,3,4](QUICK.md) | high | per task | 0/3 | ~15m | ready |
| — | [BLOG_MODULE](Now/BLOG_MODULE.md) | high | — | — | — | brainstorm |
```

- `Prepared:` carries the date and the short sha of HEAD when prepared.
- One row per leg (A1, A2…), copied from the plan's `Legs` table; a plan without one is one row on its meta `Model`.
- **A leg that ships to Live** (runs the project's ship or deploy command) carries `ship` in its Model cell
  (`sonnet · ship` (GPT Sol)); `prepare` adds it when a leg's stages ship and the mark is missing. Such a leg runs alone.
- Order: priority, then dependencies, then shortest first.
- Lanes whose `Files` overlap still run together (first holder keeps a file, the other does its other stages first and
  reports `partly`). Use `Needs:` only for a real dependency (needs the other lane's output), not for shared files.
- All ready quick tasks go into one lane `Q`; **each quick task carries its own model** (`haiku` (GPT Luna) only for the very easy,
  `sonnet` (GPT Sol) or `opus` (GPT Astra) for real code or anything important), and lane Q runs each task on the model it names.
  Lane Q is the one exception to "lanes never edit `QUICK.md`": it ticks its own items and adds `done <sha> · took Xm`.
  Its count is the number of its unticked items. `prepare` writes the files of each quick item it puts in Q.
- `QUICK.md` items get a bold line directly under the title: `**→ lane Q · haiku · 5m · files: …**` (GPT Luna) or
  `**→ needs owner: <one question>**`.
- A quick note is ready when it is one clear action, the files are known or easy to find, and it needs no owner decision
  and no live or risky step. Give each quick task the model its importance needs: Haiku (GPT Luna) for the mega easy ones only.
- A plan's final check stage (tests, routing scripts, Docker) is an agent stage, never a `FOR_YOU.md` item. Only a look
  with the owner's own eyes or a real decision is theirs. Commands handed to the owner match their shell.

## 5 · Quota (summary; the run applies it)

Use the current runtime's quota before each wave and every five minutes (`reference/quota.md`).
Session capacity always caps parallelism.

- Lanes: max 3 planned; USER lanes (the owner's order mid-run) up to 5 in all. **Lane Q always launches in the first
  wave, whatever the priority of the plans** (quick tasks are small and important): it is extra to the 3 planned lanes and
  obeys the quota caps below like every lane.
- 5-hour: below 70% no quota cap; 70-80% max 2; 80-90% max 1. Weekly: below 80% no cap; 80-90% max 1. The lower wins.
- 90% of either: soft stop. Over the limit, or when higher-priority work becomes Ready (§3), the lowest lane in plan
  order gets a soft stop first (USER lanes last), so the important plans finish whole. The last 10% is the owner's.
- Unknown: no throttle; Claude Code waits and continues at a limit.
- 5-hour soft stop: the run waits for the reset and continues. Weekly soft stop: the run ends with a report.


## 6 · North Star mode (L0: one Ordynator over every repo)

Started in a folder whose `___NORTH_STAR___.md` has a `## ROADMAP` and that has no `TODO/` of its own (the folder that
holds all the projects). One Ordynator runs the whole roadmap with lanes; never one Ordynator per repo, because the
quota is one pool and every extra level re-reads its context.
- **The board is the ROADMAP:** numbered items in priority order, each `**Name** · <tag> · <plan path>` with an optional
  `→ <owner>: <what>` line. Tags: `ready`, `waiting`, `later (after N)`, `running` (a project run owns it), and during
  this run `running · lane A`. A `→` line under a `ready` item is a later owner step and never blocks its lane. The
  tags are the run table: no `ORDYNATOR_PLAN.md`, no `TODO/` and no `FOR_YOU.md` in that folder.
- **An item's repo** is the git repo holding its plan (`git -C <plan dir> rev-parse --show-toplevel`). An item that
  links only a project star, not a plan, is never a lane: it is `waiting` until a brainstorm makes its plan.
- **Handoff first:** a `## HANDOFF` section above `## ROADMAP` (written by the last run, `reference/push-and-end.md`)
  is read before anything else and acted on; delete it in this run's first board commit.
- **Prepare (inline, no file):** sync every repo on the roadmap (clean tree: `pull --ff-only`, else fetch only).
  Uncommitted edits in the North Star are the owner's: commit them by pathspec before the first tag edit. For each item
  read its plan's meta line and fix the tag to the truth: plan `Brainstorm`, or a `→ needs owner` that blocks its next
  stage → `waiting` with the `→` line; `Done` → tick the matching North Star subtask and delete the item; `Running`
  with a lane not of this run → `running`, left alone. Then ask every `→` line in the chat at once (the for-me retry
  first: two routes each), and launch.
- **Server check (every run, in Prepare), when `## Your setup` names a server status report:** read its first line
  from `origin/main` (a nightly job writes it; one report for every app). `OK` → nothing. `NEW` or `OPEN` → read the file's `####` problem blocks:
  - a block whose **For the agents** task is small (one repo, no owner decision, no redesign, no `.env` or credential
    change) and not yet in `QUICK TASKS` → add it there as `[<repo>] <the task sentence> (<report name> <seen date>)`,
    so lane Q fixes it this run; lane Q's commit message names the problem title. Once the fix is live, the main
    agent runs the report's done command from `## Your setup` (no asking), which drops it from the report at once; a fix that is committed but not live stays in it.
  - the **What you have to do** items, and problems that need a decision or a big rework → into the opening question
    list, in plain words (what breaks, for which app), each with a recommendation; a yes that becomes work → a QUICK
    task or a brainstorm.
  - In the first message, one line per NEW title, even when it is already a lane.
- **Lanes:** each `ready` item of the highest priority section still open (strict priority, §3: a lower section waits
  until every item above it is done or truly `waiting`) gets the next letter in order (A, B, C…): `Lane A. Plan: <full
  path>. Repo: <repo root>.`; the North Star's `QUICK TASKS` always run as lane Q, first wave (each task names its
  repo). Max 3 planned by the quota rules (§5); legs as in §1.
  Lanes in different repos never collide; lanes in one repo follow §4.
- **Events are tag edits** in the North Star, committed by pathspec in its repo: launch → `running · lane A`;
  `done` → delete the item (tick its subtask); `partly` → `ready`; a lane's `FOR OWNER` or a second failure →
  `waiting` with the `→` line. After `/compact`, re-read the ROADMAP first.
- **Push per repo** as in project mode (after each finished lane and at the end), in the lane's repo; a repo whose
  `CLAUDE.md` names a ship command pushes only through it, once at the end; a repo without a remote only commits.
  The end check runs in every repo the run touched.
- **A repo's own board stays its own:** its `TODO/QUICK.md`, plans off the roadmap and `FOR_YOU.md` are left to a
  project run; mention a repo's open `FOR_YOU.md` items in the final message, never copy them.

## Your setup
Empty in the public package. This user's own facts go here: their computer and OS, shell, hardware, servers,
paths, accounts and habits with this skill. When a step needs one that is missing, find it on the machine or ask
the user once, then write it here as a short line, so the rest of this skill stays the same for everyone.
