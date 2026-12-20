# Plan format: stars, L2, L3, QUICK.md, FOR_YOU.md

Format of every plan and board file Ordynator reads. Run mechanics (`TODO/ORDYNATOR_PLAN.md`, lanes, linked plans,
quota) live in `PLAN_RULES.md` next to this file; stage times in `TIMES.md`. Contents: Levels · Length · Meta lines ·
Stages · L2 layout · L3 layout · North Star · Project Star · `TODO/QUICK.md` · `FOR_YOU.md` · Markers.

## Levels

- **L0 `___NORTH_STAR___.md`** (optional, in the folder that holds all your projects): what matters now across all
  projects. Macro initiatives, short
  subtasks and links to project stars only (to L2 plans while a repo has no star yet).
- **L1 `__PROJECT_STAR__.md`** (one per repo, at its root): the North Star inside one project. Its initiatives in
  priority order, each linking to its L2/L3 plans. Work in the project outside it: same check as the North Star (why,
  time against use, add it if the owner agrees). It never holds steps or run state (that is `ORDYNATOR_PLAN.md`).
- **L2, concept plan:** the output of a brainstorm. Sections: `1 · Goal` · `2 · Today` (opt) · `3 · Decisions` (opt) ·
  `4 · Risks` (opt) · `5 · Open Questions` · `6 · Stages` · `7 · Done When`.
- **L3, build plan:** expands an approved L2 when the work starts; skipped only when the owner says to run straight from
  L2. Sections: `1 · Goal` · `2 · Today` (opt) · `3 · Files` (tree + `# comment`) · `4 · Decisions` (opt) · `5 · Steps`
  · `6 · Done When` · `7 · Cutover / Live Risks` (only for live or migration hazards).
- Links go down one level: North Star → project star → L2 → L3. An L2/L3 meta line reads
  `Part of: __PROJECT_STAR__.md · ...`; a repo without a project star points to `___NORTH_STAR___.md`.
- Sections are numbered `## N · Title`. An optional `## 0 · Current Work Status` above `## 1` holds live progress
  while work is in flight; delete it when the work is done.


## Length

Soft / hard line limits: star 50-100 / 150, L2 200 / 250, L3 300 / 500 (your own length rules win). The run table
holds only its table.


## Meta lines (under the divider)

```
**Status:** Ready · **Priority:** High · **Model:** Sonnet (GPT Sol) · **Progress:** 2/5
Part of: __PROJECT_STAR__.md · Touches: <systems or files>
```

- The first line starting `**Status:**` within the first 12 lines; ordynator reads it. Values start with a capital
  letter and are matched case blind. `Progress` is optional.
- **Status:** `Notes` raw, untouched · `Brainstorm` has an open question, a `TBD` or a needed design decision anywhere ·
  `Waiting` blocked on a `FOR_YOU.md` item · `Ready` no open question, at least one stage · `Running` set by ordynator
  at launch · `Done` set by the executor.
- **Priority:** `High`, `Medium` or `Low`; `?` if unknown (prepare asks).
- **Lane:** written by Ordynator at each launch, `**Lane:** A2 · agent <agentId>`: which lane runs it and the agent id
  a later run recovers it by. Lanes leave it as it is.
- **Model:** the plan's main model; the `Legs` table (below) decides per leg. Which model fits: `PLAN_RULES.md` §1.

## Stages

- L2: one bullet each: `- [ ] **Stage N · Title (Model, ~time):** what it delivers. Files: ... Verify: ...`
- L3: a block each:

```
### Stage 2 · Parser accepts the new header (~20m)
**Model:** Sonnet (GPT Sol) · **Needs:** Stage 1 · **Files:** `TOOLS/docs/docs.mjs`, `TOOLS/docs/docs.test.mjs`
- [ ] step
Verify: `node --test TOOLS/docs` passes; INDEX.md lists Checked dates.
```

- `Files` lists exact paths, so lanes can check for overlap. `Verify:` is a check anyone can run.
- **Size:** a stage is one tested, committed step (~15-60m). Every leg's last stage leaves a stable state a fresh
  agent can pick up from the plan alone.
- Times come from `TIMES.md`; a plan's time is the sum of its stages, never "a day".
- **Legs table** under the meta lines, above `## 1 · Goal` (L2 and L3), so the plan's shape shows at a glance;
  written by `new-idea`, run by Ordynator as written. Each leg is a fresh lane on one model, legs of one plan run one after another (rules: `PLAN_RULES.md` §1):

  | Leg | Stages | Model | Est | Why |
  |---|---|---|---|---|
  | 1 | 1-2 | Opus (GPT Astra) | ~1h15m | the push bug: tangled, failed before |
  | 2 | 4-8 | Sonnet (GPT Sol) | ~5h | clear building from the plan |

  Owner stages (a phone check) sit in no leg. A plan without the table runs as one lane on its meta `Model` (legs of
  ~5 when longer). The lane that finishes a leg writes `done` in its Leg cell (`1 · done`). A leg whose stages ship to
  Live has `Sonnet · ship` (GPT Sol) in its Model cell: it runs alone (`PLAN_RULES.md` §4).
