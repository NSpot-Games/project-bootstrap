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
6. Growing from `prototype` also extends the roadmap: the first planning milestone, `planned`, under
   the next free ID, and the later milestones as sketches (§5). M0 has its verdict and is not
   repeated. `P1` is `active` and takes the exit §7 gives it, and the later scope tiers become
   sketched phases.

## 2. The budgets are an input

During the brainstorm ask for four budgets, in one message: the time available, the owner's hours a
week, the monthly spend, and the credits for generated assets. Record them in the budgets of
`<project>/docs/design/<product>-design.md`; at `prototype` size, in its Decisions section.

From `small` up, `<project>/docs/design/production-plan.md` says which scope tier (§7) those budgets
reach. When the wish and the budgets disagree, the first line of the gate message says so, with the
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
   in full: the rules of the core loop pass the buildable check (§6) before this group's gate,
   except its line on manifests, which waits for pass two. The controls are written in full for the
   core loop. The example covers the core loop only: it names the other systems it meets and does
   not resolve them.
3. **Shape:** one page for every system in scope; `<project>/docs/design/look-and-sound.md`, as
   direction only; `<project>/docs/design/architecture.md`, in full except the performance budgets,
   with the comparison of technology made in the brainstorm
   (`references/profiles/game/technology.md §4`);
   `<project>/docs/design/production-plan.md`, with rough counts.

**A system is in scope** when the game is to have it in any scope tier, `later` included. The
systems are those of `references/profiles/game/documents.md §3` the game has, and the documents of
its §4 and §5 that the size calls for, except the system map, which the Frame group already holds. A
part the game will not have is a coverage row set to `out`, with the reason.

**The page for a system** holds:

- what the system owns: its state, and the decisions that are its alone;
- what it takes and gives, naming the other system each time;
- the decisions made elsewhere that it must keep;
- its rules in outline: one sentence for each question `references/profiles/game/documents.md` lists
  for it, or an open question;
- of its data record, only what is costly to change later: ids, saved fields, currencies, limits;
- its scope tier;
- its decisions. Each open question is a row in `<project>/docs/OPEN-QUESTIONS.md`, never on the
  page.

From `mid` up the page is a file made from `assets/templates/game/system.md`, status `draft`, with
all ten headings; a heading this list does not fill reads "Left to pass two." At `small` it is a
section of `<project>/docs/design/core-rules.md` with the same points in the same order, and one
agent writes all of these sections.

**Who writes.** Each document is written by one fresh agent, which runs the self-check of
`references/core/doc-quality.md §1`, and read by a different one, which reads it with the documents
it cites. The reader checks what this section asks of the document in pass one, using its entry in
`references/profiles/game/documents.md` for what each item means; what is left to pass two is not a
finding. The writer fixes what the reader finds. Agents write in parallel inside a group only after
the shared numbers and the glossary exist, and at `mmo` no system page is started before the system
map exists. Each document is its own commit.

**The gates.** The owner gets three gates, one per group and not one per document; the roadmap's
gate comes after them. Before each gate, set the group's rows in the coverage map and run the
contradiction pass (§4). Commit the rows after the pass, with a body that says it ran. The gate
message gives, in this order: any budget mismatch (§2); the group's documents by path; the
self-check counts; the contradiction list. It ends with the review line of `SKILL.md §3`(b), naming
all the paths. The next group starts when the owner replies. An owner who wants a gate for each
document says so and gets it.

A session that resumes first finishes a part-written group: the documents still missing, and the
reader for each one that has had none. Then it looks for that commit body for the last finished
group. Without it, run the pass and post the gate. With it, and nothing of the next group written,
post the gate again.

Without agents the three gates do not apply: a session that cannot start agents writes one document
a session, each behind its own gate. The contradiction pass is then a session of its own after the
last document of each group, and its result goes into the next gate message. A session that resumes
writes the next missing document of a part-written group; when the last group is finished and no
commit body says its pass ran, the pass is this session's work.

**One sitting.** From `small` up, an owner who asks to finish in one sitting keeps the groups, their
order, the readers, the contradiction passes and the three gates; the next group starts in the same
session, on the owner's reply. `SKILL.md §3a` applies only when the owner also waives the gates, or
when no agents can be started. Then the groups keep their order, and its row for the least-reviewed
documents is written. With agents, the readers and the contradiction pass after each group still run,
gates or none. Without agents, the passes are left to a later session, and that row says so. At
`prototype` size `SKILL.md §3a` applies, and M0 writes the example instance.

After the third gate the roadmap and generation follow, as `SKILL.md §3`(c) and `SKILL.md §4` have
them.

## 4. The contradiction pass

A fresh agent that wrote none of the documents reads the set and everything it cites. The set is one
group in pass one, and every document of the open tier (§6) at the end of pass two. The agent lists,
with the path and section of both sides:

- every word used with two meanings;
- every number with two values;
- every edit one document asks of another that nobody made.

Fix each item in the documents. One that only the owner can settle becomes a row in
`<project>/docs/OPEN-QUESTIONS.md`, and both documents state the same assumption until it is
answered. Then run the pass again. A group's gate waits until the list is empty or every item left
on it is an open question. For a scope tier, the pass is the last feature of the tier's last
planning milestone.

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
system in the `slice` tier; the controls and screens of the tier's systems; the first session; the
look and sound; the performance budgets, in the architecture document; from `online` up, the server
plan.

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
4. The contradiction pass (§4) over all of these documents returns nothing.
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
  the finding.

**The freeze.** When planning is complete the open tier is frozen. Changing a frozen rule takes an
ADR. While it is `proposed`, the frozen documents stay as they are and work goes on from the rule as
it stands. The commit that records the owner's acceptance in the ADR also edits every document the
change touches. Changing a value marked `tune in play` takes no ADR.

## 7. Scope tiers

There are three: `slice`, `release` and `later`. At `small`, `slice` and `release` are one tier. One
tier is open at a time.

- `slice` opens on the prototype's verdict *continue*.
- Opening the next tier is the owner's decision, taken at the close of the last milestone of the
  tier before it. The new tier gets its own planning milestones (§5) and meets the conditions of §6
  before anything in it is built.
- Work tagged for a closed tier is not built.

**Phases.** From `small` up, `P1` in the roadmap is the `slice` tier, with the prototype and the
planning milestones in it, and its exit is the slice's. Each later scope tier is a phase of its own,
a sketch until the tier opens. At `prototype` size `P1` holds M0 alone and shares its exit. The size
fixes the project's tier: a second phase that opens does not change it.

## 8. The milestone outline

`<project>/docs/design/production-plan.md` holds, in one section, an outline of every milestone to
the end of the horizon: a goal, a provisional exit, a feature outline and the owner's gate. It names
each milestone by its title; the roadmap gives the ids.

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
2. Run the contradiction pass (§4) over them, for its list only. Never edit a document classed as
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
