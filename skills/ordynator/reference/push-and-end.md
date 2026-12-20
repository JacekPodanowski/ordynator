# Push, ship and the end check

Who pushes and when, a rejected push, the ship step, the end check and the final message. `ordynator-quick` uses the
same rules.

## Push
Lanes never push. You push `main` after each finished lane and at the end. Rejected: `git fetch` + `git merge origin/main`
(a merge, never rebase/force). Conflict: one Sonnet (GPT Sol) lane resolves it, or report if it is a design choice.
Check the repo for GitHub Actions workflows before pushing (ask first if a push would trigger one). The project's ship step
(from its `CLAUDE.md`) runs once at the end, by you only, if the project has one and the standing yes covers it.

## End check
`git status` clean of the run's files · `git branch` = `main` (+ claimed) · `git worktree list` one line · `git stash list` empty.
Final message, result first: what is done, then "Waiting for you" (each item: why + smallest action) or "Nothing for you".
Add a 3–5 line review only if something really slowed the run.
**The owner's steps are scripts per topic** (the owner's own rule, if their CLAUDE.md has one): one self-checking script named after
what it does, which reports ✓/✗ per step and says "already done" when run again. Lead the report with its full-path command, then
only what no script can do (a look at the screen, a login, a phone tap).

## Handoff ("write a handoff", "handoff", "I'll start a new session")
The next Ordynator starts cold, so the board must tell it everything; no separate handoff file.
1. Stop the watch; ask running lanes to stop cleanly (as when stopping lanes for quota) and wait for their reports.
2. Push every repo the run touched; run the end check.
3. Make the board true: North Star mode → ROADMAP tags and `→` lines; project mode → `TODO/ORDYNATOR_PLAN.md` cells.
   Each stopped or `partly` plan keeps its `**Lane:** <id> · agent <agentId>` meta line and its next step in the plan,
   so the next run relaunches it with `Recover:`. Small loose ends become QUICK tasks, each naming its repo.
4. Write one `## HANDOFF` section right above `## ROADMAP` (project mode: at the top of `ORDYNATOR_PLAN.md`), at most
   12 lines, replacing any old one: date and time (UTC), quota and its reset time, a 2-4 line summary of what the
   session did, the stopped lanes (plan, next step, agent id), what to launch first and why, what waits for the owner,
   and leftovers that are not the run's (dirty files, branches). Commit and push it.
5. The next run reads `## HANDOFF` first, acts on it, and deletes it in its first board commit.
Reply: the handoff is in the board, the one command for the new session, and when to start it (after the quota reset if
the window is spent).
