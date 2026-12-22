# Game planning

How a game is planned: its size, two passes of design with a playable build between them, the checks
that say planning is complete, and the freeze after it. Which documents exist and what each settles
is in `references/profiles/game/documents.md`.

## 1. Sizes

The size is the owner's answer at setup. It fixes the tier, the documents, the first milestone and
how deep the plan goes. Write it on the `**Profile:**` line of `<project>/AGENTS.md` as
`game (<size>)`.

| Size | What it is | Tier | Reached in half a year (guess) |
|---|---|---|---|
| `prototype` | One question about one loop | Standard | Done in 2 to 5 days |
| `small` | Mobile, browser or puzzle game; one main loop; no shared servers | Standard | A release, and updates after it |
| `mid` | Single-player or local co-op with several systems and areas | Full | A release if content is modest; otherwise a complete first area |
| `online` | Sessions or matches on servers, accounts, live updates | Full | A public test |
| `mmo` | A persistent shared world | Full | A polished vertical slice: for example one region, one or two classes, one group dungeon, a real server |

The number of documents at each size is in `references/profiles/game/documents.md §1`.

Choose the size being built now, not the one hoped for. A game can grow later: changing size is the
owner's decision, recorded as an ADR. It keeps every document and never changes the profile. When
the size changes:

1. Correct the `**Profile:**` line, and the tier in `<project>/docs/.check_docs.toml`.
2. Growing from `prototype` first adds what that size left out: `assets/templates/game/coverage.md`,
   the other subsections of `assets/templates/game/workflow-planning.md`,
   `assets/templates/game/system.md` and `assets/templates/game/content-manifest.csv`.
3. Move each section that `references/profiles/game/documents.md §1` or its §3 now makes a file into
   that file. Leave its heading where it was, with one line that points to the new place, so that
   citations still hold.
4. Write the documents the new size adds, and extend the ones it asks more of, in the groups of §3.
   A group with nothing to write is skipped.
5. Go through the coverage map: add the sections the new size needs and set every row's state.
   Section 3 comes without its `privacy` row when section 1 already holds one.
6. Growing from `prototype` also extends the roadmap: the first planning milestone, `planned`, under
   the next free ID, and the later milestones as sketches (§5). M0 has its verdict and is not
   repeated. `P1` is `active` and takes the exit §7 gives it, and the later scope tiers become
   sketched phases.

## 2. The budgets are an input

During the brainstorm ask for four budgets, in one message: the time available, the owner's hours a
week, the monthly spend, and the credits for generated assets. Record them in the budgets of
`<project>/docs/design/<product>-design.md`; at `prototype` size, in its Decisions section.

From `small` up, `<project>/docs/design/production-plan.md` says which scope tier (§7) those budgets
reach. When the wish and the budgets disagree, the gate message says so first (§3), with the
numbers, and offers a smaller scope. Never shrink the scope without asking, and never plan past a
budget without saying so.

## 3. Pass one

Pass one is the bootstrap's design step. A studio's own playbook, when the owner names one, is read
before anything is written, and wins over this profile's general advice.

At `prototype` size the groups below do not apply: its two one-page documents follow
`SKILL.md §3`(b), each behind its own gate, and M0 follows
`references/profiles/game/prototype.md`.

From `small` up the documents are written in three groups, in this order:

1. **Frame:** `<project>/docs/design/<product>-design.md`; `<project>/docs/design/shared-numbers.md`
   (at `small`, only the opening section of `<project>/docs/design/core-rules.md`);
   `<project>/docs/GLOSSARY.md`; `<project>/docs/design/coverage.md`; at `mmo`, also
   `<project>/docs/design/system-map.md`.
2. **Core:** `<project>/docs/design/core-rules.md`,
   `<project>/docs/design/controls-and-interface.md`, and
   `<project>/docs/design/example-<instance>.md` with its example folder. The core rules are written
   in full. The controls are written in full for the core loop and for the screens a player passes
   from starting the game to playing again, with the accessibility options; the settings and the
   other known screens are named and read "Left to pass two." The example covers the core loop only:
   it names the other systems it meets and does not resolve them. A gap it holds for M0 that the
   owner must decide is also a row in `<project>/docs/OPEN-QUESTIONS.md`.
