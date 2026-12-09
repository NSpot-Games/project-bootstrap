---
name: project-build
description: Use when a project that already has its docs-as-contract set-up (milestones and plans under docs/, a workflow file) is to be built — "build this project", "build the next milestone", "run M1", "continue the build" — a milestone at a time, with multi-agent workflow runs. Not for a raw idea, for setting a repository's docs up, or for one small fix.
license: MIT
compatibility: Built for Claude Code with the Workflow tool; without it the same stages run as subagents, or by hand (references/sittings.md §6). Requires Python 3.11+ for the project's tools/check_docs.py
metadata:
  author: NSpotGames
  version: "2.19.0"
---

# Project build

Builds a bootstrapped project one milestone at a time. A milestone is three sittings in separate
contexts, so that nobody marks their own work: **Ground** (a fresh agent writes every feature's
plan, other agents review the plans), **Implement** (this session leads workflow runs in which
other agents write, check and review; it writes no product code) and **Close** (a fresh agent
that implemented nothing checks the milestone against its exit). The owner is asked once per
milestone, in numbered needs with a recommendation each, and everything a later session must
know is committed to the repository in a run record. Follow the steps in order.

Every file this skill names lives inside its own directory: the sittings step by step in
`references/sittings.md`, the owner's part in `references/needs-and-gates.md`, order and parallel
work in `references/order-and-parallel.md`, tokens and time in `references/budget.md`, the file
shapes in `assets/templates/`, the three workflow scripts in `assets/workflows/`. Paths written
`<project>/...` are in the project being built. Nothing this skill writes into a project cites a
file of the skill: those paths resolve only where the skill is installed.

Invoking this skill is the owner's yes to workflow runs for building this project. It is not a
yes to their cost: Ground's estimate is stated at set-up and covered by that reply, and the
milestone's token ceiling is put to the owner after Ground (step 5), before any of Implement's or
Close's tokens are spent.

## 1. Where the build stands

Read `<project>/docs/CURRENT.md`, the current milestone, and `<project>/docs/evidence/runs/` if
it exists. Then say, in the first message, which of these applies:

- **A run record exists** for a milestone (with several, take the highest-numbered). Act on its
  **Next** line: `ground` → step 4, `gate` or `owner` → step 5, `implement` → step 6, `close` →
  step 7, `done` → the next `planned` milestone: repeat set-up's inspection, then step 4. A start
  line with no end line is a sitting that died: `references/sittings.md §5`.
- **The build record exists and the current milestone has no record**: set-up is done. Ask
  nothing again; repeat only its inspection and go to step 4.
- **No record at all, and the current milestone is `planned`**, or `in progress`: set-up,
  step 3. A claim or ticked work already there is handled as `references/sittings.md §1` says in
  its step 6.
- **Not a git repository**: say so and stop; every stage of a build commits.
- **The current milestone is a `sketch`**: only a roadmap review promotes it, and that is the
  owner's. Say so and stop.
- **No milestone files** (a lite project): the build needs the standard tier. Say so and stop:
  promoting is one feature of the project's own (milestone files made from the roadmap's
  checkboxes, then the docs checker with `--fix`), and the owner's to ask for.
- **Not a project of this kit** (no `<project>/docs/WORKFLOW.md`, no milestones): say so; offer
  project-bootstrap when it is installed. Build nothing.

## 2. Say what a run delivers

In the same first message, before any question: one milestone a run; that the one milestone
measured end to end (four features, 21 tasks) took about three and a half hours of machine time
and nearly six with its owner's answers, and that this skill does a little more per feature, so
expect more; that this milestone's own estimate comes with its plans, after Ground; a whole
project only when the project is one milestone; and how many milestones the roadmap still holds.
The figures and their limits are in `references/budget.md §1`. Never promise a project in a
sitting.

## 3. Set-up, once

