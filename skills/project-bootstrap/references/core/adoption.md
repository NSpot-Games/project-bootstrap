# Adoption

Two procedures get a project onto this kit: greenfield, for a project that doesn't exist yet, and brownfield, for one that already has code. Both end at the same place — a project with the tier-appropriate files in place, the linter passing, and a first session ready to open — but greenfield gets there by writing, and brownfield by recovering what the code and its history already know.

## 1. Greenfield

Each step below is a conversation with an agent (or with yourself) that ends in a file. Do not skip ahead to code — a milestone written before the design doc it depends on is a milestone against an imagined project.

**C0. Decide five things before writing anything.** The project's name and codename; the file naming convention (kebab-case, unnumbered, with the reading order stated in `<project>/DOCS.md` — numbered prefixes look tidy and then break every cross-reference the first time something is reordered); where the example instance will live (`<project>/cases/<id>/`, `<project>/fixtures/`, or similar — the architecture doc will cite it); the tier (`references/core/tiers.md §1`); and the profile (`references/profiles/README.md`). Changing the name or the naming convention later touches every file; deciding tier and profile now means every later step knows which design docs it is writing.

**C1. Brainstorm the project.** A conversation, no file yet: what it is, who it's for, what's hard, what the real alternatives are, what will not be built. Push on the hardest technical constraint early — it usually shapes the architecture more than anything decided on purpose. Write down only a list of decisions made and questions left open.

**C2 through C7. Write the profile's design docs, phase 1 only.** `references/profiles/<name>.md` names exactly which design docs the chosen profile calls for and gives each one's section outline; write them in the order that profile gives, one conversation per doc, covering phase 1 only (`references/core/long-horizon.md §3`) — later phases get their own design docs when they become `active`. Wherever the profile places its example instance — canonically C4 — write a complete, real instance of the project's central data or artifact, in the actual schema, before finishing whichever docs depend on it. This is the single highest-value step in the whole procedure: it exposes every field the schema is missing, every ambiguity a prose description hid, and every place a design doc hand-waved, in one sitting, in a way reasoning about the schema in the abstract never does. On the `game` profile, from `small` size up, these docs are written in groups instead, and give every system one page whatever its phase (`references/profiles/game/planning.md §3`).

**C8. Write the roadmap.** Milestones in order, each with a goal and, for phase 1's milestones, a measurable exit. Apply the rolling wave here (`references/core/long-horizon.md §1`): the current and next milestone are written out `planned`, with real exits and milestone files; everything beyond is `sketch` — a goal sentence in the roadmap and nothing more, until a phase review promotes it. Under full planning (`references/core/long-horizon.md §1a`) far milestones stay sketches too; their provisional detail is in the production plan. A game of `prototype` size has one milestone, M0, and no next one.

**C9. Generate process files from `assets/templates/`.** `<project>/AGENTS.md`, `<project>/CLAUDE.md`, `<project>/DOCS.md`, `<project>/docs/WORKFLOW.md`, `<project>/docs/GLOSSARY.md`, `<project>/docs/OPEN-QUESTIONS.md`, `<project>/docs/decisions/AGENTS.md`, `<project>/README.md`, and the milestone and plan files the rolling wave's current and next milestones need. Every `{{token}}` in a template is filled from what C0–C8 already decided — `{{Project}}` from the name, `{{profile}}` and `{{tier}}` from C0, `{{product}}` from the profile's primary design doc, and so on; the full list of tokens is `assets/templates/README.md`. A template copied into the project has no `{{` left in it once filled; the linter's `E005` check catches any that remain.

**C10. Run the linter.** `python tools/check_docs.py --root . --fix` — this checks the fresh project (every citation resolves, no leftover placeholders) and generates the four indexes (`references/core/parallel-agents.md §2`) for the first time. Fix whatever it reports before the first agent session opens.

**C11. Open the first session.** Open the current milestone's first feature and follow `<project>/docs/WORKFLOW.md`. This feature is nearly always "fold the schema gaps the example instance surfaced back into the data model" — C4's highest-value step almost always leaves gaps behind, and closing them first means the rest of the project builds on a schema that has already met reality once.

## 2. Brownfield

Brownfield replaces the writing steps with recovery steps: the code and its history already encode most of the decisions greenfield would otherwise start from scratch.

**1. Inventory.** Read the repository tree, the build and test commands (`package.json`, `Makefile`, `pyproject.toml`, or whatever the stack uses), any existing docs (a `README`, a wiki export, comments at the top of key files), the open issues in whatever tracker the project uses, and the recent commit history (`git log --oneline -50` or similar) to see what's actively moving. Nothing gets written yet; this pass tells the later steps where to look, and its findings become the "gaps found" that the first session closes (`§2`, step 7).