3. **Shape:** one page for every system in scope; `<project>/docs/design/look-and-sound.md`, as
   direction only: the art direction with proposed references, the audio direction with its event
   list, animation and effects, and the asset classes with a first budget each, while approved
   samples, final budgets and acceptance tests wait for pass two;
   `<project>/docs/design/architecture.md`, in full except the performance budgets, with the
   comparison of technology made in the brainstorm (`references/profiles/game/technology.md §4`);
   `<project>/docs/design/production-plan.md`, with rough counts.

**The order inside a group.** Documents named side by side may be written at the same time by
different agents.

- *Frame:* one after another, as listed.
- *Core:* the core rules first and alone, read and fixed, then the controls and the example side by
  side. The gaps the example exposes are folded into the core rules before the readers of those two
  start; the buildable check below covers what was folded in. This replaces the order `SKILL.md §3`(b)
  gives an instance that has a document of its own.
- *Shape:* a system's page after the pages it takes from; pages that take nothing from each other, or
  that each take from the other, side by side. Then the look and sound and the architecture side by
  side, and the production plan last.

**A system is in scope** when the game is to have it in any scope tier, `later` included. The
systems are those of `references/profiles/game/documents.md §3` the game has, and the documents of
its §4 and §5 that the size calls for, except the system map, which the Frame group already holds. A
part the game will not have is a coverage row set to `out`, with the reason.

**The page for a system** holds:

- what the system owns (heading 1): its state, and the decisions that are its alone;
- what it takes and gives (heading 2), naming the other system each time;
- the decisions made elsewhere that it must keep (heading 3);
- its rules in outline (heading 4): one sentence for each thing that a question of
  `references/profiles/game/documents.md` asks about it, or an open question; and any rule another
  document relies on, asked about or not;
- of its data record (heading 5), only the ids, saved fields and currencies that are costly to change
  later, with no example yet; and the limits that are costly to change (heading 6);
- its scope tier (heading 9);
- its decisions (heading 10). Each open question is a row in `<project>/docs/OPEN-QUESTIONS.md`, never
  on the page.

The headings are those of `assets/templates/game/system.md`. "Page" says how deep the document goes,
not how long it is. Wrong input and a step that fails halfway wait for pass two, unless a question
asks about them.

From `mid` up the page is a file made from that template, status `draft`, with all ten headings; a
heading, or a part of one, that this list does not fill reads "Left to pass two." At `small` it is a
subsection of the *Systems* section of `<project>/docs/design/core-rules.md`
(`references/profiles/game/documents.md §2.2`) with the same points in the same order, and one agent
writes all of these subsections; the decisions go into that document's own Decisions section, under
the system's name.

**Who writes.** The session that runs a group is its lead: it starts the agents and posts the gate.
Each document is written by one fresh agent, which runs the self-check of
`references/core/doc-quality.md §1`, and read by a different one, which reads it with the documents
it cites. The reader checks what this section asks of the document in pass one, using its entry in
`references/profiles/game/documents.md` for what each item means; what is left to pass two is not a
finding. The writer fixes what the reader finds, or a fresh agent when the writer has ended. Each
document is its own commit, whose body gives the self-check counts; the commit of the reader's fixes
gives them again with each of the reader's findings counted once, as fixed, recommended or an open
question, wherever it was fixed, and says "Reader, <group>, <document>: <n> found, fixed."

A reader, a check or a pass that changes no file still leaves its record, in an empty commit
(`git commit --allow-empty`) whose body is its line: "Reader, <group>, <document>: nothing found.",
or the line the check or the pass has below. The lead adds a missing record in an empty commit
before the gate.

