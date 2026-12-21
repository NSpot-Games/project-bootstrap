# The prototype

A short playable build that answers one question before months of detail rest on the answer. It is
M0 of a larger game, or the whole project at `prototype` size; the rules are the same. When a
playable prototype already has the owner's verdict, `references/profiles/game/planning.md §9` says
what M0 is instead.

An owner who has decided that building waits for a complete design keeps that rule: the prototype is
a design experiment, and the product's own code still starts after the freeze.

## 1. One question

- Take the question from the riskiest assumption in the vision notes, when there is one that play
  can test. Otherwise it is: "Is the core action fun without art or goals?"
- Write a pass line before anything is built. Propose this one (guess); the owner sets it: five
  people who have not read the documents play for ten minutes, and three ask to play again.
- The question is M0's goal and the pass line stands in its exit, in
  `<project>/docs/milestones/M0.md`. At `prototype` size both are also in
  `<project>/docs/design/<product>-design.md`.
- Anything that does not help answer the question is left out.

## 2. The days

Two to five days of building; the playtest comes after them. When the time runs short, cut what is
being built, never the playtest pack. M0 has three to five features, built one after another:

| Feature | Suggested day |
|---|---|
| Two or three rival toys: different answers to the question, each playable for a minute | 1 |
| The kept toy, with feel: response, timing, feedback on every action | 2 |
| One goal and a five-minute loop | 3 |
| The playtest pack (§4) | after the loop |

The owner tries the toys and chooses the one to keep. When the owner has not answered, keep the one
that shows the question best, record that default in `<project>/docs/OPEN-QUESTIONS.md`, and leave
the others playable.

- **Technology:** whatever is quickest to run and show, usually a browser. Use the game's final
  engine only when feel, physics or looks are the question. The choice binds the prototype only.
- **Assets:** placeholder or free. No credits are spent before the verdict. Each free asset gets its
  row in `<project>/docs/design/asset-register.csv` on the day it enters the repository.

## 3. Where it lives

- The prototype is in `<project>/prototypes/<question>/`, outside the product's source. `<question>`
  is a short name for the question, in the project's naming convention.
- In `<project>/docs/.check_docs.toml`, add `prototypes` to `exclude`: free asset packs carry
  Markdown of their own. The linter then reads nothing there, so rules and decisions stay in
  `<project>/docs/`.
- It is planned feature work, not a spike. A spike is part of one plan's brainstorm, its result goes
  into that plan or an ADR, and its code is never committed to `main`. A prototype has a milestone,
  features, plans and evidence, and its code is committed.
- Its code is throwaway. Product code never imports from it. A part enters the product only when a
  review approves that part by name, and it is then moved into the product's source by a planned
  feature. Its rules and data may be kept.

## 4. The playtest and the verdict

**The pack** is M0's last feature: a build, a link or a file that opens without a developer; the
question; the pass line; and a sheet with a line for each player: what they tried first, where they
got stuck, when they stopped, whether they asked to play again.

**The close.** M0's exit is the owner's verdict, and people play only after the close. So the close
records the verdict as not given yet and promotes no sketch. M0 is always built with a stop after
its close, whatever the owner chose for later milestones. Exits in two parts, one a machine checks
and one the owner judges, start with the first milestone that builds the `slice` tier.

**The playtest.** Players get the build and no explanation. An agent that plays the prototype can
report defects; it never judges whether the game is fun.

**The verdict** is the owner's. When the pass line is not reached, or too few people could play, the
owner's own judgement decides. Write it into M0's evidence file under `<project>/docs/evidence/`,
under the heading "Verdict", with what was seen. From `small` up, also delete its row in the open
questions (`references/profiles/game/planning.md §5`). Then act on it:

- *Continue*: the first planning milestone may be grounded, and the roadmap review promotes the next
  sketch. At `prototype` size the owner first chooses the size to grow to
  (`references/profiles/game/planning.md §1`).
- *Change*: add a new prototype milestone with the next free ID, placed next in the roadmap, and make
  the milestone that follows depend on it. Its first feature corrects the documents the verdict made
  wrong. It ends in a verdict under these same rules. From `small` up, a new row in the open
  questions names it and blocks the same planning milestone.
- *Stop*: set the remaining milestones to `dropped`, with an ADR that says why. A dropped sketch
  keeps its goal, and its line for an undecided exit is deleted.

No large amount of content is planned before *continue*. The first planning milestone is `planned`
from the bootstrap on, and is not grounded until then.

## 5. What it cannot answer

A prototype says nothing about long-term retention, the economy, the cost of content or the load on
servers. Never cite its verdict as evidence for any of them. State this in the evidence file, beside
the verdict.
