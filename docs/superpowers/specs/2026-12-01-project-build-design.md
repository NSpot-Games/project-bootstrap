# project-build: design of the kit's third skill

The design as agreed with the owner on 2026-12-01, after a review by three independent readers
(evidence, conflicts with the kit, a cold start). "The
reference build" is the one project built this way so far: one day; a first milestone taken
through all three sittings (4 features, 21 tasks); a second grounded and just over half
implemented (4 of 7 features). Every number comes from its repository, its sessions' transcripts
and its workflow runs. Section 11 lists what the review changed.

## 1. What it is

`project-build` builds a bootstrapped project one milestone at a time. Each milestone is three
sittings in separate contexts, so that nobody marks their own work. **Ground**: a fresh agent on
the strongest model, at high effort, reads the milestone, the design docs and what is already
built, and writes every feature's plan in full, with an order note, a token ceiling and a
numbered list of what it needs from the owner; other agents then review the plans. **Implement**:
the session the owner is talking to leads and judges; it writes no product code; it runs
workflows in which the faster model writes, and different agents write the tests, check them,
write the code and review the feature's diff. **Close**: a fresh agent that implemented nothing
runs the slow checks, reads the diff against the design docs, writes the exit evidence and the
roadmap review. Everything a later sitting must know is committed to the repository in a run
record, so no answer is carried between sessions by hand, and any session can pick the build up
from the record.

The chain becomes *idea-to-design → project-bootstrap → project-build*.

## 2. What "2 to 6 hours" can honestly mean

**One milestone per run. A whole project only when the project is one milestone.**

| Measured in the reference build | Value |
|---|---|
| First milestone (4 features, 21 tasks): ground, implement, close | about 30 min, 2 h 43 min, 10 min: 3 h 23 min of machine time |
| The same milestone, from the bootstrap's end to the owner's last answer | 5 h 45 min, of which 2 h 17 min was idle, waiting for the owner |
| Second milestone (7 features, 31 tasks): ground | about 27 min, then 75 min waiting for the owner's yes |
| Its implementation so far | 72 min for 4 features and 18 tasks |
| Longest wait | 2 h 07 min, for the owner to read a CI pipeline no session could open |

The one milestone taken through all three sittings (four features, 21 tasks) took 3 h 23 min of
machine time and 5 h 45 min with the owner answering, in a build that stopped at every boundary,
and with its set-up feature written by the lead outside any workflow, which this skill does not
do. Nothing shorter has been measured, and no milestone of seven features has finished. One
milestone and just over half of a second took more than a working day. The skill says this at
the start of a run, with the number of milestones left, and promises a milestone, not a project.

Limits, stated in the skill: one milestone has completed all three sittings; no milestone whose
features wait on the owner's judgement (content, taste) has been run; the mechanics of
sections 4 to 7 that differ from the reference build are marked "not yet measured"; and the bound
the skill cannot control is the plan's usage allowance, of which the reference build took no
reading of its own.

## 3. What it automates, and what stays the owner's

**Automated:** choosing the next sitting from the run record; running Ground, the plan review,
the feature runs and Close with the model and effort named in each call; claiming, checking,
ticking on evidence and committing; recording every answer, every measured token and minute;
preparing the pull request's text.

**The owner's, asked every time:** accepting an ADR; changing a milestone's features; the token
ceiling and the time budget; judgements of law and taste; merging.

**The owner's, and never covered by "accept all" or by a default** (each must be answered by its
number): anything that spends money or credits; access; anything that leaves the repository.
That includes pushing and opening the pull request: set-up reads the project's pipeline
configuration, says in one need what a push and a pull request start (jobs, deploys, metered
minutes), and nothing is pushed before that yes. With no yes, or no remote, the build stays in
local commits and the report gives the branch and the prepared text. No workflow agent may use a
tool that spends, sends, posts or publishes, or push.

**Things no session can see** (a CI result, a deployed address, a document behind a sign-in) are
found at set-up. The skill tries only anonymous requests and command-line tools the owner has
already signed in; it never signs in, never drives the owner's browser, never works around a
refusal, and a secret is never written into the record. Where it cannot read, the need asks the
owner to sign the tool in themselves, with "on the owner's word, with the run's number" as the
fallback. Readings are asked without stopping work, and the one that closes the milestone names
the exact commit it is for.

## 4. Sittings, and how answers travel

