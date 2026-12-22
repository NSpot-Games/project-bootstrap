# Budget: what a run delivers, and what bounds it

The numbers here come from the reference build: the one project built this way so far, in one
day, with a first milestone taken through all three sittings (4 features, 21 tasks) and a second
grounded and just over half implemented (4 of 7 features, 18 of 31 tasks). They are a starting
point. A project's own run records replace them from its second milestone on.

## 1. What a run delivers

One milestone. A whole project only when the project is one milestone.

| Measured | Value |
|---|---|
| First milestone: Ground, Implement, Close | about 33 min, 2 h 43 min, about 8 min: 3 h 23 min of machine time |
| The same, from the first sitting's start to the owner's last answer | 5 h 45 min, of which 2 h 17 min was idle, waiting for the owner |
| Second milestone: Ground | about 27 min for 7 plans, then 75 min waiting for the owner's yes |
| Its implementation, as far as measured | 72 min for 4 features and 18 tasks |
| Longest single wait | 2 h 07 min, for the owner to read a CI result no session could open |

The one milestone taken through all three sittings (four features, 21 tasks) took 3 h 23 min of
machine time and 5 h 45 min with the owner answering, in a build that stopped at every sitting's
end. Its lead wrote the set-up feature (seven of its eight tasks, in about seven minutes) outside
any workflow; this skill runs that feature as a workflow, so the same milestone takes longer
here, and the rates of §3 are the estimate. Nothing shorter has been measured, and no milestone of
seven features has finished: the second stood at 27 min of grounding and 72 min of implementing
with 13 of its 31 tasks still to build. One milestone and just over half of a second took more
than a working day. Say this at the start of a run, with the number of milestones the roadmap
still holds; the milestone's own estimate comes with its plans, after Ground.

## 2. Run tokens

One measure is used everywhere: **run tokens**, the subagent tokens a workflow run reports when it
ends, summed per feature and per sitting. It leaves out the conductor's own tokens and cache
reads. Counted at face value with cache reads, the workflow agents of the reference build's first
milestone used about fifteen times their run tokens; with the lead session's own tokens the
figure was about eighteen, and about twenty-two for the milestone's three sittings together. How
much of that drains a plan's allowance is not known. So a ceiling in run tokens guards against
runaway work. It is not a bill, and the owner is told so in the same sentence as the ceiling.

Where the harness shows the plan's usage, the conductor records the reading at each sitting's
start and end, and stops at the next boundary once a reading passes the threshold the owner set
at set-up (default 70% of any limit; a guess). Where it shows none, the build record says "usage
not readable" and the owner is told that the allowance is theirs to watch. The reference build
took no such reading.

## 3. Estimates and ceilings

Until the project has a run record of its own:

| What | Run tokens | Minutes |
|---|---|---|
| A task by a writer and a checker, one after the other | 0.4M a task (measured 0.23M to 0.63M by run; 0.36M over 13 tasks) | 11 a task (147 minutes of runs over 13 tasks) |
| A test-first pair of plan tasks, the tests and the code that passes them: tests, their checker, code, the code's checker | 0.6M a pair (measured 0.11M to 0.24M a task on a lighter script: no checker after the code, a tests' checker in two features of four, every agent on the faster model; raised for the checkers this script adds) | 10 a pair (78 minutes of runs over 18 tasks on that lighter script; not raised, so expect more) |
| Under lean checking, a task by its writer alone | 0.2M a task (not measured apart from the review that shares its run; in the one lean build, §9, three features estimated at this rate used 57%, 100% and 58% of their estimates) | 6 a task (that build: 34 minutes of runs over 7 tasks, reviews included) |
| The review of a feature's diff | 0.15M a feature (one reading of 0.14M) | 5 (not measured) |
| A contradiction pass with its fixer (`references/sittings.md §2a`) | 0.9M a pass shared by four readers and a merger, 0.3M a pass with one reader (guesses: nothing has measured one) | 25 a pass (guess) |
| Ground, with its review | 0.3M a plan (0.94M for three plans in the trial of §8; 0.92M and 0.78M in the builds of §9) | 15 a plan (that trial: 47 minutes for three plans; as sessions without the review workflow, 33 minutes for 4 plans and 27 for 7) |
| Close | 0.3M a milestone (0.21M and 0.18M in the builds of §9, on a milestone of three small features; before them a guess: the one close ran as a session and reported no run tokens; the trial of §8, which closed nothing, used 0.15M) | 10 |

