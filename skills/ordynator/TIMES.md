# Time table (planner uses it for stage times)

| Task type | Haiku | Sonnet |
|---|---|---|
| Doc edit, small text change (legal or long doc: 10m) | 5–10m | 5–10m |
| Small code fix + its tests | 10m | 10m |
| Feature task (code + tests) | — | 15–25m |
| Big change (several files, new flow) | — | 30–45m |
| E2e spec for one flow (no new code) | — | 15m |
| Sweep or index over many files | 15–20m | — |

Calibrated 2026-11-23 on ~80 finished tasks: real times were about 70% of the old estimates (feature and big rows lowered).
Rule: a whole plan is the sum of its tasks. Never "a day" or "a few days".
The executors' `took Xm` notes are read by `ordynator-document`, which changes a cell only when real times differ
clearly (more than about 30%).
