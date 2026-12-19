# Sizing a request, and which plan owns it (step 0)

Whether a request is a quick task, a small change or a project; several problems in one request; editing the plan
that already owns the area; what may happen before their yes.

## 0 · Size it first
- **A quick, clear task** (everything that matters is in the request): just do it, say what you did. No plan.
- **A small change** (one session, no open design): agree the direction in chat, then build it now. No plan file.
- **A project:** the full skill below, ending in a plan.
- **Several separate problems in one request:** say so, one plan each, agree the order. When they meet, link them
  (PLAN_RULES "Linked plans"): the plan that receives a part keeps a `By:` stage pointing at the plan that builds it.
If it grows mid-way, say so and step up a size.

**Edit the plan that already owns it; do not breed plans.** Before you write a new plan file, look for the
plan that already covers this area (`TODO/Now/`, `TODO/Future/`). If one exists, the brainstorm rewrites that plan in place,
to its current state: new tasks, new `Decided` lines, finished history cut down. Never write a new plan whose tasks edit,
cut or finish another plan; that is two files for one problem, and the next agent has to read both. A new plan file is only
for a problem no plan owns yet, or a part that truly must wait for its own design session (then move it out, linked both ways).

**A new plan that replaces an old one: the old plan dies, no "replaced by".** Same topic or goal: overwrite the old plan in
place (one file, no links to fix). A different goal: write the new plan, take over from the old one only what the new
plan needs (a short "From the old plan" block sized to the old plan: the files it changed and what is already done, one line each, plus costly decisions, traps and every still-open task; never its task list or how it was built), then delete the old
plan and its roadmap or North Star entry in the same commit. Never document a replaced plan into `DOCS/`: docs follow the
finished code, written when the last plan of the chain is done, never from change history.

**Nothing gets built during the brainstorm.** Reading, recon and a throwaway test (step 2, quick recon) are fine; product code
waits for their yes (on the chat direction for a small change, on the plan for a project).