`references/sittings.md §1`. In outline: inspect the branch, the remote, the pipeline
configuration, the check commands, the tracker, what the milestone's exit needs that no session
can read, and what this session can do. Then ask everything in **one message**, as needs `S1`
onward, each with a recommendation: the milestone and the models; the budget of machine time;
how often to stop; writing the method into the project; releasing the bootstrap's claim, if
there is one; pushing and the pull request; access to what cannot be read. Record the replies in
`<project>/docs/evidence/runs/build.md` (`assets/templates/build-record.md`).

On the owner's yes, write the method into the project in one commit: a numbered section appended
to `<project>/docs/WORKFLOW.md` (`assets/templates/workflow-section.md`), one ADR
(`assets/templates/method-adr.md`), one line in `<project>/AGENTS.md`, and the run records'
folder added to the docs checker's exclusions. From then on the project's own files say how it is
built, and every agent of a run reads them.

**If this session cannot run workflows**, say so in `S1` and follow `references/sittings.md §6`.

## 4. Ground

`references/sittings.md §2`. Create the milestone's run record
(`assets/templates/milestone-record.md`), write the start line, and run
`assets/workflows/ground.js`: one agent on the strongest model, at high effort, writes every
plan, an Order note (`references/order-and-parallel.md §1`) and a ceiling for each feature
(`references/budget.md §3`); a reviewer per plan and one across them check the plans; a third
agent corrects them and sets them `planned`. The reviewers also report what a plan builds beyond
its milestone: a task no exit criterion and no design-doc sentence calls for, something the
repository already provides, a dependency without its reason, a part with one use. Read the plans
yourself when it returns. Write its needs, numbered, into the record, with what agents decided
alone, and set Next to `gate`.

Ground plans the features the milestone lists. It proposes ADRs and edits no design doc: a hole
in the design becomes a need and the first task of the feature that depends on it.

## 5. The gate

One message, in the order `references/needs-and-gates.md §4` gives: **Needs from you** first,
numbered, each with its kind, the question in plain words, the recommendation and what happens
meanwhile; then what was done; then findings; then what a yes starts and what it may cost. Among
the needs after Ground: the milestone's estimate and its ceiling in run tokens, with its minutes;
a need of kind decision, which "accept all" covers and without whose answer Implement does not
start; said to be a guard and not a bill (`references/budget.md §2`).

The list ends with the line saying exactly what "accept all" covers
(`references/needs-and-gates.md §2`). A need of kind access, money or outside is never covered
by it and never has a default that proceeds: it is answered by its number or it waits.

Record the reply word for word before doing anything else (`references/needs-and-gates.md §3`).
The commit that records it is what moves Next: from `gate`, to `implement`.

## 6. Implement

`references/sittings.md §3`. You lead and judge. For each feature, in the Order note's order:

1. Claim it, as the project's workflow file says; note the claim commit as the feature's base.
2. Build the run's arguments from the plan and run `assets/workflows/feature.js`, at most four
   tasks a run. Test-first tasks become three stages by three agents: the tests, their checker,
   the code. Every other task is a writer and a checker. The feature's last run ends with a
   review of its whole diff by an agent that wrote none of it.
3. When a run returns, re-run each passed task's check yourself, tick it, write its summary line
   into the plan's Verification log, and write the run's tokens, minutes, agents, send-backs and
   review findings into the record. Commit.
4. Apply the stop rules after every run (`references/budget.md §4`, and the clock of
   `references/budget.md §5`): the feature's ceiling, the agent cap, the clock, a task still
   failing its check after two send-backs, a stage that stopped, a proposed ADR marked blocking.
   A stopped feature is `blocked`, its reason is a need, and the features that do not depend on
   it go on.
5. After the last run: the whole-tree check, then the plan `done` and the feature ticked. Push
   only when that check is green and the owner has said yes to pushing.

Two features run side by side only where the Order note names the pair, and then as
`references/order-and-parallel.md §3` says. The first feature runs with nothing beside it when
the others run on what it sets up.

## 7. Close