**2. Reverse-engineer the architecture doc from the code.** Walk the source tree module by module and write `<project>/docs/design/architecture.md` with header status `draft` (`references/core/doc-kinds.md §3`) and a "confidence" column alongside each module — high where tests and naming make the intent clear, low where the only evidence is the code's behaviour and a guess. It is marked `draft` because it was reverse-engineered from code and not yet confirmed by the people who built it; per `references/core/doc-kinds.md §3` it may still change on first contact, and the per-module confidence column says where that is most likely.

**3. Recover the data model from schemas, migrations, or types.** Find the schema wherever it actually lives — `*.sql` migrations, an ORM's model classes, a `prisma/schema.prisma`, hand-written types — and write it up as the profile's data-model doc (`references/profiles/<name>.md`). Then pull one real record from the running system or a fixture, anonymise anything personal, and write it up as the example instance doc; a model recovered from types alone still needs a real instance to expose what the types didn't capture.

**4. Backfill ADRs from git history and existing docs.** Search the commit history and any existing design notes for hard-to-reverse choices already made — a framework switch, a storage choice, an API shape locked in by clients. Search terms like `git log --all --grep="switch\|migrat\|decid\|instead of"` find some of them; reading the oldest design notes finds the rest. Each one becomes `<project>/docs/decisions/<NNNN>-decision-as-a-sentence.md` (`assets/templates/adr.md`) with `**Status:** accepted` and `**Date:**` the date the history records, or `recovered` when it records none — accepted immediately, since the choice was already made and lived with, not proposed for a human to weigh now. Decisions the bootstrap itself makes are `proposed`, as everywhere else (`SKILL.md §4`, step 4a).

**5. Write the design doc as a vision-and-current-state document.** Not "what we plan to build" but "what this is now and where it's headed" — the profile's primary design doc (`references/profiles/<name>.md`), grounded in steps 2–4 rather than imagined. Non-goals come from what the team has already declined, not from a fresh brainstorm: closed issues marked won't-fix, features requested and rejected, paths the architecture doc's confidence column flagged as deliberately avoided.

**6. Build the roadmap from the issue tracker.** Whatever is actively being worked becomes `<project>/docs/milestones/M1.md`, status `in progress`; the rest of the backlog becomes `sketch` milestones, grouped into phases in `<project>/docs/roadmap.md` the same way a greenfield roadmap would be (`references/core/long-horizon.md §1`). Issues stay in the tracker rather than being copied wholesale into the kit's files: a milestone or feature line cites the issue as `(tracker: #123)`, written last on the line, and the milestone file is authoritative for status — if the tracker and the milestone file disagree about whether something is done, the milestone file is right, because the tracker is not what the linter checks or what a session reads at Ground.

**7. Generate, lint, and open.** Generate the process files from `assets/templates/` as in greenfield's C9, filling tokens from what steps 1–6 recovered rather than from a fresh conversation. Run `python tools/check_docs.py --root . --fix`. Open the first session on a feature literally named "close the gaps the inventory found" (step 1) — recovered docs are drafts by construction, and the first session's job is to firm up whichever ones the rest of the team will touch first.

**A game with code, on the `game` profile,** follows `references/profiles/game/planning.md §9` instead, which uses steps 1 to 4 above and replaces the rest. A repository whose only code is a prototype does not come here: that section says which path it takes.

## 3. Which procedure

An empty repository — no code, nothing to recover — is greenfield. Any repository with real code in it is brownfield, even if that code is rough or partial (a game whose only code is a prototype is the exception: `references/profiles/game/planning.md §9`): there is more signal in the code than in re-deciding everything from a blank brainstorm. A repository with code but no docs is still brownfield, and in practice spends most of its effort in steps 2 through 4 (`§2`) — the architecture, the data model, and the ADR backfill — since there is nothing already written down to shortcut those.

A repository with no code but with documents already in it — vision notes, research, a spec, a journal — is neither: greenfield's blank brainstorm would throw the thinking away, and brownfield's recovery steps have no code to recover from. That is docs-first (`§4`): the existing documents are the brainstorm's input, and the first job is to say which of them are contract, which are history, and where they disagree. Any written thinking counts, however small — a six-line notes file is docs-first, because the point is not the volume but that a blank brainstorm would throw it away. A vendored design reference (mock-ups, tokens, component source the repository calls a reference, not a dependency) is not code: it does not make the repository brownfield.

## 4. Docs-first

Docs-first replaces the brainstorm (C1) with a reconciliation pass and adds a classification step before it; everything from C2 on is greenfield's.

A docs-first run reads this section in full at classification, before its first commit:
steps 1, 2 and 5 act in that commit.