- **A done stage collapses:** its heading gets `· done <sha> · took 12m`, and its steps, description and the story of
  how it was built are replaced by 1-2 lines of how it works now. Git keeps the rest; a long done section is noise.

## L2 layout (`TODO/Now/<NAME>.md`, or a root plan next to the North Star)

```
# Blog Module

L2 plan to give every client site a blog its owner can write from the phone, without touching the editor.

==================================================

**Status:** Brainstorm · **Priority:** High · **Model:** Opus (GPT Astra)
Part of: __PROJECT_STAR__.md · Touches: BACKEND/api/blog, the editor, the blog-writer skill

| Leg | Stages | Model | Est | Why |
|---|---|---|---|---|
| 1 | 1-3 | Sonnet (GPT Sol) | ~1h30m | data model, API, editor panel from the plan |


## 1 · Goal
The problem in 2-4 sentences, and what "solved" feels like. A `Success:` line (how anyone sees the problem is gone)
and an `Anti-goals:` line (what would be a failure even if it works).


## 2 · Today
How it works now, only what the reader needs, and the systems it touches (each with its change or "no change").


## 3 · Decisions
- **Storage:** posts live in the site DB, not in files, because ... (the owner's answers; your own calls marked "my call")


## 4 · Risks
- **SEO duplicates:** ... **Mitigation:** canonical URLs.


## 5 · Open Questions
- **→ needs owner:** one question per line, with the recommendation. None: write "None."


## 6 · Stages
- [ ] **Stage 1 · Data model (Sonnet (GPT Sol), ~20m):** what it delivers.


## 7 · Done When
- A check anyone can see or run.
```

## L3 layout

Same header (`L3 plan for ...`), then:

```
## 3 · Files
BACKEND/api/
├── models.py          # + Post model
└── views/blog.py      # new: list, detail, publish


## 5 · Steps
### Stage 1 · Post model and migration (~20m)
...
```

## North Star (`___NORTH_STAR___.md`, L0)

Header without a meta line, then `> **Scope & Rules:**`. Either `## ROADMAP` (numbered items in the order of work,
each `**Name** · <tag> · <plan path>` and an optional `→ <owner>: <what>` line; it is the board of the North Star mode,
`PLAN_RULES.md` §6) or the older `## Landscape Overview`: one bold group label per initiative
(`**[CURRENT] Launch the shop** — section 1`) with its short bullets, a blank line above each group. Then a numbered
section per initiative: a goal sentence, `Reference:` and 2-5 subtask checkboxes. At the end `## UP NEXT`,
`## QUICK TASKS` (no checkboxes: delete when done) and `## BACKLOG / IDEAS`.

## Project Star (`__PROJECT_STAR__.md`, L1)

Same shape as the North Star, one project deep. Header (`L1 project star for <project>: ...`) without a meta line, then
`> **Scope & Rules:**` with `Part of: ___NORTH_STAR___.md §N`. `## Landscape Overview` with one bold group per
initiative, then a numbered section per initiative: a goal sentence, `Plans:` (links to `TODO/Now/` or `Future/`) and
2-5 subtask checkboxes. At the end `## UP NEXT` and `## BACKLOG / IDEAS`. Small chores stay in `TODO/QUICK.md`.
Budget 50-100 lines.


# `TODO/QUICK.md`

The header plus `> **Scope & Rules:**`, then one block per item, deleted as soon as it is done:

```
# Fix the mobile menu overlap

**→ lane Q · Haiku · 5m · files: FRONTEND/src/SITES/shared/Menu.jsx** (GPT Luna)
What the owner wrote, kept in their words.
```

- The bold line under the title is filled in by `ordynator-prepare`: the lane line above, or
  `**→ needs owner: <question>**`.


# `FOR_YOU.md` (work parked for the owner)

Under `## Waiting for you`, one block per item:

```
### Cloudflare token for the new zone
What: the DNS step for example.com cannot finish.
Why you: only you can create the token (login).
Steps: 1. https://dash.cloudflare.com/profile/api-tokens → Create → "Edit zone DNS" ...
```

- Steps are a paste-ready command or an exact click path. Retry an item yourself before handing it over.
- Delete the block once it is solved.


## Markers

- An open question in any board file: `**→ needs owner: <question>**`, always also asked in the chat. A lane report
  line for the owner: `FOR OWNER`. Older files may carry the owner's name in place of `owner` (`needs <name>`): read
  them the same, and write `owner` when you touch them.