**Several writers at once.** Until all of them are done, each agent edits and commits only its own
document. What it needs changed elsewhere it reports to the lead and lists in its commit body under
"Needed elsewhere:": a glossary entry, an open-question row, a shared number, a gap in the core
rules, the other side of an exchange. The lead has one agent make these edits in one commit, with a
changelog line in each design document it touches: once when the writers are done, before the
readers start, and once when the readers' findings are fixed. What is for a document not written
yet, or for the gate, stays in that body, and the lead passes it on; with nothing to edit there is
no commit. Before the writers start, the lead tells each what the others write, and which page
settles a subject two of them touch. A rule nobody foresaw belongs to the page that owns the state
the rule changes; the other page cites it. Where the order makes several waves, each wave is
written, edited by the lead, read and fixed before the next one starts. An agent that writes alone
edits an earlier document itself, as `SKILL.md §3`(b) says, and lists a need for a later one the
same way.

**The check of the core rules.** The core rules get one check more. When the documents of Core are
written, read and fixed, and before the group's contradiction passes, the lead has a fresh agent run
the buildable check (§6) on them, except its line on manifests, which waits for pass two. An agent
fixes what it finds, and another fresh agent checks again. After a third check that fails, the
finding is fixed and goes to the owner like an item of the fourth pass (§4). The body of the commit
that ends the check, an empty one when nothing had to be fixed, says "Buildable check, core rules:
passed at check <n>." or "Buildable check, core rules: left to the owner: <the findings>."

**The gates.** The owner gets three gates, one per group and not one per document; the roadmap's
gate comes after them. Before each gate, set the group's rows in the coverage map and commit them,
then run the contradiction passes to their end (§4). The gate message has these parts, in this
order; a part with nothing in it is left out:

1. any budget mismatch (§2);
2. what the passes or the check of the core rules left to the owner (§4);
3. the group's documents by path;
4. each open question the group raised that the owner must answer, and each choice that would be
   expensive to change, with the recommendation and what is assumed until then; at the third gate
   also the proposed references of the look and sound, for approval;
5. the documents already past their gate in which a decision changed, and the change;
6. the self-check counts, from the last commit body of each document that gives them;
7. the counts of the contradiction passes, and in Core the result of the buildable check;
8. the review line of `SKILL.md §3`(b), naming all the paths.

Before the review line the message says what "next" alone means: no further pass, each stated
assumption stands, and the references stay `proposed`.

The next group starts when the owner replies. An owner who wants a gate for each document says so and
gets it.

**A session that resumes** first finishes a part-written group: the documents still missing, the
edits listed as needed elsewhere that no document holds, the reader for each document that no commit
body names a reader for in this group, and in Core the buildable check when no commit body gives its
result. Then it looks for the commit body with which the passes of the last finished group ended
(§4). Without it, commit any coverage row of that group still to be set, go on with the passes and
post the gate. With it, and nothing of the next group written, post the gate again.

**Without agents** the three gates do not apply: a session that cannot start agents writes one document
a session, each behind its own gate. The buildable check of the core rules, and each contradiction
pass, is then a session of its own after the last document of the group, and the result goes into the
next gate message. A session that resumes writes the next missing document of a part-written group;
when the last group is finished and no commit body says its passes ended, the next check or pass is
this session's work.

**One sitting.** From `small` up, an owner who asks to finish in one sitting keeps the groups, their
order, the readers, the contradiction passes and the three gates; the next group starts in the same
session, on the owner's reply. `SKILL.md §3a` applies only when the owner also waives the gates, or
when no agents can be started. Then the groups keep their order, and its row for the least-reviewed
documents is written. With agents, the readers, the buildable check and the contradiction passes
still run, gates or none, and what they leave to the owner goes into the message that ends the run,
straight after any budget mismatch. Without agents, the check and the passes are left to a later
session, and that row says so. At `prototype` size `SKILL.md §3a` applies, and M0 writes the example
instance.

After the third gate the roadmap and generation follow, as `SKILL.md §3`(c) and `SKILL.md §4` have
them.

## 4. The contradiction pass

