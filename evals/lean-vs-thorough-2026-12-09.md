# Lean against thorough on one milestone (2026-12-09)

The first build under lean checking, beside a thorough build of the same milestone. Both built
M0 of the kit's example project, Fieldnote, from byte-identical copies of the generated fixture
(three features, one exit criterion), with project-build's three workflow scripts, the same
rules, estimates and whole-tree command, and no remote. The conducting session was the lead in
both and answered every gate with the recommendation, on the owner's instruction; the ADRs
therefore stayed proposed in both.

## What it changed in the kit (2.21.1)

The first lean Ground, on 2.21.0, marked **seven tasks of nine** for a second agent's check. The
rule marked "a contract other features build on", the plan reviewers were told to report every
such task left unmarked, and in a first milestone nearly every task is one: the grounding agent
left two unmarked and the reviewers put both back. Lean would have run as thorough with two doc
tasks unchecked. That Ground cost 0.96M run tokens and 38 minutes and was set aside.

2.21.1 narrows the mark to money, data loss, concurrency and security. A contract other
features build on is pinned instead: the tests that state it are a marked task by a different
agent than the code, and the code is unmarked. Reviewers now report a mark that should not be
there, and a plan with more than one task in three marked gives its reasons. Re-grounded from a
fresh copy, lean marked **one task of seven**.

## The figures

| | Lean | Thorough |
|---|---|---|
| Models | planner, checkers, reviewers, Close on Fable 5.2; writers on Opus 5.5 | every agent on Opus 5.5, as the owner asked mid-run |
| Ground | 0.92M, 36 min, 6 agents | 0.78M, 24 min, 6 agents |
| Plans | 7 tasks, 1 marked, 1 test-first pair | 9 tasks, all checked, 3 test-first pairs |
| Ground's estimate for Implement and Close | 2.35M | 3.75M |
| Feature 1 (run tokens, minutes, agents) | 0.31M, 5, 3 | 0.72M, 12, 7 |
| Feature 2 | 0.55M, 15, 5 | 0.68M, 7, 7 |
| Feature 3 | 0.56M, 14, 5 | 0.88M, 9, 9 |
| Implement in all | 1.42M, 34 min, 13 agents | 2.29M, 28 min, 23 agents |
| Implement divided by its tasks, reviews included | 0.20M | 0.25M |
| Implement, claim to done on the clock | 35 min | 31 min |
| Send-backs | 0 | 0 |
| Review findings: blocking, fixed, left | 1, 1, 0 | 1, 1, 0 |
| Close | 0.21M, 14 min | 0.18M, 9 min |
| Close: reopened, doc fixes, unrequested | 0, 1, 0 | 0, 2, 1 |
| Whole milestone | **2.55M, 84 min, 20 agents** | **3.24M, 61 min, 30 agents** |
| Exit criterion, run by the lead on the final tree | 16 passed, linter 0 errors | 7 passed, linter 0 errors |
| Pushes it would have made with a remote | 1, after Close | 3, one a feature |

Features are in the order each arm built them (lean: tags, loader, index; thorough: loader,
tags, index). Minutes are the runs' own; the lead's bookkeeping between runs is in the clock
row.

## What it shows

- **Lean cost 62% of thorough in Implement** (1.42M against 2.29M) and 79% over the whole
  milestone, with 13 agents against 23. Ground and Close cost about the same under both, so the
  saving is in Implement alone.
- **Nothing lean skipped came back at Close.** Lean's Close ran the first whole-tree check there
  had been since the first feature, found it green, reopened nothing and fixed one sentence in a
  plan. The question the budget reference left open, whether the close's first whole-tree run
  costs more than the per-task checks saved, has one answer now: here it cost nothing.
- **The six task checkers thorough paid for sent nothing back.** Each passed its task with no
  problem listed. One of them did tell the lead something real: a plan had its doc task write
  "the owner accepted" while the ADR stayed proposed. The lead did not act on it, and the
  thorough Close made the same two corrections later. In both arms the one blocking finding came
  from the review of the feature's diff, which both kinds keep, and was fixed inside the run.
- **The tests' checker is the stage that changed the work, in both arms.** All four that ran
  (three in thorough, the one lean kept for its marked task) rewrote the tests they checked.
  Lean's ran the tests against 18 wrong implementations, found 6 passing, and tightened them
  until 3 passed. It left one of the three to the lead, a build that drops an undated note from
  its place, because the plan fixed the number of tests; the lead added no test, so that case is
  unpinned in the lean tree.
- **Lean's tasks without that checker have no such evidence.** Its tags and loader tests were
  written by the writer of the code and checked by nobody but the feature's reviewer, who named
  wrong implementations they still pass (a tab as whitespace, a doubled hyphen, README in
  another letter case) as non-blocking. Thorough's tests' checkers closed gaps of that kind.
- **Lean's estimates were high enough.** Implement used 1.42M against the 2.05M Ground
  estimated from the table's rates (0.2M an unmarked task, 0.15M a review, 0.6M the one pair):
  features used 57%, 100% and 58% of their estimates and at most half of a ceiling. The 0.2M
  rate for a writer alone was not measured apart from the review that shares its run.

## What it does not show

- **One run an arm.** No spread, and each arm had its own Ground, so the plans differ: 7 tasks
  against 9, different ADRs, a different feature order. The per-task row is the fairer
  comparison, and it is still one reading.
- **The models differ.** The thorough arm ran wholly on Opus 5.5 at the owner's word; lean kept
  Fable 5.2 for planning, checking, review and Close. Token and minute differences are therefore
  not lean against thorough alone. Agent counts, send-backs and what each Close found do not
  depend on that.
- **No remote.** Lean's largest claimed saving, one pipeline run a milestone in place of one a
  feature, was not exercised: nothing was pushed in either arm.
- **A small, easy milestone.** Three features of pure functions with a golden example. Nothing
  here touched money, stored data, concurrency or security, so no task carried the narrowed
  mark for its own sake, and a mistake in an unmarked task had little room to hide.
- **The gate was answered by a stand-in.** That is what produced the "owner accepted" wording
  against a proposed ADR in the thorough arm; a real owner's answers would not have. It also
  shows a gap in the lead's part: a checker that passes a task can still leave the lead a note,
  and nothing in the procedure makes the lead read it before ticking.

## Where the runs are

Under the git-ignored runs folder of `evals/`, in a folder named for this comparison: one
repository an arm, each with its run record, plans, exit evidence and full history, and the
first lean Ground kept beside them.
