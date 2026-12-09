# AGENTS.md

Instructions for any AI agent in this repository. `CLAUDE.md` imports this file. Keep under 120 lines.

## What this is
**{{Project}}** is {{one_sentence}}. The rule that shapes everything: **{{one_rule}}**.
**Profile:** {{profile}}  **Tier:** {{tier}}

## Read first
1. `docs/design.md`  2. `docs/roadmap.md`  3. `docs/decisions/` (grep the topic before deciding anything again)

## Non-negotiable rules
- {{rule}}
- ...

## Repository layout
One line per top-level entry; cite `docs/design.md §N`.

## How to work
1. Open `docs/roadmap.md` and take the first unticked line. The roadmap is the milestone: there are no milestone files, no plans and no generated current-state file at this tier.
2. Read the sections of `docs/design.md` the line rests on, and inspect the code it will change. Build what the line and the design call for, and no more.
3. Run the check that proves it, then tick the line and commit, the message starting with the line's first words.
4. A change to behaviour and the sentence in `docs/design.md` that describes it go in the same commit.
5. Before ending: run `python tools/check_docs.py --fix` and commit what it regenerates.
Past ten features, or when a second person or agent joins: stop and say so. Promotion to the standard tier is one feature of its own.

## Stopping rules
- Keep going when a step needs no input; put the status in the same message as the next action.
- Stop and ask before anything destructive (deleting data, force-pushing, rewriting history), anything outside this repository (pushing its own branch is fine), or anything that spends money.
- A question that doesn't block goes to `docs/OPEN-QUESTIONS.md` with the default you chose; continue on it.
- End each session with a report in this order: **Needs from you** → **Done** (with evidence summary lines) → **Findings** → **Next**.

## Commands
{{commands}}

## Conventions
- Cross-references: `docs/design.md §N.M`, `ADR <NNNN>`.
- Tests: only tests that pin a contract, reproduce a real bug, or guard an expensive invariant.
- Hard-to-reverse choices get an ADR; agents propose, humans accept.

## Don't
- {{deferred}}
- Don't build what no roadmap line and no design-doc sentence calls for. If you think the project needs it, it is a row in `docs/OPEN-QUESTIONS.md`.
- Don't build what the repository, the standard library or a dependency already here provides.
- Don't write an interface, base class, plugin point, configuration option or layer with one use, unless the design doc names it.
- Don't tick a line without running its check.
- Don't paste full test output as evidence; paste the summary line.
- Don't renumber sections in the design doc.
- Don't edit `docs/decisions/README.md` by hand; it is generated.

## Tool-specific notes
- Claude Code: `CLAUDE.md` is `@AGENTS.md` plus nothing.
- Codex: reads this natively.
- Others: point them here first.