The agents of a pass wrote none of the documents, and read the set and everything it cites. After
the Frame and the Core group the set is the group; after the last group, Shape, it is every design
document the project has by then, with the glossary, the open questions and the example folder; at
the end of pass two it is every document of the open tier (§6). The pass lists, with the path and
section of both sides:

- every case for which two rules give different behaviour: who acts, what happens, when, or in which
  milestone;
- every number with two values;
- every word used with two meanings, and every thing with two names;
- every edit one document asks of another that nobody made, and every question a document leaves open
  that has no row in `<project>/docs/OPEN-QUESTIONS.md`.

It marks each item that **changes the build**: two builders who each followed one side would build
different things. A number with two values always does. Every other item is wording. What an
open-question row already holds is not listed again.

**Sharing it out.** From `mid` up every pass is made by four fresh agents, one for each line of the
list above: the first, the later ones, one more that the owner asks for, and those of a scope tier.
Each reads the whole set and lists only its own kind. A fifth merges the four lists into one without
repeats, opens both places of every item, drops an item where both sides can hold as written or where
another passage settles it, and marks what changes the build. No agent of a pass has made an earlier
pass or a fix. At `small` every pass is one agent's: the first pass reads the set once for each of the
four kinds, a later one reads it once for all four. Without agents, each pass is one session's, which
reads the set once for each kind: at `small` in the first pass only, from `mid` up in every pass.

**How the passes end.** After each pass one agent fixes every item in the documents, whoever wrote
them. An item that only the owner can settle becomes a row in `<project>/docs/OPEN-QUESTIONS.md`,
and both documents state the same assumption until it is answered. After a pass that found an item
that changes the build, fresh agents make the next pass over the same set. After a pass that found
only wording, or nothing, its items are fixed and the passes are done. After the fourth pass they
stop whatever it found. An item of the fourth pass that changes the build is fixed too and goes to
the owner: the gate message names it, says how it was fixed and that no pass has read the fix, and
asks whether to run one more pass or go on. One more pass ends by the same rule: with only wording,
or nothing, the passes are done; with an item that changes the build, it is fixed and the owner is
asked again.

**The record.** The commit that fixes a pass's items, coverage rows included, gives the counts of
every pass so far in its body:

> Contradiction passes, Core: 9 items, 3 change the build; 2 items, 0 change the build. Nothing left.

"Nothing left." is written only when the passes are done and every item is fixed or has its row.
When the fourth pass, or one after it, found an item that changes the build, the commit that fixes
them says "Left to the owner: <the items>" in its place. A session that resumes and finds neither
goes on with the next pass.

For a scope tier, the passes are the last feature of the tier's last planning milestone, shared out
and ended in the same way. The record goes into the Verification log of that feature's plan after
every pass, and the close copies it into the milestone's evidence file.

## 5. Pass two

M0 is built between the passes. It is a prototype: a playable build that answers one question, under
the rules of `references/profiles/game/prototype.md`. The owner's verdict follows its close. Pass two
starts on the verdict *continue*, and no planning milestone is grounded before it. Pass two runs
again each time a scope tier opens (§7), for that tier only.

From `small` up the wait for the verdict is also a row in `<project>/docs/OPEN-QUESTIONS.md`,
written at bootstrap, so that `<project>/docs/CURRENT.md` shows it beside the milestone it blocks:

| Question | Raised in | Blocks | Owner | Needed by |
|---|---|---|---|---|
| What is the prototype's verdict? | `<project>/docs/milestones/M0.md` | M1 | the owner | before M1 starts |

*Blocks* is the first planning milestone. Delete the row when the verdict is recorded: the evidence
file holds the answer, and *continue* needs no ADR. On *change*, a new row names the new prototype
milestone and blocks the same planning milestone. Where the verdict *continue* already exists
(§9), no row is written.

Pass two is one or more **planning milestones**: milestones whose features are documents.

