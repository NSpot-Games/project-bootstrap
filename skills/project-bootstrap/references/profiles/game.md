# Game

For anything that is played, from a puzzle on a phone to a shared world. The game's size decides its documents, its tier, its first milestone and how deep the plan goes. This file is the outline; four references hold the rules, each read when its step comes:

| Reference | Read it |
|---|---|
| `references/profiles/game/planning.md` | to choose the size (its §1), then in full before the brainstorm: the budgets, the two passes, the gates, the checks, the freeze |
| `references/profiles/game/technology.md` | in the brainstorm, before the engine or any tool is proposed |
| `references/profiles/game/documents.md` | before each design doc: what that doc must settle at this size |
| `references/profiles/game/prototype.md` | before M0 is written; at `prototype` size before the brainstorm, since the first design doc holds the question and the pass line |

## 1. Fits when

The central artefact is something a person plays. A question about whether a game would be fun belongs here too, at `prototype` size, and not on `references/profiles/research-prototype.md`. Authored data that is read or run, not played, belongs on `references/profiles/data-driven-product.md`; a story the reader can win or fail is played. A tool or site for a game is part of the game when it lives in the game's repository. On its own it takes the profile of its own central artefact; a level editor goes to `references/profiles/data-driven-product.md`.

## 2. Design docs

The rows are in the order the docs are written; which of them may be written at the same time is in `references/profiles/game/planning.md §3`. *Written at* names a group of pass one, which is the bootstrap, or pass two, which is the planning milestones after the prototype's verdict (`references/profiles/game/planning.md §3` and its §5). Pass two also completes what pass one left open. *Sections* is a summary: the full outline of each doc is in `references/profiles/game/documents.md`.

| File | Sections | Sizes | Written at |
|---|---|---|---|
| `<project>/docs/design/<product>-design.md` | pitch and player; pillars; the core loop and the loops around it; session length; business model; budgets; non-goals; cap on concepts and currencies; success criteria | all; at `prototype` one page, with the question, the pass line and the technology choice | Frame |
| `<project>/docs/design/shared-numbers.md` | every number of the game two docs use, with its value or formula and unit | `mid` up; at `small` the opening section of the core rules | Frame |
| `<project>/docs/design/coverage.md` | each part a shipped game of this size needs, and whether it is designed, partial, missing or left out with a reason | `small` up | Frame |
| `<project>/docs/design/system-map.md` | what each system owns, takes and gives | `mmo` | Frame |
| `<project>/docs/design/core-rules.md` | the numbered rules of the core loop; data records with ids; three worked examples with numbers; what the rules engine may depend on | all; at `prototype` one page, which also holds the playable instance | Core |
| `<project>/docs/design/controls-and-interface.md` | input on each platform; camera; HUD; every screen and its links; settings; accessibility | `small` up | Core |
| `<project>/docs/design/example-<instance>.md` | one playable instance in the real data format, walked through against the numbered rules | `small` up; at `prototype` a section of the core rules | Core |
| `<project>/docs/design/systems/<system>.md` | one per system the game has, on the ten-part outline of `references/profiles/game/documents.md §6` | `mid` up; at `small` a section of the core rules until it outgrows a page | Shape, one page each; pass two in full |
| `<project>/docs/design/network-and-servers.md`, `<project>/docs/design/accounts-and-moderation.md`, `<project>/docs/design/cheating-and-abuse.md`, `<project>/docs/design/telemetry.md`, `<project>/docs/design/live-operations.md` | one per subject, on the same ten-part outline (`references/profiles/game/documents.md §4`) | `online` and `mmo` | Shape, one page each; pass two in full |
| `<project>/docs/design/world-capacity.md`, `<project>/docs/design/persistence.md`, `<project>/docs/design/social-structure.md`, `<project>/docs/design/content-pipeline.md`, `<project>/docs/design/weekly-loop.md`, `<project>/docs/design/end-of-service.md` | one per subject, on the same ten-part outline (`references/profiles/game/documents.md §5`, which also adds to `<project>/docs/design/systems/economy.md`) | `mmo` | Shape, one page each; pass two in full |
| `<project>/docs/design/look-and-sound.md` | art direction with references, proposed and then approved; audio direction with its event list; asset classes, each with a budget and an acceptance test | `small` up | Shape, as direction; pass two in full |
| `<project>/docs/design/architecture.md` | engine and stack, with the comparison they came from; the rules core apart from the picture; saves; performance budget per device class; test harness; CI budget (`references/core/economy.md §3`); at `small` and `mid`, what is stored or sent about players | `small` up; at `prototype` three lines of the product design doc | Shape; performance budgets in pass two |
| `<project>/docs/design/production-plan.md` | scope tiers and the cut line; content counts with cost per unit; the milestone outline; the owner's gates; release; legal and licence rules | `small` up | Shape, with rough counts; pass two in full |
| `<project>/docs/design/first-session.md` | the first session minute by minute; unlock order; progression; difficulty; failure and retry | `small` up | pass two |