`references/sittings.md §4`. Run `assets/workflows/close.js`: one fresh agent on the strongest
model runs the whole-tree check and the slow checks, reads the milestone's diff against the
design docs, checks each exit criterion, writes the evidence file, runs the roadmap review, and
lists every `proposed` ADR in two groups. A false sentence in a document it corrects; a defect
in code reopens the feature, which goes back through step 6 once, and the close runs again.
Behaviour the diff adds that no task and no design doc calls for is neither: the close lists it,
and the owner says whether it is kept and written into the design, or taken out.

Then write the close's needs into the record: the ADRs, any milestone the close promoted, any
behaviour nobody asked for, any reading no session could make, for the one commit the close
names, and the merge. Open the pull request only on the yes recorded at set-up, or update the
one the branch already has (`references/needs-and-gates.md §6`); otherwise give the branch and
the prepared text. Set Next to `owner`.

## 8. The next milestone

With **one message per milestone** chosen at set-up, do not send the close's needs alone. Run
step 4 for the next milestone first, with the close's recommended answers handed to Ground as
assumed, then send one message: the close's needs, then the next plans' needs, saying which
plans rest on which recommendation. Do not run ahead when the roadmap review proposes to
re-order or split the next milestone, when an ADR marked blocking is still proposed, when the
next milestone is a `sketch`, or when the time budget is spent: send the close's needs and stop.

With **a stop after Ground and after Close**, send the close's needs and wait.

A milestone is best led by a session of its own: when the owner has answered the close, suggest
that they open a new session and say "continue the build". The record carries everything.

## 9. What this skill never does

- Write product code, a test or a plan in the conductor's own hand. Others write; it judges.
- Let one context do two of ground, implement and close for the same milestone.
- Tick a box whose check it has not run itself, or let any other agent tick one.
- Accept an ADR, or change a milestone's features, without the owner's word.
- Push, open a pull request, write to a tracker's board, or spend money or credits, without a
  yes that names that need by its number.
- Sign in anywhere, use a token it finds, or work around a refusal.
- Start a feature whose plan rests on an answer the owner has since given differently, before
  Ground has corrected that plan (`references/needs-and-gates.md §3`).

## Conduct

- Plain words. A need is written for someone who has not read the plans: what is being decided,
  what each answer changes, what the recommendation is and why.
- One message at a gate, needs first. Nothing is asked between gates that a default can carry.
- Every time is read from the clock with a command; every token figure is a run's reported
  figure. Neither is estimated after the fact.
- Where a step rests on nothing measured (`references/budget.md §7`), say so when it matters.

## Red flags

- "I'll just fix this one line myself, it's faster" — the lead writing product code.
- "The check passed for the agent, so I ticked it" — a tick without the lead's own run.
- "Accept all, so I pushed" — a reply read as a yes to something that leaves the repository.
- "The CI is surely green" — an external reading nobody made.
- "The reviewer's finding is wrong, moving on" — an overruling that is not recorded.

Each means: stop, and return to the step it belongs to (6, 6, 5, 5 and 6).

## Common mistakes

| Mistake | Fix |
|---|---|
| Promising the whole project in a few hours | Step 2: one milestone a run, with the measured figures |
| Asking set-up's questions one message at a time | Step 3: one message, numbered, a recommendation each |
| A feature's whole plan in one run, the ceiling checked at its end | Step 6: at most four tasks a run, the stop rules after each |
| A "Done when" line that waits on a page no session can read | Step 4: it is a need of kind external reading; work goes on |
| Running two features side by side because they look independent | Step 6: only a pair the Order note names |
| The close fixing a failing test itself | Step 7: a defect in code reopens the feature |
| The close deleting code no plan asked for, or documenting it as if designed | Step 7: it is a need of kind scope; the owner keeps it or takes it out |
| A reply recorded as a summary ("the owner agreed") | Step 5: word for word, with what it was read to mean |
| Citing a file of this skill in the project's workflow file or ADR | The templates carry the text; a project doc never cites the kit |
