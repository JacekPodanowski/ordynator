# Brain dump: from one raw message to plans and tasks

When the owner's message is a raw brain dump, prepare turns it into plans and tasks before the usual sorting.
Contents: what counts as a dump · the ledger (nothing lost) · where each item goes · models · the dump table.

## What counts as a dump (and what does not)
- **A dump:** one message (or a pasted note, a voice transcript) that holds several tasks, often across several
  projects, mixed with context, half-sentences and asides. The owner's thoughts are interleaved: one task can be
  spread over three places in the message.
- **Two skills, two levels of focus, no refusals:** prepare is wide (places everything, designs nothing);
  `ordynator-new-idea` is focused (designs ideas to the end, and splits several ideas into linked plans itself).
  Neither turns a message away. In prepare, a dump item that needs design thinking becomes a plan with status
  `Brainstorm`, and new-idea takes it from there.
- A dump runs the whole prepare (git, for-me, sorting, `ORDYNATOR_PLAN.md`); the dump steps sit right after the owner
  notes (step 3), so the new plans and tasks are sorted with everything else.

## The ledger: nothing may be lost
1. **Cut the message into atoms:** every separate task, wish, fact, constraint or preference is one numbered atom,
   written in the owner's own words. Merge the pieces of one task that are spread over the message into one atom,
   listing all their pieces. Keep the ledger in the session scratchpad, never in the repo.
2. **Give every atom a destination** (next section). A pure fact or preference with no task of its own still goes
   somewhere: into the `Decided` or notes section of the plan it shapes, or the project's `CLAUDE.md` when it is a
   lasting rule. "No action" is never a destination.
3. **Check the count before the summary:** every atom has a destination, and each destination quotes the atom's key
   sentences word for word (PLAN_RULES "Owner notes"). An atom you cannot place is a question in the step 7 batch,
   never a silent drop.

## Where each item goes
- **Find the project first:** name it from the words (site, app, repo); unsure → a question in the batch. A
  cross-project item in North Star mode is a root plan next to the North Star; a small cross-repo chore goes to its
  `QUICK TASKS` with the repo named.
- **An existing plan owns the area → add it there** (a task, a stage, or a `Decided` line); never breed a second plan.
- **Small and clear** (one lane, under about an hour, no open question) → a `QUICK.md` task with its bold `→` line.
- **Bigger and clear** → a new plan in `TODO/Now/` with stages, `Files` and times (`PLAN_FORMAT.md`, `TIMES.md`),
  status `Ready` only when nothing in it is open.
- **Unclear** (a design choice, "something like...", a goal without a way) → a new plan with status `Brainstorm`,
  the owner's words as quotes and the open questions listed, for `ordynator-new-idea`. Never invent the answer.
- **A problem with an unknown cause** ("slow on phones") is clear work, not a brainstorm: a plan whose first stage
  measures and finds the cause (the `optimize` method), the fix stages after it.
- **"Someday"** → a notes line in the plan that owns the area, or a `Notes` plan in `TODO/Future/` when none does.
- **One dump can make several plans,** one per separate problem; link them when one needs another (PLAN_RULES §2).
- North Star mode: each new plan or task also gets its roadmap item or tag (PLAN_RULES §6).

## Models: by importance, not by size
PLAN_RULES §1 decides. The trap in a dump is giving a small task a small model: a short task that must look or read
great (polishing a logo, a hero line, a campaign text, a skill) is Opus (GPT Astra) even at ten minutes. Haiku (GPT Luna) only for the
mega easy and mechanical. Every item in the dump table names its model, so the owner can raise or lower it.

## The dump table (first part of the summary)
A run that started from a dump opens its summary with this table, before the three usual parts, so the owner sees
at once what went where and can change a model or a place:

```
From your message (9 items, all placed)

| Item | Where | Model | Status |
|---|---|---|---|
| **Logo polish** | shop-site QUICK.md #4 | opus (GPT Astra) | ready |
| **Shop checkout flow** | shop-site TODO/Now/SHOP_CHECKOUT.md | sonnet (GPT Sol) | brainstorm |
| **Footer contrast** | added to shop-site UI_PLAN stage 3 | sonnet (GPT Sol) | ready |
```

One row per destination (atoms that went to the same place share a row), the owner's name for the thing in bold,
the place as project + file, the model, the status. The count line says whether every atom was placed; if not, the
missing ones are the first questions.
