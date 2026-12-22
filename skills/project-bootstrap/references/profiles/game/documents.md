# Game documents

Which design documents a game writes at each size, and what each one must settle. Every document
carries the header, the *Decisions* section, the open-questions pointer and the changelog of
`references/core/doc-kinds.md §3`; the outlines below do not repeat them. The sizes, and how much of
each document is written when, are in `references/profiles/game/planning.md`.

## 1. Which documents, by size

`file` is a document of its own. `section of` names the document that holds the content instead.
`–` is not written at that size.

| Document | `prototype` | `small` | `mid` | `online` | `mmo` |
|---|---|---|---|---|---|
| `<project>/docs/design/<product>-design.md` | file | file | file | file | file |
| `<project>/docs/design/core-rules.md` | file | file | file | file | file |
| `<project>/docs/design/controls-and-interface.md` | – | file | file | file | file |
| `<project>/docs/design/example-<instance>.md` | section of `<project>/docs/design/core-rules.md` | file | file | file | file |
| `<project>/docs/design/first-session.md` | – | file | file | file | file |
| `<project>/docs/design/look-and-sound.md` | – | file | file | file | file |
| `<project>/docs/design/architecture.md` | section of `<project>/docs/design/<product>-design.md` | file | file | file | file |
| `<project>/docs/design/production-plan.md` | – | file | file | file | file |
| `<project>/docs/design/shared-numbers.md` | – | section of `<project>/docs/design/core-rules.md` | file | file | file |
| `<project>/docs/design/coverage.md` | – | file | file | file | file |

To these are added, from `mid` up, a document for each system the game has (§3; at `small` only a
system that outgrows a page), from `online` up the documents of §4, and at `mmo` those of §5.

| Size | Design documents (guess) |
|---|---|
| `prototype` | 2 |
| `small` | 8 to 10 |
| `mid` | 12 to 18 |
| `online` | 16 to 24 |
| `mmo` | 25 to 35 |

Count the Markdown files under `<project>/docs/design/`, without the coverage map. The counts are
guesses that no project has measured. They are not targets: a system the game does not have gets no
document.

Two CSV registers sit in the same folder and are not counted. The asset register, at every size, has
a row for each asset that is generated, bought or taken from a free source: its source, tool, terms
and limits (`references/profiles/game/technology.md §5`). The content manifest, from `small` up, has
a row for each item of content: its area, scope tier, dependencies, state and cost per unit.

## 2. The documents every game has

At `prototype` only the first two are written, one page each, holding what their Prototype line
names. From `small` up a document settles everything under Settles. At `small` it is short: the Small
line says how, and an item that line does not name is settled in one or two sentences. From `mid` up
the document also settles what the Larger line names.

### 2.1 `<project>/docs/design/<product>-design.md`

- **Settles:** the pitch in one sentence; the player it is for; three to five pillars, used to
  break ties; the core loop and the loops around it, by timescale (a moment, a session, a week); what
  the first release holds; session length; business model; the budgets of time, owner hours, monthly
  spend and asset credits; non-goals; the cap on concepts and currencies a player must learn; success
  criteria by phase. It is the one home of the numbers the owner sets for the project: session length,
  prices, budgets, the cap, the criteria.
- **Prototype:** the pitch and the player in one sentence, the one question the prototype answers and
  its pass line, the loop, and the technology choice in three lines.
- **Small:** two timescales, a moment and a session; success criteria for the first release only.
- **Larger:** a loop at every timescale the game asks players to return on, and success criteria
  for each scope tier.

### 2.2 `<project>/docs/design/core-rules.md`

- **Settles:** the exact rules of the core loop, numbered; the data records, with ids; at least
  three worked examples with numbers, from the starting state to the result; what the rules engine
  may and may not depend on (no graphics, no clock, chance from a seed).
- **Prototype:** the numbered rules of the one loop, its data records, the input that triggers each
  action, and the three worked examples, one of them the playable instance. It uses the numbered
  headings of the Small line; one with nothing in it reads "Not at this size." It names the example
  folder chosen in C0's third question, which stays empty until M0 fills it.
- **Small:** also holds the shared numbers and the systems of §3 the game has. Its numbered headings
  are fixed when the Frame group creates it, so that no later group renumbers one: 1. *Shared numbers*;
  2. *Rules of the core loop*; 3. *Data records*; 4. *Worked examples*; 5. *What the rules engine may
  depend on*; 6. *Systems*, with a subsection `### 6.<n>` for each system; 7. *Decisions*, those of the
  systems included. A heading whose group has not come reads "Written in the Core group." or "Written
  in the Shape group."
