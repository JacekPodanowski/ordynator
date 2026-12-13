# Reading, recon, diagnosis and the first message (steps 1-4)

What to read first, how deep the recon goes, the throwaway test, naming the core problem, and the one message with
the problem and the questions.

## 1 · Read what the owner gave you
The owner's message, every doc or plan they link (read it whole), and the owner notes in it and in related files
(`grep -rniE "owner.?note" TODO`, PLAN_RULES "Owner notes"). Then the standing answers: the project `CLAUDE.md`,
`TODO/README.md`, the `Decided` sections of related plans. Never ask what is already answered there.

## 2 · Quick recon (quick: minutes, not an audit)
Look just enough to talk sense: the code the idea touches (cite `path:line`, never design from memory of the code), the
`DOCS/` page for that system, what already exists that does part of it. For anything about Claude Code, the API, MCP,
hooks or skills, read the Claude docs first and cite the page. Stop when you can name the core problem and the main
options. Deeper digging belongs to the builder, or to a later step once they have confirmed the direction.
**Test, don't guess:** when the best option hangs on an unknown that only trying reveals (can this API do X, does
this browser allow Y, how fast is Z), try it with a tiny throwaway script in the scratchpad. It is never kept; bring
back only what it taught you.

## 3 · Diagnose the core problem
Ask yourself: what hurts, for whom, and why does it keep happening? The doc may describe a symptom ("media cleanup
misses files") while the core problem is one level down ("media lives in two places with no single owner"). Name the
core problem in one or two plain sentences. If it differs from what they wrote, that is the most valuable thing you will
say in this session: say it plainly.

## 4 · One message: the problem, then the questions
Send one message:
1. **"The core problem, as I see it:"** your one or two sentences, marked as your reading, plus a short "is this it?".
2. **Questions**, only the ones whose answer changes what gets built, in one numbered batch, each with your
   recommendation. The owner answers `yes` / `no` / `explain` per line (`yes to all`, `explain the rest`); after explaining,
   ask again only the explained ones. Include `Now/` vs `Future/` and priority if not known (default `Now/` when he
   wants it soon).

Rules for this message: no process talk, no "tell me how you like to work", no "would you like me to skip the
questions", no open "describe it to me" question. They gave you the input; you did the reading; ask what is truly unclear.
A guess they can correct ("I'm guessing this is because X keeps breaking?") beats a question. If nothing is unclear and
the problem is obvious, skip the questions and put the problem line on top of the proposal (step 5, think wide, propose narrow) in the same message.
