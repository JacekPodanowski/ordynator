# FOR_YOU items, auto-approvals and the final summary (prepare steps 2 and 13)

How to check every `FOR_YOU.md` item before it is shown, which gated items count as approved, and the exact shape of
the summary that ends a prepare run.

## for-me always runs
**Prepare always includes `for-me` (step 2): never skip it, never report it as not run.** Do it at the very start of
the run, before sorting: really retry every `FOR_YOU.md` item (two routes each, per the `ordynator-for-me` skill),
delete what got solved, and list only what is truly left. A refused retry (classifier, deny rule) is not worked around:
the item stays, with the date and reason in one line.

## Check before you show
**Check before you show:** nothing goes on the printed lists unchecked. For every `FOR_YOU.md`
item (and every brainstorm line): (1) first check whether it is already done (run the check, look at the server or
file: e.g. `/opt/yes` was already gone, a setting was already applied); done → delete it. (2) Items are often fast: if
an agent can do it in a few minutes within the rules, **just do it** (a script run by the owner only where a deny
rule stops the agent). (3) Not fast: do not leave it as a bare line; turn it into a new plan (`TODO/Now/`, status
Notes/Brainstorm) or a `QUICK.md` task with its bold `→` line, and show it in the lists as that, not as work for the owner.
Only what truly needs the owner (login, secret, decision, deny rule they must lift) stays under "Waiting for you".

## Auto-approve gated items
Never park an item as "say <phrase> and an agent does it" (e.g. "go meet live"), and never leave a task waiting for a go-word.
During step 2/13, for every `FOR_YOU.md` item or plan task whose only blocker is the owner's yes to a step an agent can do
(a step the standing approvals in your CLAUDE.md cover): treat the yes as given, delete the
row, remove the "waits for ..." wording from the plan and `ORDYNATOR_PLAN.md`, and let the lane do it, with the undo note kept in the
plan. Report it in one line ("<item>: auto-approved, lane <X> does it"). Still parked: a login, a secret that must not pass
through chat, money/legal consent, the `permissions.deny` rules, GitHub Actions.

## Standing approvals
- **Standing approvals in your CLAUDE.md** (read-only server checks, for example) are used, never listed or asked.

## Step 13: the final summary
13. **Before printing, re-check both lists** (step 2 "Check before you show"): no item on them that is already done,
    that an agent could do now, or that should be a plan or quick task instead.
    **End with a clean summary, nothing else.** Three parts, in this order (a run that started from a brain dump
    opens with the dump table from the brain-dump reference, before part 1):

    1. **Brainstorms waiting:** a markdown table, columns `Plan | Priority | Open`. Plan names in **bold**, same
       columns every row (so they line up), a few words in `Open`. Order: medium first, then low.
    2. **Waiting for you:** a markdown table, columns `Item | Your step`, item names in **bold**, one row each, only
       what is left after the `for-me` retry.
    3. A divider line (`---`), then the counts, one per line:

```
Brainstorms waiting (13)

| Plan | Priority | Open |
|---|---|---|
| **UI_PLAN** | medium | /sites tile sizing |
| **SEO_SKILL** | low | SEO Expert end to end |

Waiting for you (7)

| Item | Your step |
|---|---|
| **SEO routine permission** | allow ship_seo.sh in routines |

---
13 plans wait for a brainstorm
7 items wait for you
4 plans + 5 quick lanes are ready: ~18h30m
```

    Then the run command in a code block:

```
Ordynator run, everything is prepared
```

    **Never print:** the commit sha, "wrote/pushed ORDYNATOR_PLAN.md", lane-by-lane descriptions, what changed in QUICK.md or
    priorities, or any paragraph of detail. Exception: one line per status change from step 4 ("<plan> is now Done: <reason>"). The owner reads the table in `TODO/ORDYNATOR_PLAN.md` if they want detail. Only add a line
    for something that needs them now (a question, a dead run you reset), one short line each.