- **Larger:** the core loop only. Each system has its own document, and this one says in which
  order the systems act when several apply to the same event.

### 2.3 `<project>/docs/design/controls-and-interface.md`

- **Settles:** every action and its input on each platform; the camera; what the HUD shows and
  when; every screen, what opens it and where it leads; the settings; accessibility.
- **Small:** one input table, one list of screens with their links, and the accessibility options
  as a paragraph.
- **Larger:** remapping and each input device; the camera's rules in every situation that changes
  it; the empty, loading and error state of each screen; accessibility as numbered rules.

### 2.4 `<project>/docs/design/example-<instance>.md`

- **Settles:** one complete playable instance (a level, a fight, a run) in the real data format,
  walked through step by step against the numbered rules. Every id it uses resolves. Every gap it
  exposes goes to the numbered *Gaps* section of the instance's README in the example folder.
- **Small:** one instance, from start to win and from start to loss.
- **Larger:** an instance that uses every system in the `slice` scope tier at least once.

### 2.5 `<project>/docs/design/first-session.md`

- **Settles:** what the player sees, does and learns, minute by minute; the order things unlock;
  progression after that; how difficulty rises; what failure costs and how a retry starts.
- **Small:** a table of the first session and one paragraph each on progression, difficulty and
  failure.
- **Larger:** progression as a table of steps with the time each is meant to take; difficulty by
  area or tier; what a player who skips, fails repeatedly or stops halfway meets next.

### 2.6 `<project>/docs/design/look-and-sound.md`

- **Settles:** the art direction with references, each marked `proposed` until the owner approves it
  and then `approved` with the day; the audio direction with a list of events that make a sound;
  animation and effects; each asset class with its budget (size, triangles, length) and an acceptance
  test.
- **Small:** one paragraph and the references for the art, one event list for the audio, one table
  of asset classes.
- **Larger:** the direction for each area or faction that differs, the rule for which sound wins
  when several play, and one approved sample for each asset class.

### 2.7 `<project>/docs/design/architecture.md`

- **Settles:** the engine and stack, with the comparison they were chosen from
  (`references/profiles/game/technology.md §4`); the rules core, kept apart from the picture; saves;
  the performance budget for each device class; the test harness; the CI budget
  (`references/core/economy.md §3`); the telemetry events, while telemetry has no document of its
  own; at `small` and `mid`, in a section of its own, what the game stores or sends about its
  players, crash reports included: which data, why, where, for how long, and how it is deleted.
- **Small:** one line per module, one save record, one reference device with its frame time, memory
  and download size, and the player-data section, or one sentence that nothing is stored or sent.
- **Larger:** the interfaces between modules; save versions and how an old save is migrated; a
  budget for each device class, divided among the systems that use it.

### 2.8 `<project>/docs/design/production-plan.md`

- **Settles:** the scope tiers and the cut line; content counts with the cost per unit, in owner
  hours, credits and money; the milestone outline to the end of the horizon
  (`references/profiles/game/planning.md §8`), each milestone with a goal, a provisional exit, a
  feature outline, the owner's gate, the owner's hours it needs besides content, and its weeks; the
  release steps; the legal and licence rules. The writer estimates the weeks, *recommended, not
  confirmed*: the owner's hours the milestone needs divided by the hours a week, or the agents'
  working days when those take longer, plus any wait that no work can fill, such as a closed test of
  fixed length, a store review or the search for players.
- **Small:** `slice` and `release` are one tier; one table of content counts; the store and the
  age rating as a paragraph.
- **Larger:** counts by scope tier and area, their total set against each budget of the product
  design document, and what is cut first when the total does not fit.

### 2.9 `<project>/docs/design/shared-numbers.md`

- **Settles:** one home for every number of the game that two documents use: its name, value or
  formula, unit, and the documents that use it. A value not yet known carries a starting value and
  the mark `tune in play`, also when a measurement and not play will settle it. The owner's numbers
  for the project stay in the product design document (§2.1); the length of a match and the counts
  of content live here. Facts about a tool or a store stand in the architecture document or the
  production plan. Every other document cites the name and does not repeat the value. The value may
  stand beside the name in five places: the pitch, a worked example, the example instance or an
  example record, the production plan's count table, and a decision that chose it. The commit that
  changes a value corrects these too.
