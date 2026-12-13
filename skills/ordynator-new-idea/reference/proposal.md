# Choosing and proposing the winner, and the systems it touches (steps 5-6)

How many candidates, how they are scored, what the proposal holds, and the never-skipped check of every existing
system the change touches.

## 5 · Think wide privately, propose narrow
Privately, sketch 3 to 5 real candidates. Always include "do nothing / a doc line / a one-line change" and one
drastically different one (the inventor's question: what would delete this problem class instead of handling it?).
Drop any that fight what they told you. Score the rest on: ends the core problem, works the best, fewest moving parts.

Then propose **one**: the winner. Propose two only when they are genuinely tied, and even then say which you would pick
and why. For the winner give, short:
- what it is, in plain words, and why it ends the core problem;
- what it **deletes or avoids adding** (moving parts count before → after if it helps);
- how it catches its own errors;
- **the systems it touches** (step 6 below), each with the adjustment it needs;
- the mistakes to avoid.
Then one line per dropped candidate: why it lost. If the winner is "do nothing" or a one-line change, say so, do that
line if they agree, and stop: no plan.

## 6 · Systems it touches (never skip)
A new system that works alone but is not wired into what is already there is a bug. Example: R2 media storage was built
and worked, but the media cleanup knew nothing about it, so the cleanup was silently wrong. Before writing the plan, ask
of the thing being built or changed (the data, file, resource or behaviour):
- **Who else creates, reads, moves, copies or deletes it?** Cleanup jobs, migrations, backups, imports and exports.
- **Who watches it?** Health checks, the nightly checks, the admin app endpoints, the dashboard, alerts, SEO.
- **Who ships or builds it?** `ship.sh`, build plugins, the prerender, the site manifest, Docker and compose limits.
- **Who describes it?** `DOCS/`, skills, `CLAUDE.md` rules, the tests that guard it.
Find them by grepping for the resource's names, paths and endpoints, not by memory. Every hit that needs a change
becomes a task (or a line in a task) in the plan; every hit that needs none is listed with "no change needed" so the
builder sees it was checked.