| Size | Planning milestones after M0 (guess) |
|---|---|
| `small` | 1 |
| `mid`, `online` | 2 |
| `mmo`, for each scope tier | 3 to 4 |

At `mmo` they come in this order: systems; content and world; look, sound and assets; servers and
operations. A size with fewer milestones keeps the order and joins neighbours.

- **The first one is written `planned` at bootstrap.** Its Notes carry the line
  `- **Planning milestone:** yes`, as every planning milestone's do. It has three to ten features,
  each one document or one group of documents. Later ones are sketches until the roadmap review
  promotes them.
- **Its exit** is taken from the conditions of §6, for the documents it writes. The exit of a tier's
  last planning milestone is all five conditions, for the whole tier.
- **It is built like any milestone:** a plan for each feature, a claim, evidence, a close. Each
  document has a writer and a different agent that runs the buildable check (§6) on it.
- **The task is to decide.** An agent chooses, and marks the choice *recommended, not confirmed* or
  `tune in play`. It stops only for scope, money, a licence or a pillar.

Together the planning milestones of a tier cover, for that tier: every system document in full; the
content manifest; the asset register; area or level plans, as sections of the levels or zones
document; the economy tables, as sections of the economy document; the example, extended to every
system in the `slice` tier and rewritten on the instance the prototype saved; the controls and
screens of the tier's systems, and the settings; for the `slice` tier, the second technology check,
before the documents that rest on its result; the first session; the look and sound; the performance
budgets, in the architecture document; from `online` up, the server plan.

**From page to document.** Pass two completes the page of §3 in place: every heading that reads
"Left to pass two." is filled, the outline of the rules becomes numbered rules, and the data record
gets every field and one real example, as `references/profiles/game/documents.md §6` asks. Headings
keep their numbers. At `small` the section is completed where it stands, and moves to a file of its
own when it outgrows a page. The coverage row then goes from `partial` to `designed`.

A system of a tier that is not open keeps its page. There a document fixes only what would be costly
to change later: data formats and ids, save and account data, server limits, the shape of the
economy, licence rules.

## 6. When planning is complete

Planning of the open tier is complete when all five hold. It is never judged by the number of
documents.

1. No coverage row needed by the open tier is `missing` or `partial`.
2. Every document of the open tier passes the buildable check.
3. The content manifest gives each item of the open tier its id, type, area, dependencies and state,
   and the counts times the cost per unit fit the budgets of §2.
4. The contradiction passes (§4) over all of these documents have ended: the last pass found nothing
   that changes the build and its wording items are fixed, or every item is fixed and the owner has
   said to go on.
5. No open question blocks the next two milestones.

The documents of the open tier are those named in its coverage rows, and the design documents those
cite. A cited page of a system whose scope tier is not open is not one of them: the contradiction
pass reads it, and it does not take the buildable check.

**The buildable check** is done by an agent that wrote none of the document. Without a second agent,
a new session that did not write it does the check, and the same holds for the contradiction pass.

The checker confirms that:

- every actor has decision rules;
- every number has a value, a formula or the mark `tune in play`;
- every quantity taken from another document is defined there;
- every count has a manifest;
- one example can be worked through by hand without inventing a rule. Whatever had to be invented is
  a finding, and so is any rule the checker sees to be undecided, even if the example does not reach
  it.

Not findings: in pass one, a heading that says it waits for a later group or for pass two; at any
time, a system whose scope tier is not open, and a point that an open-question row holds with its
assumption stated.

A finding is fixed and another agent checks again; after a third check that fails, stop and put the
finding to the owner. In pass one the check of the core rules ends as §3 says.

**The freeze.** When planning is complete the open tier is frozen. Changing a frozen rule takes an
ADR. While it is `proposed`, the frozen documents stay as they are and work goes on from the rule as
it stands. The commit that records the owner's acceptance in the ADR also edits every document the
change touches. Changing a value marked `tune in play` takes no ADR.

## 7. Scope tiers

There are three: `slice`, `release` and `later`. At `small`, `slice` and `release` are one tier. One
tier is open at a time.

