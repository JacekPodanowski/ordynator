# Push, ship, clearing done items and the end

Who pushes, when a quick run ships, which done items leave `QUICK.md` and which are asked about, and the final message.

## Push and ship
Subagents never push. You push `main` after each finished item and at the end (`ordynator/reference/push-and-end.md`: fetch and merge on
reject, never force). Ship: follow `ordynator/reference/push-and-end.md` exactly (once at the end, only when the project's standing yes
covers it, and only if live code changed). A quick run that only changed docs or `TODO/` does not ship.

## Clear finished items from QUICK.md
Run this at the start of every quick run (for items done earlier) and again after the pushes. For each item marked `· done`:
- **Remove it** (title, `→` line and description; git keeps it) when it was tested (a passing test or build named in its
  done note) and needs no look from the owner: no UI to check, no live or phone check, no open follow-up, no `FOR_YOU` row.
- **Keep it and ask** when it is unclear: untested ("not run", "awaits Docker", "screenshots not taken"), a visible UI
  change, or any open step. Put the items in the final message as one question: "Remove these done items from QUICK?" with
  a recommendation each. Remove them only after their yes.
- Commit `QUICK.md` by pathspec (`TODO: quick clear done`) and push `main`.

## End
`ordynator/reference/push-and-end.md` end check, then a final message, result first: items done (one line each with the sha), items skipped
(why), items that need the owner (the smallest action, with commands in their shell where needed). "Nothing for you"
if none. Keep it short; add a review only if something really slowed the run.

## Mistakes to avoid
Putting every quick task in one subagent · one subagent per item when they belong together · launching a plan · touching `TODO/ORDYNATOR_PLAN.md` · a subagent editing `QUICK.md` · running
an item that has `needs owner` · two subagents writing one file at once · polling · chatting while subagents work · skipping
the preparation in step 1.
