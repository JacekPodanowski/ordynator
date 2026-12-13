# Git cleanup recipe (used by ordynator-prepare, step 0)

Goal: one clean `main`, no lost work, only branches that are really being developed. Nothing is deleted until it is
checked and backed up.

## Hard rules
- Never `git reset --hard`, `git clean`, `git push --force`, or `git stash drop` on anything not yet backed up.
- Never delete a branch, worktree or stash whose unique content is neither in `main` nor in the backup.
- Leave other sessions' uncommitted work alone: report it.
- Bring work into `main` by merge, never by cherry-picking a copy (that is how duplicate commits appear).
- Never open `.env` files; `git status --short` names only. `git ls-files .github/workflows` must be empty before a push.
- Remove stray `*.bak*` files in a commit (git keeps history).

## Protected branches
Read the project `CLAUDE.md` (and the project's own ship or branch notes) for branches that must stay: a production
branch (e.g. `Live`), job/data branches written by cron jobs, a running ship's temp worktree and refs, branches claimed
as active in the task board. None listed: keep only `main` and `origin/main`, and ask about anything else with real content.
A local mirror of a production branch with no unique commits may go; never delete the remote one.

## Steps
1. **Stop and look.** `git worktree list`; make sure nothing writes to the repo now (deploy, cron, another session). If so, stop and say so.
2. **Backup first**, in `%TEMP%` or the scratchpad, never in the repo, and print every path:
   - `git bundle create <tmp>/<repo>-<date>.bundle --all`
   - each stash: `git stash show -p stash@{n} > <tmp>/stash-<n>.patch`
   - each worktree with changes: `git -C <wt> diff > <tmp>/<name>.patch`, plus its untracked files
3. **Inventory (read-only).** One table, a row per branch (local and remote), worktree and stash: last commit date;
   commits not in main (`git rev-list --count origin/main..<b>`); commits with no copy in main (`git cherry origin/main <b>`, count `+`);
   differing files (`git diff --stat origin/main...<b>`).
4. **Decide each item** after reading what it holds (`git log --oneline origin/main..<b>`, `git diff origin/main...<b>`):
   - already in main, or duplicate copy (same change, new SHA): delete
   - small missing content (a log line, a doc row, a one-line fix): carry over by hand onto main, commit, delete the branch
   - active work (recent commits, clearly in progress): keep
   - job or data branch, or protected: keep
   - unknown or old real work (a feature, a site, a dry run): never delete, ask
   - empty stash: drop; stash with changes: apply to a new branch, check, then decide as above
   Keep the decision table: it is the record of what was checked.
5. **Ask once.** Show the plan (keep / delete / carry over / ask), get one yes. Only "ask" items need more.
6. **Merge into one main.** Merge each active or carry-over branch into `main`. Resolve conflicts on purpose: read both sides, keep what is still true. Commit message names what was merged.
7. **Verify main has everything.** Per branch to delete: `git merge-base --is-ancestor <b> main`, or an empty diff of its files against main. Else it must be in the backup, or it stays.
8. **Delete one at a time:** stashes, then worktrees (`git worktree remove <path>`, `git worktree prune`), local branches (`git branch -d`; `-D` only after step 7), remote branches (`git push origin --delete <b>`).
9. **End state:** `git status` clean; `git worktree list` one line; `git branch -a` only kept branches; `git stash list` empty; `git rev-list --count origin/main..main` is 0 after the push.
10. **Push main** (fast-forward only). Report, result first: kept, deleted, carried over, asked, backup path.
11. **Ship** only through the project's ship command, when `main` is ahead of production and the project says so (standing yes, tests first). Never push a production branch by hand, never ship while a deletion runs.

## Common mistakes
Deleting a branch because its name looks old; dropping a stash without `git stash show -p`; deleting a worktree with uncommitted changes; a report without the backup path.
