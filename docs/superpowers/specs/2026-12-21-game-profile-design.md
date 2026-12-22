# The game profile: design

**Status:** approved by the owner, 2026-12-21. Written 2026-12-21. Ships first, as 2.22.0. The second
half of the request, a build mode that runs many agents at once, is
`docs/superpowers/specs/2026-12-21-wide-build-design.md` and ships after it.
Amended 2026-12-22 on the owner's decision: from `mid` up four agents share every contradiction pass,
the passes end when nothing found changes the build, and they have a script of their own (§7, §13).
Amended a second time on 2026-12-22, on the owner's decision. The passes, run again with four readers
each on a copy of the finished `online` set, still found one item that changes the build in the fourth
pass, and four fresh readers then found two more. 2.22.0 ships with that limit stated, and §13 item 3
asks that the rule for ending the passes was followed, not that the last pass finds nothing.

Marks used below: **(owner)** is something the owner said or chose; **(call)** is a choice made
while writing this, open to correction; **(guess)** is a number nothing has measured.

## 1. What the owner asked for, and why

A profile for project-bootstrap for building games, with great attention to detail, whose
planning phase is fully worked out. It must:

- handle every kind of game, from a small mobile game to an MMO **(owner)**;
- at its largest, plan work that keeps a team of AI agents busy for about half a year **(owner)**;
- look for the best current technology and tools that speed the build up **(owner)**;
- also give a route to a quick prototype in a few days **(owner)**.

For an MMO-sized game, half a year ends in a **polished vertical slice**, not a launch
**(owner, 2026-12-21)**. For smaller games it can be a release.

The owner directs, plays and decides, and does not code. Games in the kit today go to
`data-driven-product`, which has no plan for controls, art, audio, balance, content volume,
performance budgets or servers, and whose default non-goals postpone multiplayer.

## 2. Goals, non-goals, and what would make it a failure

**Goals**

1. One profile, sized: the size decides the documents, the tier, the first milestone and how deep
   the plan goes.
2. A plan an agent can build from without inventing rules, for everything in the scope being built.
3. A playable answer to "is the core fun?" before months of detail rest on it.
4. Omissions are visible: every part a shipped game of that size needs is designed, partial,
   missing, or left out with a reason.
5. Technology chosen from evidence dated within the last 60 days, never from a list frozen in the kit.

**Non-goals**

- Designing any particular game, or teaching game design. A studio's own playbook, when the owner
  names one, is read first and wins over the profile's general advice.
- Changing how projects on other profiles are planned.
- Judging fun, feel or art by machine.
- Promising that a public MMO can be built in half a year. No evidence found supports it.

**A failure even if built as written:** planning that never ends; a small game buried under an
MMO's paperwork; product names in the kit that mislead within months; an owner who must approve
thirty documents one by one.

## 3. Approaches considered

| | Approach | Trade-off | Outcome |
|---|---|---|---|
| A | One `game` profile with a size setting; detail in reference files loaded only when needed | More to write and test | **Chosen (owner)** |
| B | Add game sections to `data-driven-product` | Cheapest, but that profile defers shared state, lacks most of the documents, and projects already use it | Not taken |
| C | Separate mobile, online and MMO profiles | Each reads cleanly, but most content is duplicated and a game that grows must change profile, which `references/profiles/README.md §1` says means redoing design docs | Not taken |