**Where sittings run** (choice 2 below). Recommended: all three are driven from the one session
the owner talks to, the conductor. Ground and Close are each a workflow run of fresh agents, which
is where a model and an effort can actually be set, and where tokens are counted the same way for
every sitting; the conductor leads Implement. This is the arrangement that needs no hand-over:
the owner's consent to workflows lives in the session they spoke in, a started session cannot
raise its own model or effort, and reports between sessions arrive cut to their first lines. The
reference build instead ran each sitting as a separate app session; that stays possible, since
the build is re-entrant, but the owner then starts each session and invokes the skill in it. Not
yet measured: Ground and Close as workflow agents. A milestone is best given a conductor session
of its own, because a session's context is summarised as it grows.

**The record.** `<project>/docs/evidence/runs/build.md` holds what set-up settled, so a fresh
session can read it: models, gate mode, budgets and the clock's start, the remote, what was
granted, the owner's yes to workflows, in their words. `<project>/docs/evidence/runs/M<n>.md`,
one per milestone, holds: a **Next** line from a closed list (`ground`, `gate`, `implement`,
`close`, `owner`, `done`); a start line and an end line for every sitting and every workflow run
(what, base commit, run, model, effort, UTC time read from the clock); the numbered needs; an
append-only list of the owner's replies; "decided by agents, not yet seen by the owner"; "not
checked, and why"; and per feature the run tokens, minutes, agents, send-backs and review
findings. Set-up adds that folder to the docs checker's exclusions in the project's own
configuration, so a verbatim reply cannot turn the checker red.

**Needs.** Each has a number, a kind (decision, ADR, scope, source, external reading, access,
money, outside), the question in plain words, the recommendation, what happens meanwhile, and
what it blocks. A need that is an open question is also a row in the project's open-questions
file, which stays the one home the kit gives them. The list ends with one line saying what
"accept all" covers. Every close lists every `proposed` ADR by number in two groups: this
milestone's, which "accept all" covers, and older ones, which wait for a word of their own. A
reply is recorded verbatim, with what it was read to mean and the commit that recorded it; only
that commit moves Next from `gate` to `implement`, and Implement stops if it cannot find it.

**Gates** (choice 3 below). Recommended: one message per milestone. Close follows Implement
without a stop; then the next milestone's Ground runs on the close's recommended answers, and the
owner receives the close's needs and the next plans' needs together. Ground does not run ahead
when the roadmap review proposes to re-order or split the next milestone, or when an ADR marked
blocking is still proposed; a plan that rests on an unanswered need says so and is redone if the
owner decides otherwise. Not yet measured. The alternative is the reference build's: a stop
after Ground and a stop after Close.

**A sitting that dies.** The lead commits a start line before each run, and ticks each task when
its stage returns, so the plan always matches the commits. A session that finds a start line with
no end line resumes: the owner's invoking the skill is the say-so the kit's 24-hour rule asks
for; the new lead adds its stamp, compares the plan with the feature's commits, re-runs the
checks of anything unticked, and goes on. A feature stopped by a stop rule or held at an owner
gate is set `blocked` with its reason; features that do not depend on it go on; Close does not
start with a feature not done unless the owner says so.

## 5. What runs in parallel

Ground writes an **Order** note into the milestone's Notes: the first feature, which runs with
nothing beside it when the rest run on what it sets up; which later features may run side by
side, and from which task to which ("M2-03 T1 to T3 beside M2-04; T4 after it"); each
one's files; the task that writes each shared file first; and, for a pair, the checks scoped to
each feature's files beside the whole-tree command. Implement pairs features only where the note
does, never more than two. One branch for the run (`build/M<n>` named for its first milestone, or
the branch the project's workflow names; a later run continues on it while its pull request is
unmerged, and starts from the default branch once it is), one working tree, one linear history.
Each agent commits its own task with `git add` and `git commit` on named paths only; only the
lead ticks, writes the plans' logs, regenerates the indexes and pushes, and it pushes only when
the whole-tree check is green, so a test-first commit that is red by design never reaches the
remote alone. A failure in files outside a feature's list counts toward no stop rule. A feature
of a pair is `done` only after the whole-tree check that follows the pair.

By estimate from the runs' durations: of eight features built, one feature's two runs each
overlapped a neighbour's and saved about eleven minutes; whole-tree checks failed on the
neighbour's files twice. Pairing is worth little; the note names
a pair only when the files are disjoint.

## 6. The workflows

Three scripts ship with the skill and are driven by arguments.

**The feature run** covers at most four tasks; a larger feature is several runs, with the lead's
check between them. Stages, each a different agent:

1. where the plan says test-first: **tests** → **tests' checker** (works each expected value by
   hand, runs the tests against a throwaway and a deliberately wrong implementation kept outside
   the working tree, corrects the tests) → **code** (the test files must come out unchanged);
2. otherwise, per task: **writer**, who commits → **checker**, who reads that commit and re-runs
   the task's check; a problem goes back to a fixer as a new commit, at most twice;
3. after a feature's last run, **review** of its whole diff by an agent that wrote none of it:
   blocking problems only, each with file, line, why and how to show it failing; a blocking
   finding goes to a fixer and back to the reviewer once.

Writers and fixers run on the faster model; the checkers and the reviewer, who judge, on the
strongest. Every stage returns `done`, `sent back` or `stopped`; an agent that meets one of the
plan's stop conditions, or anything that is the owner's, returns `stopped` with the line quoted,
and the run ends there. The lead re-runs each check before it ticks. The first feature runs this
way too, alone: the lead writes no product code.

This script joins the reference build's two (writer and checker with send-backs from its first
milestone; test stages, own commits and a diff review from its second); the join is not yet
measured. What was measured: the tests' checker corrected the tests in both features where it
ran; the per-task checker sent four tasks back; one diff review in five found a blocking defect,
and none of the four that ran inside a workflow did.

**The ground run**: one agent writes all the plans (one mind, because the reference build's real
finds were across features: a contract that could not start its second cycle) → one reviewer per
plan and one across them, read-only → a fixer. Ground also does the kit's brainstorm: it writes
ADRs as `proposed`; it does not edit design docs: a hole in the design becomes a need with a
recommendation and the first task of the feature that depends on it. In the reference build the
plans were reviewed by a stronger read inside the grounding session, which found defects both
times; the review as a workflow replaces that and is not yet measured.

**The close run**: one agent. It may correct a sentence in a document. A failing slow check or a
defect in code reopens the feature (unticked, a new task, back to the lead for a feature run),
once; after that it is reported. It sets the milestone `done` only with every feature ticked and
the evidence file written where the milestone says.

## 7. Bounding tokens and time

- **One measure.** Run tokens: the subagent tokens each workflow run reports when it ends. They
  leave out the conductor and cache reads; counted at face value with cache reads, the workflow
  agents of the reference build's first milestone used about fifteen times their run tokens,
  about eighteen with the lead and about twenty-two for the three sittings; how much of that
  drains the allowance is not known. Where the harness shows the plan's usage, the conductor records it
  at each sitting's start and end and stops at a boundary past a threshold the owner sets.
- **Estimates.** First milestone: 0.4M run tokens a task for writer and checker (measured 0.23M
  to 0.63M), 0.3M a task for test-first features (measured 0.11M to 0.24M with every agent on the
  faster model; raised because the judges here are on the strongest). Later milestones: the
  project's own figures from the last record. A feature's ceiling is twice its estimate.
- **Stop rules.** Checked after every run, so at most four tasks late: a feature whose runs pass
  its ceiling does not get its next run. Each run also has a cap on its number of agents. A check
  that fails three times, a task sent back twice, a `stopped` stage, and a proposed ADR marked
  blocking each stop the feature. No ceiling was reached in the reference build; this guard has
  never fired.
- **Time.** The owner gives a budget of machine time at set-up (default six hours); waiting for
  the owner is logged and not counted. Ground writes minutes beside each ceiling (first
  milestone: eleven minutes a task for writer and checker, five for test-first, as measured). The
  lead reads the clock with a command at every boundary and stops there when the next feature
  does not fit.
- **Carried forward.** Tokens and minutes per feature go into the record, where the next Ground
  reads them. In the reference build the first milestone's figure never reached the second
  milestone's grounding.

## 8. Fit with the kit

- **Where it can start.** A standard or full project whose current milestone is `planned`; or `in
  progress` with a run record; or `in progress` with only the claim project-bootstrap makes when
  it ends, which set-up shows and asks once to release. A lite project is first promoted by
  project-bootstrap. A `sketch` milestone goes to the owner.
- **What it writes into the project, once, on the owner's yes at set-up:** a numbered section at
  the end of the project's workflow file (planning belongs to Ground; the lead ticks; a feature is
  `done` after the whole-tree check; Close is per milestone; one branch for the run; which of the
  kit's per-feature rules it replaces for a built milestone); one ADR; one line in the project's
  agent instructions saying that an agent started by a build run follows its brief and claims,
  ticks and regenerates nothing; and the checker exclusion of section 4.