- **Small:** section 1 of `<project>/docs/design/core-rules.md`.
- **Larger:** its own file, written straight after the product design document.

### 2.10 `<project>/docs/design/coverage.md`

- **Settles:** which parts of a shipped game of this size are designed, partial, missing or left
  out with a reason. It is made from `assets/templates/game/coverage.md`.
- **Small:** the rows for every game, plus those for money or trading when the game has either.
- **Larger:** also the online rows from `online` up and the persistent-world rows at `mmo`.

### 2.11 `<project>/docs/GLOSSARY.md`

Not a design document: it is made from `assets/templates/GLOSSARY.md` and has that file's shape, with no
Decisions section, pointer or changelog. From `small` up the Frame group writes it; at `prototype` size
generation does.

- **Settles:** one name and one meaning for each thing of the game that two documents speak of; the
  words of the second table of `references/profiles/game.md §3`, with the meanings given there; and
  from its first table only the words this game's documents use, each with its meaning in this game. The
  centrepiece moment is the moment the pitch promises; when the product design names none, it gets no
  entry.
- **Prefixes:** the document that creates a collection of records adds its row.

## 3. By system

A system is written only when the game has it. From `mid` up it is
`<project>/docs/design/systems/<system>.md`, on the outline of §6. At `small` it is a subsection of the
*Systems* section of `<project>/docs/design/core-rules.md` (§2.2), and moves to that same path, on the
same outline, when it outgrows a page: about 60 lines (guess). At `prototype` it is only the rules the
one loop needs, in the core rules. Each entry lists the questions the Rules section must answer, those
about checks and failures included. Where an entry puts something in `###` sections under its Rules, at
`small` they are `####` sections of the system's own subsection.

- **Enemies and AI:** What does each enemy sense, and how far? How does it choose its next action,
  and what does it do when no action is possible? How does it warn the player before it acts? How
  many act at once?
- **Characters and builds:** Which stats exist, and what does each change? What does a player
  choose, when, and can the choice be undone? How do bonuses combine, and what is the cap?
- **Items:** Which kinds exist, and how does a player get, hold, use and lose each? How much can be
  carried, and what happens when it is full? What decides a drop, and its odds?
- **Crafting:** What goes in and what comes out? Where and how long does it take? Can it fail, and
  what is lost? Where is a recipe learned?
- **Economy:** Which currencies exist? What creates each, what removes it, and at what rate per hour
  of play? What is the cap? How long does each main purchase take to earn? The economy tables are
  `###` sections under its Rules.
- **Shop and monetisation:** What is sold, at what price, and what does it change in play? What is
  never sold? Which odds are shown? How do refunds, spending limits, minors and advertising work?
  Below `online`, also: What could be gained by cheating or abuse, what is checked, and what is the
  response? (A game with trading and no shop answers this under its economy.)
- **Levels or zones:** What is one made of, and how large is it? What opens it and what completes
  it? What does it hold, by count? What returns after the player leaves, and when? The plan of each
  area or level is a `###` section under its Rules.
- **Traversal:** Which ways of moving exist, with speed, height and cost? What stops movement? What
  can never be reached, and what happens to a player who gets stuck or falls out?
- **Quests and events:** What starts, advances, fails and ends one? What does it give? What happens
  when its target is gone or its steps are done out of order? How many run at once?
- **Story and cast:** Who are the characters, and what does each want? What is told, in what order,
  and by what means? What does a player's choice change? What happens when text is skipped?
- **Procedural generation:** What is generated and what is fixed? What does the seed decide? What
  must every result satisfy, how is that checked, and what happens to a result that fails?
- **Player creation:** What can a player make, within what limits? How is it saved and shared? Who
  can see it, how is it reported, and what is removed?
- **Versus play:** Who meets whom, and by what rating? What is made equal between players? What wins,
  draws and ends a match? What happens when a player leaves?
- **Side modes:** How is each entered and left? Which core rules change in it? What does it give to
  the main game, and what is the cap on that?
- **Localisation:** From `small` up every game that shows text has this, with one language too.
  Which languages, in which scope tier? Where does every string live, and with what id? How do
  plurals, longer text, fonts and right-to-left scripts work? Who checks a translation?
- **Live generative AI:** What may it produce while the game runs, and what may it never change?
  What is checked before a player sees it? What happens when it is slow, wrong or unavailable? What
  does one player cost per hour?

