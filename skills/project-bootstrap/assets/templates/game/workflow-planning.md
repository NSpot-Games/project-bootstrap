## 11. Planning the game
Delete this paragraph on copying. This section takes the workflow file's next free number: when that is not 11, change the heading, the subsections and every §11 below. A `prototype`-size project keeps 11.3, 11.7 and 11.8 only, with their numbers.

### 11.1 The two passes
Pass one, at the bootstrap, settled the core rules in full and gave every other system one page. The prototype comes next (§11.3). Pass two then completes the documents of the open scope tier (§11.2), and runs again each time a tier opens.
Pass two is one or more planning milestones: milestones whose features are documents, three to ten, each one document or one group of documents. The milestone's Notes carry this line:

- **Planning milestone:** yes

A planning milestone has plans, claims, evidence and a close like any other. Its exit is taken from the conditions of §11.5, for the documents it writes. The exit of a tier's last planning milestone is all five conditions, for the whole tier.
- Complete a system's page where it stands: fill every heading that reads "Left to pass two.", number the rules, and keep the heading numbers. A system that needs a new file starts from `tools/templates/system.md`.
- In a `small` game a system is a subsection of `docs/design/core-rules.md`: complete it there, on the ten points of `tools/templates/system.md`, its decisions in that document's own Decisions section, under the system's name. When it outgrows about 60 lines, move it to `docs/design/systems/<system>.md` and leave its heading with one line that points there.
- Each document has a writer, and a different agent that runs the buildable check (§11.4) on it.
- The task is to decide. Choose, and mark the choice *recommended, not confirmed* or `tune in play`. Stop only for scope, money, a licence or a pillar.
- Together the planning milestones of a tier cover, for that tier: every system document in full; the content manifest; the asset register; area or level plans, as sections of the levels or zones document; the economy tables, as sections of the economy document; the example, extended to every system in the `slice` tier and rewritten on the instance the prototype saved; the controls and screens of the tier's systems, and the settings; for the `slice` tier, the second technology check, before the documents that rest on its result; the first session, in a document of its own named first-session in `docs/design/` (minute by minute, unlock order, progression, difficulty, what failure costs; in a game larger than `small` also the time each step of progression takes, and what a player who skips, fails repeatedly or stops meets next); the look and sound (final budgets and an acceptance test for each asset class; in a game larger than `small` also one approved sample for each); the performance budgets, in the architecture document; and, for an online game, the server plan.
- Their order is: systems; content and world; look, sound and assets; servers and operations. Join neighbours when there are fewer milestones. The outline in `docs/design/production-plan.md` names them.
- When a document is finished, set its rows in `docs/design/coverage.md`.

### 11.2 Scope tiers
Three: `slice`, `release` and `later`. In a `small` game `slice` and `release` are one tier. One tier is open at a time.
- Each tier is a phase of the roadmap. `P1` is `slice`, with the prototype and the planning milestones in it, and its exit is the slice's. A later tier's phase is a sketch, and becomes `active` when the tier opens. A phase that opens does not change the project's documentation tier.
- `slice` opens on the prototype's verdict *continue*.
- The owner opens the next tier. The close of a tier's last milestone asks the owner whether to open the next. Until the yes, no milestone of that tier is grounded, even one already `planned`. Once the yes is recorded, the tier's phase becomes `active`, with its exit, and the one before it `done`. Its planning milestones come first, and §11.5 must hold before anything in it is built.
- Work tagged for a closed tier is not built. A document about it fixes only what would be costly to change later: data formats and ids, save and account data, server limits, the shape of the economy, licence rules.

`docs/design/production-plan.md` outlines the milestones to the end of the horizon. The roadmap review reads that outline when it promotes a sketch. The roadmap owns the order and the goals: where the two disagree, correct the outline in the same commit.