A feature's estimate is its tasks at those rates plus its review. Under lean checking an
unmarked task takes the lean row, and a task marked **Checked:** yes the first row or the second
(`references/sittings.md §3a`); under thorough checking no task takes the lean row. The
contradiction passes are estimated at two, so that the ceiling holds the four allowed. Its **ceiling is twice its
estimate**: a margin, not a measurement (the costliest run measured, 0.63M a task, was 1.6 times
the 0.4M rate). From the second milestone on, Ground takes each rate from the last run record as
the median, over its runs, of a run's tokens divided by its tasks, separately for runs of
test-first tasks and for the rest, and keeps the factor of two. In the reference build four
features used 50% to 66% of ceilings its own grounding had guessed, and one feature of the first
milestone used more per task than that guess allowed for. Against the ceilings defined here the
features measured would have stayed under their ceiling, the largest using a little over half,
so the gate gives the estimate beside the ceiling.

## 4. Stop rules

- **The ceiling.** The lead adds up run tokens after every run. A run covers at most four tasks, so
  the check is at most four tasks late, and a feature of four tasks or fewer is one run whose
  ceiling is read only when it has finished: four of the reference build's eight features were that
  small, and what bounds such a feature while it runs is the agent cap. A feature with tasks still
  to run whose runs have passed its ceiling gets no further run: it is set `blocked` and reported;
  the contradiction passes of a planning milestone are the exception (`references/sittings.md §2a`).
  A feature that finishes over its ceiling is not blocked: the overrun goes under Findings and to
  the owner at the next gate.
- **The agent cap.** Each run is given a cap on its agents: six for each stage that has a checker
  (a writer, a checker, two send-backs each with its check), one for each other stage, and three
  when the run ends with a review (the review, its fixer, the second review). A shared contradiction
  pass is five readers and a fixer, so its four passes take up to 24 agents; unshared, one reader and
  a fixer, up to eight. The cap is the most the script can use, so it stops only a run that has gone wrong. The reference build's runs had no
  cap; its heaviest used 14 agents for three tasks.
- **A task still failing its check after two send-backs**, **a stage that returns stopped**, and
  **a proposed ADR marked blocking** each stop the feature.
- **A milestone's ceiling** is the sum of its features' ceilings plus Close's estimate. Ground's
  estimate is stated at set-up, because Ground has run by the time of the gate. The owner accepts
  the ceiling at the gate, with the estimate beside it.

No ceiling was reached in the reference build, whose runs had no agent cap and no four-task
limit. None of these guards has fired; the first time one does, record what happened in the run
record's findings.

## 5. Time

The owner gives a budget of **machine time** at set-up (default six hours). Time spent waiting for
the owner is logged and not counted. Every time written anywhere is read from the clock with a
command at that moment (`date -u +%Y-%m-%dT%H:%MZ`); a workflow script cannot read the clock, and a
session that does not run the command is guessing. The build record holds the budget and the
minutes used so far. At every feature boundary the lead compares the minutes left with the next
feature's estimate, and stops at the boundary when it does not fit, with the report every stop
gets.

## 6. Carried forward

After every run the lead writes into the milestone's run record: the run's tasks, its run tokens,
minutes, agents and send-backs; and per feature the total against the ceiling and what the review
found (blocking, fixed, left). Close adds its own. The next Ground is handed that record and
estimates from it. In the reference build the first milestone's figures existed and never
reached the second milestone's grounding, which is why its ceilings were guesses.