Also rejected: writing every detail before anything is playable. One studio credits a design
document of over 200 pages for a famous shooter's success, but wrote it only after a month on one
prototype level had shown what was fun
([Birdwell, "The Cabal"](https://www.jmeiners.com/shamans/papers/art/half_life_design.pdf)). The
kit's own second lesson says distant exits written in detail were fiction the moment anything
upstream changed.

## 4. Sizes

C0 stays five questions in the same order. When the project is plainly a game, question 4 is asked
as the size, which fixes the tier (never lite), and question 5 confirms the profile. The size is
written on the `**Profile:**` line of `<project>/AGENTS.md` as `game (<size>)`.

| Size | What it is | Tier | Reached in half a year **(guess)** | Design docs **(guess)** |
|---|---|---|---|---|
| `prototype` | One question about one loop | Standard | Done in 2 to 5 days | 2 |
| `small` | Mobile, browser or puzzle game; one main loop; no shared servers | Standard | A release, and updates after it | 8 to 10 |
| `mid` | Single-player or local co-op with several systems and areas | Full | A release if content is modest; otherwise a complete first area | 12 to 18 |
| `online` | Sessions or matches on servers, accounts, live updates | Full | A public test | 16 to 24 |
| `mmo` | A persistent shared world | Full | A polished vertical slice: **for example** one region, one or two classes, one group dungeon, a real server | 25 to 35 |

The prototype uses the standard tier because project-build refuses lite projects, and because it can
then grow to `small` as it is, and to the larger sizes by re-pinning the tier.

**Changing size** is an owner's decision recorded as an ADR. It keeps every document, adds the ones
the new size calls for, re-runs the coverage map (§6) and re-pins the tier. It never changes the
profile.

**The horizon is an input.** During the brainstorm the skill asks for four budgets, as one
question message: the time available, the owner's hours a week, the monthly spend, and the
credits for generated assets. The production plan (§5) says which scope tier those budgets reach.
When the wish and the budgets disagree, the gate message says so in its first line and offers a
smaller scope.

## 5. The documents

Section 2 of the profile lists these with a size column. Full outlines are in a reference file.

**Always.** At `prototype`, only the first two, one page each, with the technology choice as three
lines of the first. At `small`, each is short, and `shared-numbers.md` and the pages for the game's
systems are sections of `core-rules.md`; a system gets its own file only when it outgrows a page.
The counts in §4 are files under `<project>/docs/design/`, without `coverage.md`.

| Document under `<project>/docs/design/` | Settles |
|---|---|
| `<product>-design.md` | Pitch, player, pillars, core loop by timescale, session length, business model, budgets, non-goals, cap on concepts and currencies, success criteria by phase |
| `core-rules.md` | Exact rules, numbered; the data records with ids; at least three worked examples with numbers; what the rules engine may and may not depend on |
| `controls-and-interface.md` | Input per platform, camera, HUD, every screen and how they connect, accessibility |
| `example-<instance>.md` | One complete playable instance (a level, a fight, a run), walked through against the rules |
| `first-session.md` | Minute by minute, the order things unlock, progression, difficulty, failure and retry |
| `look-and-sound.md` | Art direction with approved references, audio direction with an event list, asset classes with budgets and an acceptance test each |
| `architecture.md` | Engine and stack, the rules core apart from the picture, saves, performance budgets per device class, the test harness, the CI budget |
| `production-plan.md` | Scope tiers and the cut line, content counts with cost per unit, the milestone outline (§7), the owner's gates, release, legal and licence rules |
| `shared-numbers.md` | One home for every number that two documents use; others link to it |
| `coverage.md` | The coverage map (§6) |

**Only when the game has the system**, from `mid` up each at
`<project>/docs/design/systems/<system>.md` with one common outline: enemies and AI, characters and
builds, items, crafting, economy, shop and monetisation, levels or zones, traversal, quests and
events, story and cast, procedural generation, player creation, versus play, side modes,
localisation, live generative AI.

**From `online` up:** network rules and servers; accounts, privacy and moderation; cheating and
abuse; telemetry; live operations and running cost.

**At `mmo`:** a system map (what each system owns, takes and gives), written before any system
doc; world capacity and zones; persistence, migration and restore; social structure; economy
sources, drains and simulation; the content pipeline; the weekly and returning-player loop; end
of service. Zones or shards are the default, not one seamless world **(call)**.

**The common outline of a system doc:** what it owns; what it takes and gives; decided points it
must keep; numbered rules; the data record with one real example; limits and edge cases; the
automatic checks it needs; what waits for a playtest; its scope tier; then the kit's Decisions
section and open-questions pointer.

Every statement in a rules section is a constraint. A suggestion an agent may change is written
under a "Suggestions" heading, so parallel agents know the difference.

## 6. Scope tiers and the coverage map

**Scope tiers** are three: `slice`, `release`, `later`. One is **open** at a time. `slice` opens on
the prototype's `continue` verdict; at `small`, `slice` and `release` are one tier. Opening the
next tier is the owner's decision at the close of the last milestone of the one before, and it
brings its own planning milestones and checks (§7) before anything in it is built. Work tagged for
a closed tier is not built.

`<project>/docs/design/coverage.md` is a table: part, scope tier, state, document and section,
reason. The state is one of `designed`, `partial`, `missing`, `out`. `out` needs a reason. A
document not written yet is named in words, never as a path, and the file carries the header,
Decisions section and changelog of any design doc, because the linter requires them. The kit
supplies the rows for each size as a template:

- **every size from `small`:** core loop, controls and camera, HUD and menus, first session,
  progression, content, difficulty and failure, balance, art, animation, effects, audio, story and
  text, accessibility, saves, settings, performance, telemetry, localisation, testing, store and
  launch;
- **with money or trading:** economy, shop, advertising, abuse;
- **`online` adds:** network model, matchmaking, disconnects, accounts, cheating, moderation,
  privacy, server cost;
- **`mmo` adds:** social structure, trade, world capacity, weekly loop, returning players, support
  tools, live configuration, outage plan, live calendar with staffing.

This exists because of one specimen: a set of about thirty design documents for a large online
game, deep on features, in which a count of forty standard parts found twelve missing, and
controls, HUD, death and audio undesigned.

## 7. How the planning runs

Two passes with a playable build between them. This is an opt-in called **full planning**, and
the `game` profile is what turns it on. The kit's rolling wave, sketch rule and three-to-ten
features a milestone stay as they are for every project, this one included. Pass two repeats each
time a scope tier opens (§6).

```
bootstrap: pass one ──► M0 prototype ──► verdict ──► planning milestones: pass two ──► slice ──► …
 every system: a page    2 to 5 days      owner       everything in the open tier: full detail
 the core: full rules    throwaway        decides     the rest of the game: a map
```

**Pass one (the bootstrap).**

1. *Frame:* `<product>-design.md`, `shared-numbers.md` (at `small`, the opening section of
   `core-rules.md`), the glossary, `coverage.md`; at `mmo`, the system map.
2. *Core:* `core-rules.md`, `controls-and-interface.md`, `example-<instance>.md`.
3. *Shape:* one page for every system in scope, `look-and-sound.md` as direction only,
   `architecture.md`, `production-plan.md` with rough counts.

Then the roadmap and generation, as `SKILL.md §3(c)` and `§4` have them.

At `small` and above each document is written by one fresh agent and read by a different one, and
the owner gets **one gate per group**: three gates, not one per document. Choosing the profile at
C0 with this explained is the owner's explicit say. `SKILL.md §7` names it as a second exception
beside the compressed bootstrap; since every document has an independent reader, no least-reviewed
row is written. An owner who wants a gate per document says so and gets it. The brainstorm and its
one budgets message come before the gates and stay a conversation. Agents may write in parallel
inside a group only after the shared numbers and the glossary exist. Where the session cannot start
agents, it writes the documents itself, one per session, as today.

**After each group, contradiction passes:** fresh agents read the group and what it cites, and list
four kinds of item: rules that give different behaviour; a number with two values; a word with two
meanings or a thing with two names; an edit one document asks of another that nobody made, or a
question with no row. From `mid` up four agents share every pass, one for each kind, and a fifth
merges their lists; at `small` one agent makes it. Every item is fixed after each pass. There are at
most four passes, and they end when nothing found changes the build; what the fourth still finds
that changes the build is fixed too and named to the owner at the gate, who says whether to run one
more pass or go on. The passes make contradictions fewer; they do not promise that a large set has none.

**M0, the prototype.** See §8.

**Pass two (planning milestones).** After a `continue` verdict, the next one to four milestones are
planning milestones. Their features are documents, so the kit's existing machinery carries them: a
plan per feature, a claim, evidence, a close. project-build runs them with `feature.js` unchanged:
a `write` stage with `check: true` is a writer, an independent checker and up to two send-backs.
The contradiction passes have a script of their own, `passes.js`.
Ground today never marks a task that only writes documents, so `ground.js` gains a `planning`
argument: in a planning milestone every document task is marked **Checked:** yes, as the contract
for all later work, and the plan reviewers accept it. The milestone's Notes say it is one. The lead
also passes a fixed paragraph in the run's rules: here the task is to decide, so an agent chooses,
marks the choice *recommended, not confirmed* or `tune in play`, and stops only for scope, money, a
licence or a pillar. The milestones cover, for the open scope tier only: full system docs, the
content manifest, the asset register, area or level plans, economy tables, the first session,
performance budgets, server plan.

| Size | Planning milestones after M0 **(guess)** |
|---|---|
| `small` | 1 |
| `mid`, `online` | 2 |
| `mmo` (each tier) | 3 to 4, in this order: systems; content and world; look, sound and assets; servers and operations |

**Planning is complete** when all of these hold; it is never judged by the number of documents:

1. No coverage row needed by the open tier is `missing` or `partial`.
2. Every document the open tier cites passes the **buildable check** (below).
3. The content manifest gives, for the open tier, each item's id, type, area, dependencies and
   state, and its counts times the cost per unit fit the budgets of §4.
4. The contradiction passes over all of them have ended: the last found nothing that changes the
   build and its wording items are fixed, or every item is fixed and the owner has said to go on.
5. No open question blocks the next two milestones.

Then the open tier is frozen: changing a frozen rule is an ADR, and the change edits every
document it touches in the same commit.

**The buildable check**, done by an agent that wrote none of it: every actor has decision rules;
every number has a value, a formula or the mark `tune in play`; every quantity taken from another
document is defined there; every count has a manifest; and the checker works one example through by
hand without inventing a rule. Whatever it had to invent is the finding.

**What is not written in advance:** task plans, which cite code that does not exist yet. Ground
writes them per milestone, as now. The production plan's milestone outline gives every milestone
to the end of the horizon a goal, a provisional exit, a feature outline and the owner's gate. It
is a section of one document, not milestone files, so the linter and the tracker script see only
the current and next milestone and need no change. The roadmap still owns the order and each
sketch's goal sentence; the outline is provisional detail that the roadmap review reads when it
promotes a sketch, and that is passed to the close. `doc-kinds.md §4` and the docs-map template,
which say work never goes in a design doc, name this one exception.

**Where the project keeps these rules.** Pass two runs long after the bootstrap, by agents that read
only the project's own files, and a project never cites the kit. So generation writes a planning
section into `<project>/docs/WORKFLOW.md` (the passes, scope tiers, the verdict, the two checks, when
planning is complete, the freeze, the technology re-check, the release rule on assets) and copies
the system-doc outline to `<project>/tools/templates/`. The roadmap step writes the planning
milestones' exits from the completeness list.

**Beyond the open tier** a document fixes only what would be costly to change later: data formats
and ids, save and account data, server limits, the shape of the economy, licence rules.

## 8. The prototype

It can be the whole project (`prototype`) or M0 of a larger one. The rules are the same.

- **One question** with a pass line, taken from idea-to-design's riskiest assumption when there is
  one. "Is the core action fun without art or goals?" is the default.
- **Two to five days** **(owner: "a few days")**. Suggested: day 1, two or three rival toys; day 2,
  keep one and add feel; day 3, one goal and a five-minute loop; then people play.
- **Placeholder or free art.** No credits are spent before the verdict.
- **Technology:** whatever is quickest to run and show, usually a browser; the final engine only
  when feel, physics or looks are the question.
- **Where:** `<project>/prototypes/<question>/`, outside the product's source. Its code is
  throwaway unless a review approves a named part; rules and data may be kept. Product code never
  imports from it. The folder is excluded from the docs checker, since free asset packs carry their
  own Markdown. It is planned feature work, not a spike, so it may be committed; the project's
  workflow file says so.
- **How:** the normal project-build, never the wide mode.
- **Pass line** **(guess, the owner sets it)**: five people who have not read the documents play
  for ten minutes, and three ask to play again. Below that, the owner's own verdict decides.
- **Verdict:** continue, change or stop, written to `<project>/docs/evidence/` with what was seen.
  *Change* adds a new prototype milestone with the next free ID, placed next in the roadmap; its
  first feature corrects the documents the verdict made wrong. *Stop* sets the remaining milestones
  `dropped`, with an ADR. Mass content is never planned before *continue*: the first planning
  milestone is listed as `planned` at bootstrap but is not grounded until then, so M0 is always
  built with a stop after its close, whatever the owner chose for later milestones.
- It says what it cannot answer: long-term retention, economy, content cost, server scale.

An owner who has decided that building waits for a complete design keeps that rule: the prototype
is a design experiment, and the product's own code still starts after the freeze.

## 9. Technology

A reference file, `technology.md`, holds rules that last and one table that does not.

**Lasting rules**

- Rules live in a core with no graphics, no clock and seeded chance, so agents test them in
  seconds. That matters more than the engine.
- Score each option on: text files agents can read and compare; running and testing without a
  screen; agent tool servers; export targets; licence, price and territory; maturity; a fallback.
- Name capabilities, then products: engine, server, concept art, mesh, rig, motion, sound, music,
  voice, maps, strings, unit test, play driver, visual check, simulator, load bots, crash reports,
  telemetry, release. Each capability says when a game needs it and what proves it works.
- "It compiles" is never evidence for a feature a player sees: a run, a clip or a screenshot is.
- Code and data can be built wide; scenes in an editor, generated assets and feel cannot.

**The dated table** gives a starting candidate per kind of game and per capability, each with a
source and the date checked. The skill treats a row older than 60 days as a lead to check, not an
answer.

**The step.** During the brainstorm, and again before the slice and before release, the skill
searches current sources and makes a short comparison, kept in the scratch list until
`architecture.md` is written in group three: options, dated
sources, licence, a fallback, a recommendation. When two options remain it proposes a time-boxed
trial. The result is an ADR the owner accepts. It never reopens an accepted decision silently: new
evidence against one is reported as a finding.

**Licences.** Every generated or bought asset has a row in the asset register from the first one:
source, tool, terms and their date, revenue or territory limits, placeholder or final. A release
refuses an asset with no row.

## 10. The profile's other sections

- **Vocabulary:** identity, plus slice, scope tier, content manifest, playtest, freeze.
- **Example instance and evidence.** The instance is one playable unit in the real data format.
  Evidence kinds: a simulation over seeds; a bot that plays to an end; a watched playtest with
  numbers; the owner's yes on an art or sound sheet; a performance reading on a named device. An
  agent playing the game finds defects and never judges fun.
- **M0** is the prototype, except where a playable prototype with a verdict already exists; then
  M0 is the test harness: the rules core, the simulator, a scripted play-through, screenshots and
  one command that runs them all.
- **Milestone exits** carry two parts from the slice on: what a machine checks, and what the owner
  judges.
- **Non-goals to confirm:** content before the core is proven, ports, authoring-tool polish, the
  most impressive system unless it proves the loop, live services before a public test.

## 11. Starting from a design that already exists

A repository with vision notes or design documents takes the docs-first path
(`references/core/adoption.md §4`) with one addition: after classification, the existing documents
are read against the coverage template, and the contradiction pass runs over them before anything
new is written. The coverage map is the result. Pass one then writes only what is missing or
partial; good documents become the contract as they are. If no playable build exists, M0 is still
the prototype.

## 12. What changes in the kit

**New files** in `skills/project-bootstrap/`:

| File | Holds |
|---|---|
| `references/profiles/game.md` | The seven sections, about 90 lines |
| `references/profiles/game/documents.md` | The catalogue and every outline (§5) |
| `references/profiles/game/planning.md` | The two passes, gates, checks and freeze (§7), sizes and re-sizing (§4) |
| `references/profiles/game/prototype.md` | §8 |
| `references/profiles/game/technology.md` | §9, with the dated table |
| `assets/templates/game/coverage.md` | The rows of §6 |
| `assets/templates/game/workflow-planning.md` | The planning section added to a project's workflow file (§7) |
| `assets/templates/game/system.md` | The common outline of a system doc (§5) |
| `assets/templates/game/content-manifest.csv`, `assets/templates/game/asset-register.csv` | Column headings and one marked example row |

**Edited files**

- `references/profiles/README.md`: rows in §1 and §4, a sentence on sizes, and that a `game`
  project owns its server and security documents instead of borrowing them.
- `references/profiles/data-driven-product.md`: its opening line and the README row point anything
  that is played to `game`. Projects already on it are not moved.
- `references/core/long-horizon.md`: a new section 1a, full planning, that other profiles may use
  only when the owner asks.
- `references/core/doc-kinds.md §4` and `assets/templates/DOCS.md`: the outline's exception (§7).
- `skills/project-build/`: `ground.js`'s `planning` argument; a new script,
  `assets/workflows/passes.js`, for the contradiction passes (§7); `SKILL.md §8` does not run ahead when a
  milestone's exit is an owner's verdict; the matching sentences in `references/sittings.md`.
- `SKILL.md`: short pointers in C0's questions 4 and 5, §3, §4 (generation) and §7. It is 449 lines
  and must stay under 500, so the procedure lives in `planning.md`.
- `README.md`, `BOOTSTRAP.md` and the counts of profiles; the five version places.

**Tests:** every size names a tier, an M0 and its documents; every file the profile cites exists;
the seven-section contract still holds; the coverage template has the rows of each size; no
product name appears in `game.md`, `documents.md`, `planning.md` or `prototype.md`; the dated
table's rows each carry a date and a source; the filled coverage template and a project with a
`prototypes/` folder lint clean; a planning milestone's document tasks are marked, and any other
milestone's still are not. The linter is not changed.

## 13. How we know it works

Before release, two dry runs of pass one on invented games, one `small` and one `online`, judged
by an agent that did not write the profile:

1. The small game ends pass one with at most ten design documents.
2. A fresh agent works one example from each game's `core-rules.md` by hand and invents nothing.
3. The contradiction passes over each finished set end by the rule of §7, every item they found is
   fixed or stands as an open question with its assumption, and what the last pass found that changes
   the build is named to the owner.
4. Every omitted document has a reason in the coverage map.
5. The owner gets at most three review gates between the end of the brainstorm and the roadmap.

Results go to `evals/` as earlier releases' did. The `mmo` size was not tried for
2.22.0. A trial on an existing large design needs the owner's yes, is made outside this repository, and
brings nothing from that design into it. The document counts, planning
milestones and time figures stay marked as guesses until a project measures them.

## 14. Left to the builder

The wording and order inside each reference file; the exact column names of the two CSV files; the
invented games for the dry runs; the starting rows of the dated table, researched on the day it is
written.
