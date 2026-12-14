# Developing Ordynator: the measured numbers

Real data behind the skill's rules, so a change starts from numbers instead of recomputing them. Not read during a
run. Add each new measurement here with its date and sample size; replace a number when a bigger sample beats it.


## How to measure again
- **Lane transcripts:** `~/.claude/projects/<project>/<session>/subagents/agent-<id>.jsonl`, names in `.meta.json`
  (`agentType`, `model`, `description`). Kept 30 days (`cleanupPeriodDays`).
- **Count turns by unique `message.id`:** one turn is written as several lines (one per content block); counting lines
  doubles it.
- **A lane killed by a limit** ends with an assistant line of `model: "<synthetic>"`, `apiError: "usage_limit_reached"`
  and `apiErrorParams.rate_limit_info` (`rateLimitType`, `resetsAt`). `scripts/ordynator_tail.py` reads it.
- **Active minutes:** the sum of gaps between transcript lines under 10 minutes (longer gaps are resumes or waits).
- **Quota per leg:** the `· 5h a→b% · Nm` that Ordynator appends to each finished leg in the plan's `Legs` table.


## Lanes (42 lanes, 2026-11-14 to 2026-12-14)

| | Sonnet (39) | Opus (3, small sample) |
|---|---|---|
| Turns, median / max | 36 / 226 | 54 / 101 |
| Active minutes, median / max | 12 / 104 | 21 / 42 |
| Peak context, median / max | 123k / 433k | 136k / 251k |
| Input served from cache | 97% | 98% |

- A fresh lane reaches 60-100k context after its startup reads (`CLAUDE.md`, plan, key files).
- 6 of 42 lanes (14%) were killed by the 5h limit, 4 of them in the two runs that had 4 or more lanes at once.
- Turn cap 300: the largest real lane needed 226 turns.


## Prompt cache: 5 minutes vs 1 hour (27 lanes, 1,412 requests, 2026-12-13)
- Prices as multiples of normal input: write 1.25x (5 min) or 2x (1 h), read 0.1x.
- Lanes almost never pause: 97% of gaps between requests are under 3 minutes; 7 of 1,412 were over 5 minutes, and 6
  of those were over an hour (a 1-hour cache would not have survived them either).

| Cache | Cost of the same 27 lanes (no cache = 100) |
|---|---|
| none | 100 |
| 5 min | 13.1 |
| 1 h | 15.1 (+15%) |

- **Decision:** lanes keep the default 5 minutes. The 1-hour cache pays only with pauses of 5-60 minutes, which lanes
  do not have.
- **The Ordynator itself** idles between lane reports, so it is the one place the 1-hour cache fits. The main session
  on a subscription gets 1 hour by default (per the Claude Code docs, not measured here).


## Legs: splitting long lanes (the 4 longest of the 27, 2026-12-13)
Simulated as two lanes split at half, including the second lane's fresh startup reads:

| Lane | Peak context | After startup reads | Saving from the split |
|---|---|---|---|
| 113 turns | 237k | 63k | 23% |
| 129 turns | 416k | 109k | 26% |
| 140 turns | 256k | 61k | 21% |
| 226 turns | 433k | 95k | 29% |

- About 13% cheaper over all lanes (short lanes do not change).
- Every turn re-sends the whole context, so a long lane drags old file reads and test output through every turn; a
  fresh leg pays its startup reads once.
- Plan size alone does not predict a long lane (19 tasks took 11 turns because most was already built); count open
  stages only. Big files make a lane heavy too (400k in 61 turns).
- **Decision:** legs of about 5 stages; plans of up to 5 open stages stay one lane.


## Quota burn (5h window)
- **2026-12-14 run:** the last reading was 79% at 13:00; lanes died at 13:18 (100%). That is about 21% in 18 minutes,
  roughly 67% per hour, with 4 lanes (2 on Opus) plus a ship's test run plus the Ordynator (Opus). It works out to
  roughly 13-17% of the 5h window per heavy lane-hour. Window resets at 16:30, so the run lost over 3 hours.
- Same run: the whole 5h window went in about 3 hours.
- What the limit table means at that burn: 3 lanes ≈ 40-50%/h, so 70% → 90% in about 25-30 minutes; one 5-minute watch
  step overshoots by at most ~4-6%. That is why the watch checks every 5 minutes and the soft stop is at 90%.
- Per model per hour: not measured yet. Once about 10 legs ran `alone`, take the median of their `5h a→b% · Nm` per
  model and write it here and in `TIMES.md`.
- **Weekly (2026-12-14):** 15% used with 34 hours to the reset. The weekly limit was nowhere near binding; the 5h
  window is the one that stops runs. Keep the weekly limits as they are until a week ends above ~60%.


## Recovering a dead lane: fresh leg vs resume
- **Resume is not on offer across sessions:** a subagent is reachable by `SendMessage` only from the session that
  launched it (after `claude --resume` of that very session). The Agent tool's `resume` was removed in v2.1.77.
- **Even when possible, fresh is cheaper:** the killed lanes held 73-256k context (median ~120k). After a limit wait the
  cache is cold, so a resume first re-writes all of it at 1.25x (~150k-equivalent), then drags ~120k+ through every
  turn. A fresh lane writes 60-100k once and grows from there: over a ~36-turn leg it saves about
  (120k - 80k) × 0.1 × 36 ≈ 140k-equivalent, the same 20-30% as the legs measurement.
- **Decision:** the plan's meta line keeps `**Lane:** A2 · agent <id>`; a new Ordynator relaunches the leg fresh with
  `Recover:`, and the lane reads `ordynator_tail.py` (~3-5k tokens) for the half-done files.
- 2026-12-14: a killed lane left 12 uncommitted files; without the tail a fresh lane would not know they were
  half-done work.


## Tried and dropped
- **1-hour cache for lanes:** +15% cost (above).
- **A lane stopping itself when its context is "too big":** a lane cannot see its context size; legs split by stage count.
- **Turn cap 150:** would have cut several real lanes (the longest needed 226).
- **Checking the quota after each lane report:** a lane report says nothing new about the quota; 4 lanes ran 18 minutes
  past a 79% reading with no report and died. Replaced by a reading before each launch plus the 5-minute watch.
- **Extra lanes for "something unexpected":** led to 4-5 lanes in a run; only the owner's order opens a 4th lane now.
- **Owner's review of outside ideas (2026-12-14, from a search of other orchestrators: Superpowers, claude-squad,
  ccusage, task-master):** no per-leg review agent (lanes verify their own work); no burn-rate forecast for now (the
  5-min watch covers it; revisit with the per-leg quota data); no worktree per lane (more merges, rare collisions);
  the Ordynator keeps the default 1-hour cache of the main session.