## 4. From online up

Each is a file of its own, on the outline of §6.

- **Network rules and servers**, `<project>/docs/design/network-and-servers.md`: What does the server
  decide, and what may a client decide? What is sent, how often, and at what size? What delay is
  allowed, and what does a player see beyond it? How does a matched group reach a server? (Who is
  matched with whom is settled in versus play when the game has it, and here only when it does not.)
  What happens on a disconnect, a reconnect and a server stop?
- **Accounts, privacy and moderation**, `<project>/docs/design/accounts-and-moderation.md`: How does
  a player sign in, recover and delete an account? What personal data is kept, why, where and for
  how long? What applies to minors? What can players say or show, how is it reported, who acts, and
  within what time?
- **Cheating and abuse**, `<project>/docs/design/cheating-and-abuse.md`: What would a cheater gain
  from each system? Which values does the server check, and against what limit? What is limited per
  account and per hour? What is the response to each abuse, and how does a player appeal?
- **Telemetry**, `<project>/docs/design/telemetry.md`: Which question does each event answer? What
  are its name and fields? What is never recorded? How long is it kept, and which reading raises an
  alarm?
- **Live operations and running cost**, `<project>/docs/design/live-operations.md`: How does an
  update reach players, and how is it taken back? What can change without an update? What happens in
  an outage, and what are players told? What does the game cost per month at each player count, and
  at what cost does it stop? At `mmo` also: Which live events run, and when? Who staffs the service
  each week? What can support staff see, restore or change for a player, and how is that recorded?

## 5. At MMO size

Write the system map before any system document. Zones or shards are the default, not one seamless
world; a seamless world is the owner's decision, never an agent's.

- **System map**, `<project>/docs/design/system-map.md`: a table with one row per system: what it
  owns, what it takes and from which system, what it gives and to which. Every piece of state has
  exactly one owner, and every "takes" matches a "gives". It does not follow the outline of §6.

The others are on the outline of §6:

- **World capacity and zones**, `<project>/docs/design/world-capacity.md`: How many players does one
  zone or shard hold, and what happens to the next one? How does a player cross between zones? What
  happens when a crowd gathers in one place? What does an empty zone do?
- **Persistence, migration and restore**, `<project>/docs/design/persistence.md`: What is saved, when,
  and how much can be lost in a crash? How does saved data move to a new format? How is one player,
  or the whole world, restored, and how is a restore rehearsed?
- **Social structure**, `<project>/docs/design/social-structure.md`: Which groups exist, how large are
  they, and what does each let players do together? Who holds which rights in a group? What happens
  when a leader leaves? What can a player do alone?
- **Economy sources, drains and simulation**, the same file as the economy of §3,
  `<project>/docs/design/systems/economy.md`: What is every source and every drain, with its rate? How
  do players trade, and what cannot be traded? What does a simulation over months of play show for
  prices and hoards, and which result fails it?
- **Content pipeline**, `<project>/docs/design/content-pipeline.md`: Which steps take an item from
  the manifest into the game? What does each step cost, and which can run at the same time? What
  checks the result, and who approves it?
- **Weekly and returning-player loop**, `<project>/docs/design/weekly-loop.md`: What renews each week,
  and what is there to do when it is done? What is the most a player can gain in a week? What does a
  player who was away for a month find, and how do they catch up?
- **End of service**, `<project>/docs/design/end-of-service.md`: What would end the service, and who
  decides? How long before the end are players told? What happens to purchases, accounts and personal
  data? What stays playable?

## 6. The common outline

Every document of §3 and §4, and of §5 except the system map, has these ten sections. Copy
`assets/templates/game/system.md`.

1. **What it owns:** the state and decisions that are this system's alone.
2. **What it takes and gives:** each exchange with another system.
3. **Decided points it keeps:** decisions made elsewhere that it must not break.
4. **Rules:** numbered.
5. **The data record:** every field, with one real example.
6. **Limits and edge cases.**
7. **Automatic checks:** what a machine proves.
8. **What waits for a playtest.**
9. **Scope tier:** `slice`, `release` or `later`.
10. **Decisions**, then the open-questions pointer and the changelog.

Every statement in a rules section is a constraint, in these documents and in
`<project>/docs/design/core-rules.md`. A suggestion an agent may change goes under its own heading,
`### Suggestions`, and nowhere else, so that agents working in parallel know which is which.