- `slice` opens on the prototype's verdict *continue*. At `online` the public test closes the `slice`
  tier, unless the owner places it elsewhere.
- Opening the next tier is the owner's decision: the close of a tier's last milestone asks the owner
  whether to open the next. Until the yes, no milestone of that tier is grounded, even one already
  `planned`. The new tier gets its own planning milestones (§5) and meets the conditions of §6
  before anything in it is built.
- Work tagged for a closed tier is not built.

**Phases.** From `small` up, `P1` in the roadmap is the `slice` tier, with the prototype and the
planning milestones in it, and its exit is the slice's. Each later scope tier is a phase of its own,
a sketch until the tier opens. At `prototype` size `P1` holds M0 alone and shares its exit. The size
fixes the project's tier: a second phase that opens does not change it.

## 8. The milestone outline

`<project>/docs/design/production-plan.md` holds, in one section, an outline of every milestone to
the end of the horizon: a goal, a provisional exit, a feature outline and the owner's gate. It names
each milestone by its title; the roadmap gives the ids. The horizon ends with the last milestone the
time budget reaches; a milestone beyond it gets one goal sentence.

The roadmap owns the order and the goals. Milestones beyond the next one stay `sketch` there, with a
goal sentence each and no milestone file. The outline is what the roadmap review reads when it
promotes a sketch. Where the two disagree the roadmap is right, and the outline is corrected in the
same commit.

Task plans are not written in advance: they cite code that does not exist yet. The Ground step
writes them for each milestone.

## 9. Starting from an existing design

A repository that already holds vision notes or design documents takes the docs-first path
(`references/core/adoption.md §4`). After the classification, and before anything new is written:

1. Read the existing documents against `assets/templates/game/coverage.md`. The result is
   `<project>/docs/design/coverage.md`.
2. Run one contradiction pass (§4) over them, for its list only. Never edit a document classed as
   *history*. Put each contradiction to the owner as step 3 of `references/core/adoption.md §4`
   says, and write the answer into the design documents, a *contract* document that becomes one
   included.
3. Write only what the map shows as `missing` or `partial`, in the groups of §3 and behind their
   gates.

A document classed as *contract* that settles its part becomes the design document for it as it is;
add only the header, the Decisions section and the changelog it lacks, and the owner's answers from
step 2.

When no playable build exists, M0 is still the prototype. When a playable prototype already
has the verdict *continue*, M0 is the test harness instead (`references/profiles/game.md §5`); when
its verdict is *change*, M0 is a new prototype. At `prototype` size a verdict *continue* leaves
nothing to build: first ask the owner for a larger size (§1), and go on at that size.

**A repository with code** takes one of two paths. Ask the owner for a prototype's verdict when no
file records it.

- **Its only code is a prototype.** It is not brownfield: it takes the greenfield path, or docs-first
  when it also holds documents. Move the prototype to `<project>/prototypes/<question>/` in the first
  commit on the bootstrap branch. If `<project>/docs/.check_docs.toml` exists by then, add
  `prototypes` to its `exclude` in the same commit; if not, lint reports from inside the folder are
  expected until generation writes that file. Its verdict picks M0, as above; with no verdict yet,
  M0 is still the prototype.
- **It holds product code.** At `prototype` size, leave that code alone and write the two documents.
  From `small` size up:
  1. Do steps 1 to 4 of `references/core/adoption.md §2`: the inventory and the recovery.
  2. Ask for the budgets (§2) and run the technology check
     (`references/profiles/game/technology.md §4`).
  3. Read the existing and the recovered documents against the coverage map, and write what is
     missing or partial, as steps 1 to 3 above say. A recovered document passes the gate of its
     group. The gaps the inventory found become coverage rows or open questions.
  4. Write the roadmap: M0 as `references/profiles/game.md §5` says, then the first planning
     milestone, with the tracker's work as later sketches. No milestone is `in progress`.
  5. Generate as `SKILL.md §4` has it. The first session claims M0's first feature.