- **Formats untouched.** Plans, milestones, stamps and statuses stay as the checker parses them.
  The ceiling is a line under the plan's "Stop and ask if", which both plan shapes have. A plan
  is `grounding` until its review, then `planned`. A file that does not exist yet is named in
  prose until its task creates it.
- **Tracker.** Ground claims nothing on the board; the lead claims as it starts a feature; the
  pull request's text closes every feature's issue; board writes fall under the set-up need for
  pushing. Not yet measured.
- **Without the Workflow tool.** The same stages run one at a time as subagents, with no pairs.
  With neither, the skill writes the three briefs for the owner to open by hand and says the
  build is not automated there.
- **project-bootstrap** gains one line in the message that ends generation, offering
  project-build, and a clause in its first-session step: on a yes it ends without the claim.
- **Features that wait on the owner's judgement** are marked in the Order note and run one at a
  time after the others, stopping at each gate. This rests on no run.

## 9. The package

`skills/project-build/`: `SKILL.md`; `references/` (sittings; needs and gates; order and parallel
work; budget and the measurements); `assets/templates/` (the two records, the workflow section,
its ADR, the three briefs for the by-hand fallback); `assets/workflows/` (ground, feature, close).
In the kit: version 2.13.0 in all five places; the skill named in the overview, the readme, the
agent rules and both manifests; the checker configuration and the test that lists the skills; a
no-placeholder test for the new skill and a test that the scripts are well formed; a spec under
`docs/superpowers/specs/`; a release write-up; a routing scenario for the evals. Nothing that
names the reference project, its host or its sessions goes into the public repository.

## 10. The owner's choices

Put to the owner on 2026-12-01, each with a recommendation; all four were taken as recommended.

1. **Name:** `project-build`. Not taken: `milestone-build`, `build-run`.
2. **Where sittings run:** all from the session the owner talks to, Ground and Close as workflow
   agents with their model and effort set in the call. Not taken: a separate app session per
   sitting, started and briefed by the owner each time, as the reference build did; it stays
   possible, since the build is re-entrant.
3. **Gates:** one message per milestone, the next Ground running on the close's recommended
   answers (not yet measured). Not taken as the default: a stop after Ground and a stop after
   Close, as measured; it is the other setting.
4. **Evals:** the routing scenario ships unrun, and the paid run is owed: `route-build` with the
   two existing routing scenarios, since a third description changes the choice.

## 11. What the review changed

- The times: the first draft double-counted one wait, gave the second grounding as 80 minutes
  (it was 27), and promised a ten-feature project in one run. Corrected in section 2.
- The ceiling could not stop anything, because a feature was one run. Runs are now four tasks.
- The first draft had the conductor start sessions and open pull requests on its own. Neither
  survives: sittings run from the conductor, and pushing and the pull request are a numbered yes.
- "Accept all" could have covered money. It cannot now.
- Run-ahead grounding stacked branches on unmerged pull requests. One branch per run removes it.
- Added: what an agent does at a stop condition; recovery of a dead sitting; the state
  project-bootstrap actually leaves; no remote; no Workflow tool; the tracker; the project's own
  agent instructions; which model judges.

## 12. What the second review and a trial run changed

After the skill was written, four more readers went through it (a cold reader with the skill
alone, the kit's rules, evidence and privacy, the scripts as code), and the Ground script was run
on a throwaway copy of the kit's invented example project. Where this section and an earlier one
disagree, this one and the skill's own files hold.

- The Workflow tool takes a script by path only from a folder the session may read, which an
  installed skill's folder is not: a script is passed as text the first time in a session.
- A reviewer that did not answer was read as a clean review, in two scripts. Now it stops the run.
- The record's Next line had one way out of a wait; it now has all of them, and only the commit
  that records the owner's reply moves it.
- Ground is spent before the ceiling exists: its estimate is put to the owner at set-up, and the
  ceiling covers Implement and Close.
- Estimates: 0.4M run tokens a task for a writer and a checker; 0.6M for a test-first pair of
  tasks; a row for Close; the agent cap is the most a run can use (six a checked stage, one for
  each other, three for a review), so it stops only a run gone wrong.
- A feature of four tasks or fewer is still one run, its ceiling read when it has finished.
- An owner's answer that differs from a recommendation sends that one plan back through Ground;
  an approved spend reaches an agent as the owner's yes quoted in the run's rules.
- A milestone the close promotes, and any re-order, is a need of kind scope.
- The examples no longer follow the reference project's own gates, features or pipeline.