1. **Inventory and classify** every existing document as *contract* (it becomes, or feeds, a
   design doc), *history* (a dated record of thinking: vision notes, journals, research;
   frozen, never edited, cited as history), or *external reference* (someone else's material).
   A pre-existing README is none of these: it is merged at `SKILL.md §4` step 3. Research is history. A
   contract stays *contract* on its map line after its design doc supersedes it; one whose
   design docs belong to a later phase is superseded by nothing yet, and the line names the
   phase. Hold the classification in the scratch list; it is written into `<project>/DOCS.md §1`
   at `SKILL.md §4` step 3a, in these three classes and no other.
2. **Fix names and inbound links first**, in one commit, if any file will be renamed or moved,
   so no later doc cites a path that then changes. History goes under `<project>/docs/history/`
   unless it already has a folder of its own, keeping each file's name unless it breaks the
   naming convention, in which case a kebab-case name for what the file is
   (`<project>/docs/history/first-conversations.md`, `<project>/docs/history/market-notes.md`),
   never a date prefix. A renamed file keeps its title even when the title repeats the old
   number: history is relinked, never edited. A plain-text mention of a moved file counts as an
   inbound link: relink it as a citation; the words around it may change only as far as the
   citation needs (a number becomes a path), never the sentence. This commit is the first on the
   bootstrap branch, carries the starting-SHA subject (`SKILL.md §1a`) and the linter config of step 5, and
   may share a session with step 3, since it writes no design doc.
3. **Reconcile instead of brainstorming from blank.** C1 becomes a reconciliation pass over the
   history: the decisions already taken (with their dates — an undated note's decisions take the
   note's commit date), the questions still open, and every contradiction between documents.
   Each contradiction is a decision the user makes before the design doc that depends on it is
   written; put them to the user one per message, hardest constraint first, as C1 would, unless
   the user batches. When the user takes your recommendation on a contradiction, the result is
   an *owner* decision, not a recommendation; a contradiction settled before `<project>/docs/OPEN-QUESTIONS.md` exists needs
   no row. With no contradictions, lead with C1's hardest technical constraint. Settle the stack here too, as `SKILL.md §3`(a) says.
4. **Derive, and say what supersedes what.** Each design doc is derived from the history with
   citations back to it, and its first paragraph states what it supersedes ("supersedes
   `<project>/docs/history/<file>.md` for <topic>"). History is never edited to match.
5. **Keep the linter off frozen prose.** History folders go into `citation_exclude` in
   `<project>/docs/.check_docs.toml`, written in the relink commit with the tier pinned
   `minimal` (`SKILL.md §1a`), so an anchor that no longer resolves in a dated note never forces a rewrite
   of the record. A folder that mixes contract and history is excluded whole. The questions the
   reconciliation leaves open go into `<project>/docs/OPEN-QUESTIONS.md` in the same commit or
   the next; the rule that the file travels with a design doc (`SKILL.md §3`(b)) applies once there is one.

Three things the steps rest on:

- Decisions already taken become ADRs at generation (`§2`, step 4, the same backfill brownfield
  does), dated as they were decided.
- The tier stays pinned `minimal` until the roadmap exists, `lite` from then, and the chosen
  tier at generation, so the read-only lint after every commit reports only what the bootstrap
  wrote. A dated note may cite a section since renumbered or a file since moved; the note is
  right for its date, and the linter must not pressure anyone into rewriting it.
- Where a design doc and the history differ, the difference is a decision, recorded in the
  design doc's changelog and, if hard to reverse, an ADR.

On the `game` profile, step 3 has three more parts: the four budgets in one message
(`references/profiles/game/planning.md §2`), the technology check
(`references/profiles/game/technology.md §4`) and, from `small` size up, the reading of the
existing design (`references/profiles/game/planning.md §9`). From `small` up the design docs then
follow `references/profiles/game/planning.md §3`, in groups and not one a session.

Then continue with `SKILL.md §3`(b): the profile's design docs, one per session, each behind its
gate, unless the paragraph above puts them in groups.

**When the documents are a design from the idea-to-design skill** — a vision folder whose README
carries a hook, a purpose, pillars, a decided table, a still-to-design table, a verdict and a
"Parked for later" list — read each part for what it is, and say so in the announcement:

| In the vision folder | Here |
|---|---|
| The README and the area files | *contract*: they feed the design docs, which supersede them |
| The alternatives file | *history*: cited for why an option was not taken, never edited |
| Hook and purpose | the opening of the primary design doc |
| Pillars | carried into the primary design doc word for word; each is proposed as a non-negotiable rule at generation |
| The decided table | step 3's decisions already taken: *owner*, dated by the commit that recorded each |
| Still-to-design rows marked open | rows in `<project>/docs/OPEN-QUESTIONS.md`; a row that could change a decided rule is asked in step 3 |
| "Parked for later" | the agenda for settling the stack in step 3: each parked question is put to the user there |
| The verdict | its riskiest assumption and smallest version are proposed as M0's goal and exit at the roadmap gate; a verdict of "rework the hook" is put to the user before C0's second question |