## 7. Not yet measured

Say so wherever one of these decides something:

- Ground and Close run as workflow agents (the reference build ran each as a session of its own),
  and at high effort (its sessions ran at a lower one), beyond the trial of §8 and the two small
  builds of §9;
- the plan review as a workflow (there, a stronger read inside the grounding session), beyond
  that trial;
- the feature run as shipped, which joins a writer-and-checker loop from the first milestone with
  the test stages and diff review of the second, beyond that trial and the builds of §9;
- a set-up feature run as a workflow (there, the lead wrote it alone in a few minutes, and a
  review followed);
- the four-task run, the agent cap and the usage threshold, none of which the reference build
  had;
- lean checking beyond the one small build of §9: no lean build has had a remote, so the saving
  in pipeline runs is unmeasured; none has had a task marked for money, data, concurrency or
  security; and none has had a close whose first whole-tree run failed;
- one message per milestone, with the next Ground run on the close's recommended answers;
- any milestone whose features wait on the owner's judgement;
- a planning milestone, whose tasks are all checked documents, its contradiction passes, and a milestone whose exit is the
  owner's verdict;
- a project with a tracker, and a project with no remote.

## 8. One trial of the scripts

Before release the scripts were each run once on a throwaway copy of the kit's own invented
example project (a three-feature first milestone, no code yet): Ground with every agent on the
strongest model, the feature run with its writers on a faster one. It is a trial of the scripts,
not of a build: no lead ticked anything and no milestone was closed. The Ground trial ran the
script as it stood before its last corrections (the check of its arguments, the stop when a
reviewer does not answer); those paths are covered by the kit's tests against stub agents, not
by a run.

| Run | Agents | Run tokens | Minutes | What came of it |
|---|---|---|---|---|
| Ground, three plans | 6 | 0.94M | 47 | three plans of three tasks each; the reviewers found 26 problems in them, which the corrector fixed or answered; seven needs, among them an exit criterion that could not be met as the example stood |
| One feature: a written task, a test-first pair, the review | 7 | 0.72M | 18 | no send-back; the tests' checker ran the tests against 34 deliberately wrong implementations and tightened them; the code passed; the review left nothing blocking and six remarks |
| Close, against the milestone with one feature of three built | 1 | 0.15M | 8 | it did not close: it reported the two unbuilt features as reopened, wrote no evidence file, left the milestone's status alone, and corrected two sentences in a design doc that the built code showed to be false |

Against §3, that feature's estimate was 1.15M and 26 minutes, and its ceiling 2.3M: it used 62%
of the estimate. Three runs are not a basis for changing the rates.

## 9. One lean build and one thorough build

One milestone of the kit's example project, three features, built twice from identical copies
on 2026-12-09, once under each kind (`evals/lean-vs-thorough-2026-12-09.md` has the table and
the limits). One run a kind, each with its own Ground, and the thorough build ran every agent on
the faster model while lean kept the strongest for planning, checking, review and Close: read
the figures as one reading, not a rate.

| | Lean | Thorough |
|---|---|---|
| Ground | 0.92M, 36 minutes: 7 tasks, 1 marked | 0.78M, 24 minutes: 9 tasks, all checked |
| Implement | 1.42M, 34 minutes, 13 agents, against 2.05M estimated | 2.29M, 28 minutes, 23 agents, against 3.45M estimated |
| Close | 0.21M, 14 minutes; nothing reopened | 0.18M, 9 minutes; nothing reopened |
| The milestone | 2.55M | 3.24M |

Neither build had a send-back: thorough's six task checkers passed every task. The stage that
changed the work was the tests' checker, which rewrote the tests in all four places it ran. Each had one blocking finding, from the review of a feature's
diff, fixed inside its run. Lean's close ran the first whole-tree check since the first feature
and found it green. Before the mark was narrowed (`references/sittings.md §3a`), the same lean
Ground marked seven tasks of nine and estimated 3.05M for Implement where the narrowed rule
estimated 2.05M.
