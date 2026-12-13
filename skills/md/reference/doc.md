# System doc (`DOCS/<TOPIC>.md`)

```
# Auth

How sign-in, sessions and roles work across Studio, sites and the admin app.

==================================================

**Checked:** 2026-12-11
**Code:** BACKEND/api/auth/, FRONTEND/src/STUDIO/auth/


## 1 · Sign-in
Present-tense facts. No TODOs, no "used to" history.
```

- `**Checked:**` and `**Code:**` stay within the first 12 lines: the stale-docs check (`TOOLS/docs/docs.mjs`) reads
  them. When you change the code a doc lists, bump `Checked:`; a new file of that system joins `Code:`.
- Behaviour that must last after a plan is done lives here, not in the plan.
