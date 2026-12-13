# Push, ship and the end check

Who pushes and when, a rejected push, the ship step, the end check and the final message. `ordynator-quick` uses the
same rules.

## Push
Lanes never push. You push `main` after each finished lane and at the end. Rejected: `git fetch` + `git merge origin/main`
(a merge, never rebase/force). Conflict: one Sonnet lane resolves it, or report if it is a design choice.
Check the repo for GitHub Actions workflows before pushing (ask first if a push would trigger one). The project's ship step
(from its `CLAUDE.md`) runs once at the end, by you only, if the project has one and the standing yes covers it.

## End check
`git status` clean of the run's files · `git branch` = `main` (+ claimed) · `git worktree list` one line · `git stash list` empty.
Final message, result first: what is done, then "Waiting for you" (each item: why + smallest action) or "Nothing for you".
Add a 3–5 line review only if something really slowed the run.
**The owner's steps are scripts per topic** (the owner's own rule, if their CLAUDE.md has one): one self-checking script named after
what it does, which reports ✓/✗ per step and says "already done" when run again. Lead the report with its full-path command, then
only what no script can do (a look at the screen, a login, a phone tap).