At `prototype` size there are no groups and no pass two: the two docs are written at the bootstrap, each behind its own gate. Two registers sit beside the docs: `<project>/docs/design/asset-register.csv` at every size, and `<project>/docs/design/content-manifest.csv` from `small` up.

## 3. Vocabulary

Identity: this profile changes none of the words the templates use.

| Template word | This profile's word |
|---|---|
| core loop | core loop |
| player | player |
| playtest | playtest |
| centrepiece moment | centrepiece moment |
| milestone | milestone |
| feature | feature |
| data model | data model |
| example instance | example instance |
| runtime | runtime |
| exit criteria | exit criteria |
| evidence | evidence |

Where the procedure says the data-model doc, a game means `<project>/docs/design/core-rules.md`: it holds the data records, and it is corrected when the example exposes a gap.

These words have a fixed meaning here. What the glossary takes from both tables is in `references/profiles/game/documents.md §2.11`.

| Word | Meaning |
|---|---|
| core loop | what the player does again and again inside one level, match or run; the core rules cover it. What brings a player back over a session or a week is a loop around it |
| scope tier | `slice`, `release` or `later`: the part of the game a thing is first needed in. One is open at a time. Not the project's tier |
| slice | the first scope tier: a small part of the game at the quality meant for the whole. At `small` size it is the whole first release, since `slice` and `release` are one tier |
| content manifest | the register with one row for each item of content |
| playtest | people play a build, with no explanation, while someone records what they do |
| freeze | the point after which changing a rule of the open scope tier takes an ADR |

## 4. Example instance and evidence

Example instance: one complete playable unit (a level, a fight, a run) in the game's real data format, under the C0 example location with its README, and walked through in `<project>/docs/design/example-<instance>.md`. From `small` up it is written in the Core group. A new game has no real instance yet, so this one is the constructed stand-in of `SKILL.md §3`(b): its README says so, and its id in the data is `example-<instance>` (after the collection's id prefix, where it has one), the only mark its invented values need. A record made up only for this instance carries `example-` in the same place; the played instance never does. The prototype saves a played one, and the first planning milestone replaces the stand-in with it (`references/profiles/game/prototype.md §2`); the replacement is not a feature of M0. Where a playable prototype already exists, take the instance from it. At `prototype` size the walkthrough is a worked example in the core rules, and M0 saves the instance. Evidence is linked from its milestone, under `<project>/docs/evidence/`. For something played it is a run, a clip or a screenshot of the feature; a simulation over many seeds; a bot that plays the example to an end; a watched playtest, with its numbers; the owner's yes on an art or sound sheet; or a performance reading on a named device. For a planning milestone it is the result of the checks in `references/profiles/game/planning.md §6`.

An agent that plays the game finds defects. It never judges whether the game is fun.

## 5. Default tier and M0

The size sets the tier. A game is never lite: the project-build skill needs milestone files.

| Size | Tier | M0 |
|---|---|---|
| `prototype` | Standard | the prototype, and the only milestone |
| `small` | Standard | the prototype |
| `mid` | Full | the prototype |
| `online` | Full | the prototype |
| `mmo` | Full | the prototype |

M0 is nearly always the prototype (`references/profiles/game/prototype.md`). From `small` up, where a playable prototype already has the verdict *continue*, M0 is the test harness instead: the rules core, the simulator, a scripted play-through, screenshots, and one command that runs them all. Where its verdict is *change*, M0 is a new prototype. The first planning milestone comes next, and is not grounded before the verdict *continue* (`references/profiles/game/planning.md §5`).

From the first milestone that builds the `slice` tier, every exit has two parts: what a machine checks, and what the owner judges.

## 6. Suggested non-goals

Starting categories to confirm or replace during Brainstorm:

- Content in quantity before the core is proven.
- Ports to more platforms before the game works on one.
- Polish on authoring tools.
- The most impressive system in the design, unless it is the one that proves the core loop.
- Live services, such as seasons and events, before a public test.

## 7. Profile-specific lessons

1. Prove the fun before writing the detail. Months of design that rest on an untested core are lost when the core changes, so a few days of play come before pass two.
2. Go through the coverage map row by row. A design that is deep on features still leaves out whole parts of a game; controls, HUD, death and audio are the ones missed, and reading what was written does not show what was not.
3. Ask for evidence a player could see: a run, a clip or a screenshot. "It compiles" says nothing about a feature that is played.
4. Multiply content counts by the cost per unit before promising them. When the total does not fit the budgets, offer the owner a smaller scope.
5. Know what many agents cannot build at once: scenes made in an editor, generated assets and the feel of the game. Plan those one after another, and keep as much as possible in code and data.
