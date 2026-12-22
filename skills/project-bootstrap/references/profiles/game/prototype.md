# The prototype

A short playable build that answers one question before months of detail rest on the answer. It is
M0 of a larger game, or the whole project at `prototype` size; the rules are the same. When a
playable prototype already has the owner's verdict *continue*,
`references/profiles/game/planning.md §9` says what M0 is instead.

The project carries the rules its builders need in its own workflow file, in subsection 11.3 of
`assets/templates/game/workflow-planning.md`. A later prototype milestone follows them too.

An owner who has decided that building waits for a complete design keeps that rule: the prototype is
a design experiment, and the product's own code still starts after the freeze.

## 1. One question

- Take the question from the riskiest assumption in the vision notes, when there is one that play
  can test. Otherwise it is: "Is the core action fun without art or goals?"
- Write a pass line before anything is built. Propose this one (guess); the owner sets it: five
  people who have not read the documents play for ten minutes, and three ask to play again. For a
  question other than the default, keep the people and the time, and count what answers it.
- In `<project>/docs/milestones/M0.md` the question is the goal, and the exit is the line that
  subsection 11.3 gives. At `prototype` size the question and the pass line are also in
  `<project>/docs/design/<product>-design.md`.

## 2. The days

Two to five days of building; the playtest comes after them. M0 is built as any milestone is, with
the project-build skill, its features one after another and never many at once. It has three to five:

| Feature | Suggested day |
|---|---|
| Two or three rival toys: different answers to the question, each playable for a minute | 1 |
| The kept toy, with feel: response, timing, feedback on every action | 2 |
| One goal and a five-minute loop | 3 |
| The playtest pack (§4) | after the loop |

- **When the days run short,** drop the goal first: it only gives players a reason to keep playing.
  The loop then joins the kept toy's feature, and three features remain. Never cut the pack.
- **The toy to keep** is the owner's choice, and the work stops for it. Ask when the toys feature
  closes: say how to open each toy and which one you recommend. Only when the owner has said not to
  wait, keep the recommended toy and record that default in `<project>/docs/OPEN-QUESTIONS.md`. The
  other toys stay playable.
- **The core rules:** a toy may depart from `<project>/docs/design/core-rules.md`. The feature that
  develops the kept toy corrects that document in the same commit.
- **The example:** at every size the feature that builds the loop saves its playable instance in the
  example folder. From `small` up it stands beside the constructed one until the first planning
  milestone rewrites the walkthrough on it, deletes the constructed one with every record marked
  `example-`, and corrects what cites them.
- **Technology:** whatever is quickest to run and show, usually a browser. Use the game's final
  engine only when feel, physics or looks are the question. The choice binds the prototype only.
  `references/profiles/game/technology.md §3` lists places to start.
- **Assets:** placeholder or free. No credits are spent before the verdict *continue*. Each free
  asset gets its row in `<project>/docs/design/asset-register.csv` on the day it enters the
  repository.

## 3. Where it lives

- The prototype is in `<project>/prototypes/<question>/`, outside the product's source. `<question>`
  is a short name in the project's naming convention. A prototype that follows a *change* gets its
  own folder, even for the same question.
- In `<project>/docs/.check_docs.toml`, add `prototypes` to `exclude`: free asset packs carry
  Markdown of their own. The linter then reads nothing there, so rules and decisions stay in
  `<project>/docs/`.
- It is planned feature work, not a spike: unlike a spike's code, its code is committed to `main`.
- Its code is throwaway, and product code never imports from it. A part enters the product only when
  a review approves that part by name; a planned feature then moves it into the product's source.
  Its rules and data may be kept.

## 4. The playtest and the verdict

**The pack** is M0's last feature: a build, a link or a file that opens without a developer; the
question; the pass line; and a sheet with a line for each player: what they tried first, where they
got stuck, when they stopped, whether they asked to play again.

**The close.** The close sets the prototype milestone `done` when its features are ticked and the
playtest pack opens; the evidence file lists the verdict and the pass line as not checked yet. It
promotes no sketch. M0 is always built with a stop after its close, whatever the owner chose for
later milestones. Exits in two parts, one a machine checks and one the owner judges, start with the
first milestone that builds the `slice` tier.

**The playtest** comes after the close. Players get the build and no explanation. An agent that
plays the prototype can report defects; it never judges whether the game is fun.

**The verdict** is always the owner's. A reached pass line is the recommendation to continue, never
the verdict itself. When it is not reached, or too few people could play, the owner's own judgement
decides. Write the verdict into the evidence file under `<project>/docs/evidence/`, under the
heading "Verdict", with what was seen. From `small` up, also delete its row in the open questions
(`references/profiles/game/planning.md §5`). With the verdict the owner also answers the gaps held
in the milestone's Notes; the answers go into the core rules, and one left open keeps or gets a row
in the open questions. Then act on it:

- *Continue*: the next milestone may start, and the roadmap review promotes the next sketch. At
  `prototype` size, ask the owner whether to grow the project and to which size, and stop: growing is
  set-up work (`references/profiles/game/planning.md §1`), and no milestone is added before it.
- *Change*: add a new prototype milestone, `planned`, with the next free ID, placed next in the
  roadmap, and make the milestone that follows, where one exists, depend on it. Its first feature
  corrects the documents the verdict made wrong. Its question, pass line and features come from the
  owner's reply; propose what the reply does not say, and have the owner's answer before any of its
  plans is written. A verdict follows its close under these same rules. From `small`
  up, a new row in the open questions names it and blocks the same planning milestone.
- *Stop*: set the remaining milestones to `dropped`, with an ADR that says why. The prototype
  milestone stays `done`; where no other milestone remains, the ADR is all there is to write. A
  dropped sketch keeps its goal, and its line for an undecided exit is deleted.

No large amount of content is planned before *continue*.

## 5. What it cannot answer

A prototype says nothing about long-term retention, the economy, the cost of content or the load on
servers. Never cite its verdict as evidence for any of them, and say so in the evidence file beside
the verdict.
