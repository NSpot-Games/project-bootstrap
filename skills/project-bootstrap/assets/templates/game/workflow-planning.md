## 11. Planning the game
Delete this paragraph on copying. This section takes the workflow file's next free number: when that is not 11, change the heading, the subsections and every §11 below. A `prototype`-size project keeps 11.3, 11.7 and 11.8 only, with their numbers.

### 11.1 The two passes
Pass one, at the bootstrap, settled the core rules in full and gave every other system one page. The prototype comes next (§11.3). Pass two then completes the documents of the open scope tier (§11.2), and runs again each time a tier opens.
Pass two is one or more planning milestones: milestones whose features are documents, three to ten, each one document or one group of documents. The milestone's Notes carry this line:

- **Planning milestone:** yes

A planning milestone has plans, claims, evidence and a close like any other. Its exit is taken from the conditions of §11.5, for the documents it writes. The exit of a tier's last planning milestone is all five conditions, for the whole tier.
- Complete a system's page where it stands: fill every heading that reads "Left to pass two.", number the rules, and keep the heading numbers. A system that needs a new file starts from `tools/templates/system.md`.
- Each document has a writer, and a different agent that runs the buildable check (§11.4) on it.
- The task is to decide. Choose, and mark the choice *recommended, not confirmed* or `tune in play`. Stop only for scope, money, a licence or a pillar.
- Together the planning milestones of a tier cover, for that tier: every system document in full; the content manifest; the asset register; area or level plans, as sections of the levels or zones document; the economy tables, as sections of the economy document; the example, extended to every system in the `slice` tier; the controls and screens of the tier's systems; the first session; the look and sound; the performance budgets, in the architecture document; and, for an online game, the server plan.
- Their order is: systems; content and world; look, sound and assets; servers and operations. Join neighbours when there are fewer milestones. The outline in `docs/design/production-plan.md` names them.
- When a document is finished, set its rows in `docs/design/coverage.md`.

### 11.2 Scope tiers
Three: `slice`, `release` and `later`. In a `small` game `slice` and `release` are one tier. One tier is open at a time.
- `slice` opens on the prototype's verdict *continue*.
- The owner opens the next tier, at the close of the last milestone of the tier before it. Its planning milestones come first, and §11.5 must hold before anything in it is built.
- Work tagged for a closed tier is not built. A document about it fixes only what would be costly to change later: data formats and ids, save and account data, server limits, the shape of the economy, licence rules.

`docs/design/production-plan.md` outlines the milestones to the end of the horizon. The roadmap review reads that outline when it promotes a sketch. The roadmap owns the order and the goals: where the two disagree, correct the outline in the same commit.

### 11.3 The prototype's verdict
A prototype answers one question, against a pass line written before it is built. It is planned feature work, committed under `prototypes/`, and is not a spike. Product code never imports from it.
The milestone that builds it ends with everything a playtest needs: a build, a link or a file to open, the question, the pass line, and a sheet for what players do. The playtest happens after the milestone's close, so that close records the verdict as not given yet and promotes no sketch.
Until then a row in `docs/OPEN-QUESTIONS.md` asks for the verdict and blocks the first planning milestone, in the form below. A project that is only a prototype has no such milestone and no row.

| Question | Raised in | Blocks | Owner | Needed by |
|---|---|---|---|---|
| What is the prototype's verdict? | `docs/milestones/M0.md` | M1 | the owner | before M1 starts |

The owner gives the verdict. Write it into that milestone's evidence file under the heading "Verdict", with what was seen, and delete the row: the evidence file holds the answer, and *continue* needs no ADR. Then act on it:
- *continue*: the next milestone may start, and the roadmap review promotes the next sketch. Where the prototype is the whole project, the owner first chooses the larger size to grow to, recorded as an ADR.
- *change*: add a new prototype milestone with the next free ID, placed next in the roadmap, and make the milestone that follows depend on it. Its first feature corrects the documents the verdict made wrong. It is followed by a verdict in the same way: where a planning milestone waits, a new row in the open questions names the new prototype and blocks that same milestone.
- *stop*: set the remaining milestones to `dropped`, with an ADR that says why. A dropped sketch keeps its goal, and its line for an undecided exit is deleted.

A planning milestone is not grounded until the verdict is *continue*, even when it is already `planned`. No large amount of content is planned before then.

### 11.4 The contradiction pass and the buildable check
**The contradiction pass** covers a set of documents. An agent that wrote none of them reads the set and everything it cites, and lists every word with two meanings, every number with two values, and every edit one document asks of another that nobody made. Fix each item in the documents. One that only the owner can settle becomes a row in `docs/OPEN-QUESTIONS.md`, and both documents state the same assumption until it is answered. Then run the pass again. For a scope tier it is the last feature of the tier's last planning milestone, and covers every document of the open tier (§11.5).
**The buildable check** covers one document. An agent that did not write it confirms that:
- every actor has decision rules;
- every number has a value, a formula or the mark `tune in play`;
- every quantity taken from another document is defined there;
- every count has a manifest;
- one example can be worked through by hand without inventing a rule. Whatever had to be invented is the finding.

Without a second agent, a new session that did not write the documents does either check.

### 11.5 When planning is complete
All five hold for the open tier. The number of documents is never the measure.
1. No row of `docs/design/coverage.md` needed by the open tier is `missing` or `partial`.
2. Every document of the open tier passes the buildable check.
3. The content manifest, `docs/design/content-manifest.csv`, gives each item of the open tier its id, type, area, dependencies and state, and the counts times the cost per unit fit the budgets in the product design document.
4. The contradiction pass over all of these documents returns nothing.
5. No open question blocks the next two milestones.

The documents of the open tier are those named in its rows of the coverage map, and the design documents those cite. A cited page of a system whose scope tier is not open is not one of them: the contradiction pass reads it, and it does not take the buildable check.

### 11.6 The freeze
When planning is complete the open tier is frozen, `docs/design/core-rules.md` included. Changing a frozen rule takes an ADR, and the change edits every document it touches in the same commit. Changing a value marked `tune in play` does not.

### 11.7 Technology
The engine, the tools and the services were chosen from dated sources, and the choice is an ADR. Check it again before the first milestone that builds the `slice` tier, and again before release. A project that is only a prototype does not check it again.
Search current sources and compare the options in a short table: the source and its date, the licence, a fallback, a recommendation. A source older than 60 days is a lead to check, not an answer. When two options remain, propose a time-boxed trial. The owner accepts the result as an ADR. New evidence against an accepted choice is reported as a finding; the choice is never reopened silently.

### 11.8 Assets and release
Every asset that is generated, bought or taken from a free source has a row in `docs/design/asset-register.csv` from the day it enters the repository: its source, tool, terms and the day they were read, revenue or territory limits, and whether it is a placeholder or final.
Before a release, compare the assets in the build with the register. An asset with no row, whether generated, bought or taken from a free source, stops the release until it has one or is removed.