### 11.3 The prototype and its verdict
A prototype answers one question, against a pass line written before it is built. It is planned feature work, committed under `prototypes/`, and is not a spike. These rules hold for every prototype milestone, a later one that a *change* adds included:
- **Exit criteria**, in the milestone file: "The owner's verdict on the question <question>, against the pass line <pass line>."
- **Features:** three to five, built one after another in two to five days: two or three rival toys, each a different answer to the question; the kept toy, with feel; one goal and a five-minute loop; the playtest pack.
- **When the days run short,** drop the goal first; the loop then joins the kept toy's feature, and three features remain. Never cut the pack.
- **The toy to keep** is the owner's choice, and the work stops for it. Ask when the toys feature closes: say how to open each toy and which one you recommend. Only when the owner has said not to wait, keep the recommended toy and record that default in `docs/OPEN-QUESTIONS.md`. The other toys stay playable.
- **The core rules:** a toy may depart from them. The feature that develops the kept toy corrects their document in the same commit.
- **The example:** the feature that builds the loop saves its playable instance in the example folder. Where a constructed instance is there already, the played one stands beside the constructed one until the first planning milestone rewrites the walkthrough on it, deletes the constructed one with every record marked `example-`, and corrects what cites them.
- **Technology:** whatever is quickest to run and show. Use the game's final engine only when feel, physics or looks are the question. The choice binds the prototype only.
- **Assets:** placeholder or free, each free one with its row in the register (§11.8). No credits are spent before the verdict *continue*.
- **Code:** each prototype has its own folder, a later one for the same question too. Its code is throwaway, and product code never imports from it. A part enters the product only when a review approves that part by name; a planned feature then moves it into the product's source. Its rules and data may be kept.
- **The playtest:** players get the build and no explanation. An agent that plays the prototype can report defects; it never judges whether the game is fun.
- **What it cannot answer:** long-term retention, the economy, the cost of content, the load on servers. Never cite the verdict as evidence for any of them, and say so in the evidence file beside the verdict.

The playtest pack holds a build, a link or a file that opens without a developer; the question; the pass line; and a sheet with a line for each player: what they tried first, where they got stuck, when they stopped, whether they asked to play again.
The playtest happens after the milestone's close. The close sets the prototype milestone `done` when its features are ticked and the playtest pack opens; the evidence file lists the verdict and the pass line as not checked yet. It promotes no sketch, and the build stops there.
Until the verdict a row in `docs/OPEN-QUESTIONS.md` asks for it and blocks the first planning milestone, in the form below. A project that is only a prototype has no such milestone and no row.

| Question | Raised in | Blocks | Owner | Needed by |
|---|---|---|---|---|
| What is the prototype's verdict? | `docs/milestones/M0.md` | M1 | the owner | before M1 starts |

The verdict is always the owner's. A reached pass line is the recommendation to continue, never the verdict itself. When it is not reached, or too few people could play, the owner's own judgement decides. Write the verdict into that milestone's evidence file under the heading "Verdict", with what was seen, and delete the row: the evidence file holds the answer, and *continue* needs no ADR. With the verdict the owner also answers the gaps held in the milestone's Notes; the answers go into the core rules, and one left open keeps or gets a row in the open questions. Then act on it:
- *continue*: the next milestone may start, and the roadmap review promotes the next sketch. Where the prototype is the whole project, ask the owner whether to grow it and to which larger size, and stop. Growing is set-up work, recorded as an ADR; no milestone is added before it.
- *change*: add a new prototype milestone, `planned`, with the next free ID, placed next in the roadmap, and make the milestone that follows, where one exists, depend on it. Its first feature corrects the documents the verdict made wrong. Its question, pass line and features come from the owner's reply; propose what the reply does not say, and have the owner's answer before any of its plans is written. A verdict follows its close under these same rules: where a planning milestone waits, a new row in the open questions names the new prototype and blocks that same milestone.
- *stop*: set the remaining milestones to `dropped`, with an ADR that says why. The prototype milestone stays `done`; where no other milestone remains, the ADR is all there is to write. A dropped sketch keeps its goal, and its line for an undecided exit is deleted.

A planning milestone is not grounded until the verdict is *continue*, even when it is already `planned`. No large amount of content is planned before then.

### 11.4 The contradiction pass and the buildable check
**The contradiction pass** covers a set of documents. Agents that wrote none of them read the set and everything it cites, and list, with the path and section of both sides:
- every case for which two rules give different behaviour: who acts, what happens, when, or in which milestone;
- every number with two values;
- every word used with two meanings, and every thing with two names;
- every edit one document asks of another that nobody made, and every question a document leaves open that has no row in `docs/OPEN-QUESTIONS.md`.

They mark each item that **changes the build**: two builders who each followed one side would build different things. A number with two values always does. Every other item is wording. What an open-question row already holds is not listed again.

Every pass, one more that the owner asks for included, is made by four fresh agents, one for each line of the list: each reads the whole set and lists only its own kind. A fifth merges the four lists into one without repeats, opens both places of every item, drops an item where both sides can hold as written or where another passage settles it, and marks what changes the build. In a `small` game one agent makes each pass: the first pass reads the set once for each of the four kinds, a later one reads it once for all four. No agent of a pass has made an earlier pass or a fix. Where no agents can be started, a new session makes each pass and reads the set once for each kind, in a `small` game in the first pass only.

Every item is fixed in the documents. One that only the owner can settle becomes a row in `docs/OPEN-QUESTIONS.md`, and both documents state the same assumption until it is answered. After a pass that found an item that changes the build, fresh agents make the next pass over the same set. After a pass that found only wording, or nothing, its items are fixed and the passes are done. After the fourth pass they stop whatever it found. An item of the fourth pass that changes the build is fixed too and goes to the owner, named, with how it was fixed and that no pass has read the fix; the owner says whether to run one more pass or go on. One more pass ends by the same rule: with only wording, or nothing, the passes are done; with an item that changes the build, it is fixed and the owner is asked again.

For a scope tier the passes are the last feature of the tier's last planning milestone, and cover every document of the open tier (§11.5). After every pass, or every run of a build that holds several, the Verification log of the feature's plan gets the counts so far, as in "Contradiction passes: 9 items, 3 change the build; 2 items, 0 change the build. Nothing left." It says "Nothing left." only when the passes are done and every item is fixed or has its row; when the fourth pass, or one after it, found an item that changes the build, it says "Left to the owner:" and names the items. The close copies the line into the milestone's evidence file. A session that finds neither ending in the log goes on with the next pass.

**The buildable check** covers one document. An agent that did not write it confirms that:
- every actor has decision rules;
- every number has a value, a formula or the mark `tune in play`;
- every quantity taken from another document is defined there;
- every count has a manifest;
- one example can be worked through by hand without inventing a rule. Whatever had to be invented is a finding, and so is any rule the checker sees to be undecided, even if the example does not reach it.

In a document of the open tier a heading, or a part of one, that still reads "Left to pass two." is a finding, unless it belongs only to a scope tier that is not open. Not findings: a system whose scope tier is not open, and a point that an open-question row holds with its assumption stated.

A finding is fixed and another agent checks again; after a third check that fails, stop and put the finding to the owner.

Without a second agent, a new session that did not write the documents does either check.

### 11.5 When planning is complete
All five hold for the open tier. The number of documents is never the measure.
1. No row of `docs/design/coverage.md` needed by the open tier is `missing` or `partial`.
2. Every document of the open tier passes the buildable check.
3. The content manifest, `docs/design/content-manifest.csv`, gives each item of the open tier its id, type, area, dependencies and state, and the counts times the cost per unit fit the budgets in the product design document.
4. The contradiction passes over all of these documents (§11.4) have ended: the last pass found nothing that changes the build and its wording items are fixed, or every item is fixed and the owner has said to go on.
5. No open question blocks the next two milestones.

The documents of the open tier are those named in its rows of the coverage map, and the design documents those cite. A cited page of a system whose scope tier is not open is not one of them: the contradiction pass reads it, and it does not take the buildable check.

### 11.6 The freeze
When planning is complete the open tier is frozen, `docs/design/core-rules.md` included. Changing a frozen rule takes an ADR. While it is `proposed`, the frozen documents stay as they are and work goes on from the rule as it stands. The commit that records the owner's acceptance in the ADR also edits every document the change touches. Changing a value marked `tune in play` takes no ADR.

### 11.7 Technology
The engine, the tools and the services were chosen from dated sources, and the choice is an ADR. Check it again before the first milestone that builds the `slice` tier, and again before release. A project that is only a prototype does not check it again.
Search current sources and add to the comparison table in the architecture document, in the columns it has: among them the score, the source and its date, the licence and limits, a fallback, a recommendation. Before release, read again the terms and the price of everything in the build and every service it calls. A source older than 60 days is a lead to check, not an answer. When two options remain, propose a time-boxed trial. The owner accepts the result as an ADR. New evidence against an accepted choice is reported as a finding, a row in `docs/OPEN-QUESTIONS.md` for the owner; the choice is never reopened silently.
A person opens every account, accepts every licence or terms, signs in for the first time and pays. An agent never does: it says what is needed, what it costs and what the terms limit, then waits.

### 11.8 Assets and release
Every asset that is generated, bought or taken from a free source has a row in `docs/design/asset-register.csv` from the day it enters the repository: its source, tool, terms and the day they were read, revenue or territory limits, and whether it is a placeholder or final. One whose limits rule out how the game will be sold is replaced before release.
Before a release, compare the assets in the build with the register. An asset with no row, whether generated, bought or taken from a free source, stops the release until it has one or is removed.
