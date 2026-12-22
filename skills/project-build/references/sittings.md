# The sittings, step by step

The conductor is the session the owner invoked the skill in. It runs set-up, starts Ground and
Close as workflow runs of fresh agents, leads Implement, and is the only session that asks the
owner anything. It writes no product code and no plan. The four scripts are
`assets/workflows/ground.js`, `assets/workflows/feature.js`, `assets/workflows/passes.js` (the
contradiction passes of a planning milestone, §2a) and `assets/workflows/close.js`, each with its
arguments and what it returns listed at its top. The Workflow tool takes a script by
path only from a folder the session may already read, and an installed skill's folder is usually
not one. So the first time a script is needed in a session, either copy the file, byte for byte, into a
folder the session may read and that is not part of the project's tree (its scratch folder), and
give that path, which is the route that has been tried; or read it and pass its text as the
script, unchanged. Either way the tool answers with a path, and later runs in the same session
give that path with new arguments. Never rewrite a script from memory, and never edit one
for a single project: what differs between projects goes in the arguments.

Four arguments are the same for every run of a build: `root`, the project's absolute path;
`branch`; `rules`, the project's own rules that an agent must keep, copied from its agent
instructions, with the whole-tree check command and the slow checks exactly as the build record
names them; and `trailer`, the attribution line this session ends its own commit messages with,
or an empty string.

## 1. Set-up

Done once per project, and its inspection repeated at the start of every run.

1. **Read** `<project>/AGENTS.md`, `<project>/docs/WORKFLOW.md`, `<project>/docs/CURRENT.md`, the
   roadmap, the current milestone, and `<project>/docs/evidence/runs/build.md` if it exists.
2. **Inspect, changing nothing:**
   - the branch, the remote, whether the tree is clean, and whether the branch is merged into the
     default branch (`references/order-and-parallel.md §2`);
   - the project's pipeline configuration: what a push and a pull request start;
   - the whole-tree check command and any slow checks, from the project's agent instructions;
   - whether a tracker is configured in `<project>/docs/.check_docs.toml`;
   - what the milestone's exit needs that no session can read
     (`references/needs-and-gates.md §5`), trying each;
   - what this session can do: whether it has the Workflow tool, whether it can start subagents,
     which model it is running on, and whether the plan's usage can be read.
3. **Ask once**, as numbered needs in the shape of `references/needs-and-gates.md §4`. A need
   that does not apply is left out and its number stays unused, so S6 is always the push:
   - S1: the milestone to build and what a run delivers (`references/budget.md §1`), with the
     checking, lean or thorough (§3a), recommending lean and saying in one line what each does,
     and the models: the strongest is this session's own, so an owner who wants a stronger one changes
     the session's model before answering; the faster one is the next tier below it, named as
     the Workflow tool's `model` option takes it;
   - S2: the budget of machine time (`references/budget.md §5`), the usage threshold
     (`references/budget.md §2`), and Ground's estimate in run tokens and minutes
     (`references/budget.md §3`), which a yes covers;
   - S3: one message per milestone, or a stop after Ground and after Close; recommend the
     first, unless the milestone rests on a question of the owner's that is still open;
   - S4: writing the method into the project (step 5 below), listing its four edits;
   - S5, only if a plan of the milestone already carries a claim: releasing the bootstrap's, or
     going on from somebody's work (step 6);
   - S6, kind outside: pushing, the pull request and the tracker's board
     (`references/needs-and-gates.md §6`); when the branch already has an open pull request
     (the bootstrap's, usually), S6 says so and what follows from it;
   - S7, kind access, only if something cannot be read.
   The message says that implementing uses workflow runs of several agents each, that Ground
   comes first at the estimate S2 gives (and runs again for the next milestone under "one message
   per milestone"), and that the token ceiling for the rest of the milestone is put to the owner
   after Ground, before any of Implement's or Close's tokens are spent.
4. **The branch.** Put the tree on the run's branch as `references/order-and-parallel.md §2`
   gives it, creating `build/M<n>` when the repository is on the default branch. No commit of a
   build is made on the default branch. When the owner answers S6 by merging the open pull
   request first, wait for their word that it is merged, then fetch, switch to the default
   branch, bring it up to date, and create `build/M<n>` from it; the build record's Branch line
   says what it was cut from.
5. **Write the method into the project**, on the yes to S4, as one commit, "build: how a
   milestone is built". On a no the build does not start: every agent of a run reads the
   project's own files, and the run records need the checker's exclusions; say that and stop.
   - Add `docs/evidence/runs/` to `citation_exclude` and to `allow_tbd_in` in
     `<project>/docs/.check_docs.toml` (keeping what `allow_tbd_in` already lists; if the key is
     absent, write it with the open-questions file's path and this folder), so that a reply recorded
     word for word cannot fail the checker.
   - Create `<project>/docs/evidence/runs/build.md` from `assets/templates/build-record.md`, with
     the replies recorded.
   - Append `assets/templates/workflow-section.md` to `<project>/docs/WORKFLOW.md` as its next
     free numbered section, correcting the section numbers it cites to the project's own
     headings if they differ.
   - Write the ADR from `assets/templates/method-adr.md`, status `accepted`, deciders the owner,
     with that section number under Related.
   - Add one line at the top of "How to work" in `<project>/AGENTS.md`: "A milestone built by a
     build run follows the workflow file's section on how a milestone is built (give its
     number). An agent started by a build run follows its brief: it claims nothing, ticks
     nothing, and runs the docs checker with `--fix` only where its brief says to." Keep the
     file under its 120 lines.
   - Run `python tools/check_docs.py --root . --fix` and commit what it regenerates.
6. **A claim that is already there.** If the first feature's plan is `in progress` with no
   ticked task and empty Tasks, it is the claim the bootstrap leaves: on the yes to S5, set it
   and the milestone back to `planned` in one commit, after the docs checker with `--fix`;
   Ground will fill that plan. A plan with ticked tasks is somebody's work: if its newest stamp
   is under 24 hours old, ask before touching it, in S5; otherwise keep it, leave it out of
   Ground's features, and build the feature from its first unticked task.

## 2. Ground

1. Create `<project>/docs/evidence/runs/M<n>.md` from `assets/templates/milestone-record.md`, with
   Next `ground`, unless a *change* already did (§4, item 6). Write the sitting's start line (the
   time from the clock, the head commit, the models) and commit it.
2. Run `assets/workflows/ground.js`. Besides the four common arguments: the milestone and its file;
   `features`, the features that are unticked and have no plan with a ticked task, each with the
   path its plan has or will have (`docs/plans/M<n>/M<n>-<nn>-<slug>.md`); `built`, naming the last
   milestone's run record and evidence file; `estimates`, the rates of `references/budget.md §3` or
   the last record's, as a sentence; `checking`, `lean` or `thorough` as the build record has it;
   `planning`, `true` for a planning milestone (§2a) and left out for any other; `rules`, which in a
   prototype milestone ends with the words of §3, item 9; `assumed`, only when running ahead of the
   owner (step 8 of the skill); `models`: `ground` and `reviewer`, both the strongest.
3. When it returns, read the plans yourself. You are the judge: a plan whose tasks you could not
   check from its Verify lines goes back through one more run of the script, with what you found
   in `redo` and only that plan's feature in `features`.
4. Write into the run record: the end line with the run's tokens, minutes and agents; how many
   problems the reviewers found (`findings`) and how many were judged mistaken
   (`corrected.rejected`); the needs, numbered, from `corrected.needs`, which is the whole list,
   leaving out one that asks for a prototype's verdict, since the close asks for it;
   the milestone's estimate and ceiling (`references/budget.md §4`) as a need of kind decision;
   "decided by agents, not yet seen by the owner"; "not confirmed". Add the open-questions rows
   (`references/needs-and-gates.md §1`). Set Next to `gate`. Run the docs checker with `--fix`
   and commit as "M<n>: grounded; needs N1 to N<k> for the owner".
5. If the script stopped, the plans stay `grounding`, the reason is the first need, and Next is
   `owner`. A stop at `review` (a reviewer did not answer) is not a need: run the script again,
   with "the plans at these paths were written in full by the grounding that just ran and were
   not all reviewed; change nothing in them unless you find it wrong" in `redo`. With an empty
   `redo` the grounding agent starts every plan again from the template, and the milestone pays
   for Ground twice.

## 2a. A planning milestone

A milestone is a planning milestone when its Notes carry the line `- **Planning milestone:** yes`.
Its features are documents. It has the same three sittings, with these differences, under lean and
thorough checking alike:

- **Ground** gets `planning: true`. Every task that writes a document comes back marked
  **Checked:** yes, whatever §3a says about marks being rare, and no reason per mark is owed.
- **Implement** stages every such task with role `write` and `check: true`: the document has a
  writer, and a different agent makes the buildable check. The feature's own check at its end is
  `python tools/check_docs.py --root .` with no errors. Under thorough checking too, the lead ticks
  these tasks on the checker's report and does not repeat the check. The contradiction passes are
  run as below.
- **`rules`**, in each of its feature runs and in the run of the passes, ends with this paragraph,
  word for word:

  > This is a planning milestone: the task is to decide. Where the plan and the documents leave
  > something open, choose, and mark the choice *recommended, not confirmed*, or `tune in play` for
  > a value that only play can settle. Return stopped only for scope, money, a licence or a pillar.
  > Where another rule of this brief sends any other open question to the owner, this paragraph
  > wins. A change to a rule of a frozen scope tier is written as an ADR with status proposed: leave
  > the frozen document as it is, write your document on the rule as it stands, and go on. The docs
  > checker then reports E004 for that ADR until the lead regenerates the index: count this as
  > expected and say so in notes.
  > A document's Verify is the buildable check, and the checker makes it. The writer, and an agent
  > that fixes the document, work it through once as a draft check and report it as that; it is not
  > the evidence for the tick. A checker or a reviewer does not report a choice for being marked so.

**The contradiction passes** are one task, which `assets/workflows/passes.js` runs: fresh readers
for every pass, and after each a fresh agent that fixes every item, wording included. Any other task
of the feature is staged as usual. Claim the feature and write the start and end lines as for a
feature run (§3).

- **The arguments.** The four common ones; `feature`, `plan`, `scratch` and `models` as in a feature
  run; `section`, the project's workflow file with the number of its section on the contradiction
  pass; `set`, the documents the task names, by path; `shared`, `false` in a game of size `small`
  and `true` in any other project; `maxAgents`, six for each pass still allowed when `shared` is
  true, otherwise two. `before` and `maxPasses` are left out of a first run: at most four passes.
- **When it returns**, write the counts of every pass so far into the plan's Verification log, in the
  line the project's workflow file gives, with its ending; run the docs checker with `--fix` and
  commit. Each item under a fix's `rows` is a need at the next gate. A pass the run stopped at as
  `fix <n>` is not written into the log. Compare each reader's `read` with `set`: a pass whose reader
  left a document out is not counted either, and when it was the last one the run is made again
  without it in `before`. The run's end line in the record names the stop, and any pass not counted.
- **`ended` is `nothing left`:** the line ends "Nothing left.", and the task is ticked on it.
- **`ended` is `left to the owner`:** the line ends "Left to the owner: <the items that change the
  build>"; every item is already fixed when you post the need. The feature is `blocked`, and its
  need, of kind decision, names each of those items, how it was fixed, and that no pass has read the
  fixes; it asks for *one more pass* or *go on*, and recommends one.
- **On *go on***, the owner's reply, quoted in the log, stands in for the check: the task is ticked on it.
- **On *one more pass***, run the script again with the counts so far in `before` and `maxPasses` one
  more than their number, and read `ended` the same way.
- **A run that stopped or died** is run again with `before` filled and the same `maxPasses`. The
  count goes by the body of this feature's last commit (`git log --grep "^M<n>-<nn>:"`) with a line
  "Contradiction passes:", or by the log where that holds more passes; with neither, no pass has
  been made. Where the line is newer than the run's start and has an ending, the passes have ended,
  unless the end line of the run that made it says that the run stopped at `fix <n>` or that its
  last pass is not counted. Leave out of `before` each pass that the end line of its own run names
  in either way; an earlier run's end line says nothing about a later pass with the same number.
  First commit, by path and with no counts, any edit a dead fixer left in the documents. A row that
  this feature's pass commits added to the open-questions file, and that has no need in the record,
  is a need at the next gate too. A stop with a question of the owner's, or a second stop in a row,
  is a need (§3, item 6).
- **The review** of the feature comes when the passes have ended, in a run of
  `assets/workflows/feature.js` with `stages` empty and `review` set. Its `focus` says that the passes
  ended as the log says, by their counts or on the owner's word, and that the plan's lines on them
  are met. When the review has something fixed, its second reading covers the fix, and no further
  pass is owed.
- **A passed ceiling** (`references/budget.md §4`) stops neither the passes, nor one the owner asked
  for, nor this review: the overrun goes under Findings.
- **A later change.** When a reopened or added task changes a document the passes covered, run
  the script again with the counts so far in `before` and `maxPasses` at four, or at one more than
  their number when four or more were made, before the close runs again, or, where no close follows,
  before Next is set to `done`; and add the counts to the log.

Neither answer needs a run of Ground. After either, the plan is `in progress` again until its review is
done and the feature is ticked. The close gets the line of the log in `notes`, for the evidence file.

Without the Workflow tool (§6) the same paragraph goes into each prompt or brief of Implement. With
subagents, take the prompts of the passes from the script; the briefs already hold what else differs.

## 3. Implement

For each feature, in the Order note's order:

1. **Before the first feature**, find in the run record the commit that recorded the owner's yes
   to the ceiling. Without it, stop: Next is still `gate`.
2. **Claim**: set the plan `in progress`, add the stamp under Sessions in the form the project's
   workflow file gives, and set the milestone `in progress` on its first claim. With a tracker,
   and only if the owner's answer to S6 says yes to its board writes, run the project's claim
   command first; without that yes, claim in the files only and say so in the record. Run the
   docs checker with `--fix` and commit, with what it regenerates, as "M<n>-<nn>: claimed". Note
   the commit: it is the feature's base.
3. **Build the run's arguments from the plan.** Besides the four common ones: `feature`, `plan`,
   and `scratch`, a folder you create outside the working tree, the same for every run.
   - `stages`: the stages of at most four of the plan's tasks, in order. Under lean checking a
     task not marked **Checked:** yes has `check: false`: its writer's own run of the Verify is
     its check. Its role is `write`, or `code` when it makes an earlier tests task's tests pass,
     so that it is told to leave the test files as they are. A marked task, and every task under
     thorough checking, is staged in full: a task the plan words as tests written first becomes
     two stages with the same `id` and task text, role `tests`, then role `tests-check`, both
     with `check: false`; a marked task that makes those tests pass gets role `code` and
     `check: true`; any other gets role `write` and `check: true`. A tests task and its code
     task are never split across two runs.
   - `testFiles`, an argument of the run beside `stages`, not a field of a stage: the paths of
     the test files, as the plan's tests task names them.
   - `models`: the faster model for `writer`, the strongest for `judge`.
   - `maxAgents`: six for each stage with `check: true`, one for each other stage, plus three
     when `review` is set (`references/budget.md §4`).
   - `review`, on the feature's last run only: `base`, the claim commit; `focus`, what the plan
     says a reviewer should look hardest at.
   - `files`, `wholeTree: false` and `checks` (the scoped check commands, as text), from the
     Order note, when the feature is one of a pair.
4. **Write the run's start line** into the record (feature, tasks, base commit, the time) and
   commit it. Then run `assets/workflows/feature.js`.
5. **When it returns**, for each entry of `results` with `passed: true`: under lean checking, tick
   the task on the check the run reports for it, the writer's `verification` or, for a marked task,
   its last checker's, and add that summary line to the plan's Verification log, dated, with who ran
   it ("run by the writer, not re-run"). An entry with no reported check is not ticked: it goes into
   the next run. Under thorough checking, run the task's Verify yourself first and log your own
   line, except in a planning milestone (§2a). A tests task, whose own check was that the tests
   fail, is ticked when its `tests-check` stage passed and the code task's Verify is green, in the
   run's report or, under thorough checking, in your own run. Add to Progress notes what the agents'
   notes say a later session needs, and under "decided by agents" in the record what they decided
   alone. Write the run's end line: run tokens, minutes, agents, send-backs, review findings
   (blocking, fixed, left). Run the docs checker with `--fix` and commit as "M<n>-<nn>: tasks T<a>
   to T<b> ticked on their evidence".
6. **A run that stopped** (`stoppedAt` is not null): write its reason as a need
   (`references/needs-and-gates.md §1`), set the plan `blocked` with the reason in Progress
   notes, run the docs checker with `--fix`, commit, and go on with the features that do not
   depend on it. Do not finish the task yourself. Two stops are not needs: "agent cap reached"
   (run the feature once more from the stage it stopped at; a second such stop is a need), and a
   stop at `review` with findings left, which is judged under step 8 first.
7. **Between runs**, apply the stop rules of `references/budget.md §4` and the clock of
   `references/budget.md §5`, and read "The owner's replies" in the record for anything answered
   meanwhile.
8. **After the feature's last run** and a review with nothing blocking left: under lean
   checking, run the feature's own tests once, the last line of its plan's Done when. Under
   thorough checking, and under lean for a first feature the Order note says the others run on,
   run the whole-tree check (for a pair, after both: `references/order-and-parallel.md §3`).
   Green: set the plan `done`, tick the feature in the milestone, run the docs checker with
   `--fix`, and commit with what it regenerates as "M<n>-<nn>: done; every task ticked on its
   evidence". Red: one more run of the feature with a single fixing task. Under thorough
   checking, push if the owner said yes to pushing; under lean nothing is pushed before the
   close. A reviewer's blocking finding that you judge mistaken is never
   overruled silently: it is recorded with your reason and listed for the owner under Findings;
   only a finding you judge right blocks the feature.
9. **A prototype's rival toys.** Which toy to keep is the owner's choice, and the build stops for
   it. When the feature that builds the toys is `done` and no other feature is ready to run, write
   one need of kind decision: how to open each toy, which one you recommend keeping, and why. Set
   Next to `owner`, send that need alone and end the turn. The reply sets Next back to `implement`;
   a plan that rests on another toy than the one chosen is corrected first
   (`references/needs-and-gates.md §3`). Only an owner who has said not to wait, at set-up or in a
   reply, gets the recommended toy without the stop, recorded as the default in
   `<project>/docs/OPEN-QUESTIONS.md`; choosing one message per milestone does not say that. The
   other toys stay playable. In a prototype milestone, `rules` in the Ground run and in every
   feature run ends with: "A rival toy may depart from the core rules, and that is not a finding.
   The feature that develops the kept toy corrects the core rules in the same commit."

When every feature is `done`, or `blocked` with its need written: set Next to `close` if all are
done (after a task for unrequested behaviour, to what §4, item 5 says); otherwise to `owner`, and
send the gate message. Close does not start with a feature not done unless the owner says so.

## 3a. Lean and thorough checking

The owner chooses one at set-up, in S1, and the build record holds it. Lean is the default and
the recommendation. Changing it later is a need of kind decision. Plans carry the kind they
were grounded under (which tasks are marked, what their last line runs), so the change takes
effect at the next milestone's Ground, or in this one after a Ground run with a `redo` text, if
the owner chooses to pay for it.

| | Lean | Thorough |
|---|---|---|
| A task | one writer, who runs its Verify | a writer, then a checker on the strongest model, up to two send-backs |
| A task marked **Checked:** yes (money, data loss, concurrency, security) | as under thorough | the same as any task |
| A contract other features build on | the tests that state it are a marked task by a different agent than the code, and get a checker; the code is unmarked | as any test-first pair |
| Test-first | only where tests are marked: for a contract, or for a marked task | wherever the plan words tests first |
| The tick | on the check the run reports; the log says who ran it | after the lead's own run of the Verify |
| A feature's diff | reviewed by an agent that wrote none of it | the same |
| At a feature's end | the feature's own tests, once, by the lead; the whole tree only after a first feature the others run on | the whole-tree check |
| The whole tree, the slow checks | once, at Close | after every feature, and at Close |
| Pushes, and the pipeline runs they start | one, after Close's whole-tree check is green | one a feature |

Marks are rare. Being built on by a later feature does not mark a task: in a first milestone
almost every task is, and the first lean Ground measured marked seven tasks of nine on that
reading. A plan with more than one task in three marked says why, mark by mark.

What lean gives up: a mistake in an unmarked task is found by the feature's review, by the
feature's own tests, or at Close, and no earlier; a tick means "its writer ran the check and
reported it green" until Close has run the whole tree. A whole-tree failure at Close reopens the
feature whose files it names. One reopen covers every feature that close names, however many, and
they are fixed in the Order note's order before the close runs again; only a second close that
still reopens is a need (§4). Say this in S1, in a sentence.
Lean checking has been measured on one small build (`references/budget.md §9`).

A project whose workflow file got its section from an earlier build, or whose owner changes the
checking, has files that describe the other kind. Set-up's inspection reads that section; where
it and the build record disagree, or the record names no checking, ask in S1. On the owner's
answer, in the commit that follows the one recording it: rewrite item 2 of that section from
`assets/templates/workflow-section.md`, keeping only the sentences of the chosen kind, as at any
set-up, write a new ADR from `assets/templates/method-adr.md`
that supersedes the earlier one, and note the change under "Changes since" in the build record.
Agents of a run read the project's files, so a run never starts while they say the other kind.

## 4. Close

1. Write the sitting's start line. Run `assets/workflows/close.js`. Besides the four common
   arguments: the milestone and its file; `base`, the first feature's claim commit; `evidence`,
   the path in the milestone's "Evidence of exit" field; `notes`, the record's "decided by
   agents", "not checked" and any finding overruled, and, when the project has a production plan,
   its milestone outline by path and section, for the roadmap review to read when it promotes a
   sketch; `readable`, from the build record;
   `models`: `close`, the strongest.
2. **Closed**: read the evidence file and the diff of the close's commits yourself. Under lean
   checking the close's whole-tree run is the first there has been, and the push that follows it the
   only one. Write the end line, the needs (the ADR lists of `references/needs-and-gates.md §2`, any
   milestone the close promoted, any external reading for the commit the close names, the merge, at
   the close of the last milestone of a scope tier whether to open the next scope tier
   (`references/needs-and-gates.md §1`), and one of kind scope for each behaviour the close lists as
   `unrequested`: built, but called for by no task and no design doc) and the prepared pull request
   text into the record. Push and open the pull request only on the yes recorded at set-up. A branch
   that already has an open pull request gets no second one: on that same yes, set its title and
   body to the prepared text, keeping below it whatever the body said before
   (`references/needs-and-gates.md §6`). Set Next to `owner`, or, after a recheck that leaves no
   need open, to `done`: what the owner has answered is not asked again, except a reading of code
   that has changed since, and the merge when the branch has commits made after it.
3. **Reopen**: for each item, untick the feature, set its plan back to `in progress` and add the
   task the close wrote, word for word (the one thing the lead writes under a plan's Tasks), in one
   commit made after the docs checker with `--fix`, which also sets Next to `implement`; then run it
   as a feature run with a review. One reopen takes every item the close returned, whatever their
   number. Then run the close again with `recheck`. A second reopen is not run: it is reported as a
   need, and Next is `owner`. When the owner wants the defect fixed again, the reply sets Next to
   `implement` and you do as for the first reopen; when the owner says to close without that, it
   sets Next to `close`, and the close runs again with the reply quoted in `rules`.
4. **Stopped**: its reason is the first need, and Next is `owner`; the reply that settles it sets
   Next back to `close`. A run that returns `stoppedAt: 'close'` is not
   that: the agent answered nothing, so the close died, and it is run again from the start
   (§5).
5. **Unrequested behaviour, once the owner has answered**: the close wrote a task for each answer.
   The commit of the reply sets Next to `implement`. Do as for a reopen: untick the feature and set
   its plan, and the milestone where it is `done`, back to `in progress`, add the task for the
   owner's answer word for word, and run it as a feature run with a review, before the next
   milestone's Implement. A task that took behaviour out changed code after the evidence was
   written, so run the close again with `recheck`, its `rules` saying that the roadmap review
   promotes no further milestone; a task that only wrote it into the design doc does not need one.
   When the task has run and no recheck is owed, set the milestone `done` again with the feature's
   tick. When the task has run, Next is `close` if a recheck is owed; otherwise `owner` while any
   need of the close, a verdict included, is unanswered, and `done` when none is. Until the answer,
   it stays as built, whatever the recommendation, and the next milestone's plans do not build on
   it.
6. **An exit that is the owner's verdict** (a prototype milestone: its exit reads "The owner's
   verdict on the question ..."). The verdict comes after the close, from people playing the build.
   - **The close.** `rules` ends with this paragraph, word for word:

     > This milestone's exit is the owner's verdict, which comes after this close. Report the
     > verdict and the pass line as "not checked", and list both in the evidence file as not
     > checked yet. Set the milestone done when its features are ticked and the playtest pack
     > opens. In the roadmap review promote nothing before the verdict; a roadmap with no later
     > milestone is not a finding. Under needs, ask for the verdict as kind external reading.

     Without the Workflow tool the Close brief already says this; a Close prompt ends with the
     paragraph. When the verdict is already recorded, a recheck leaves this paragraph out. Its
     `rules` say instead that the verdict stands as the evidence file gives it under "Verdict", that
     the heading is kept, that the verdict is not asked for again, that the roadmap review promotes
     nothing, since the reply to the verdict did, and that a roadmap with no later milestone is not a
     finding; Next then moves as for any other milestone.
   - **The need.** The verdict is a need of kind external reading, never covered by "accept all".
     Unlike other external readings it holds the build: its meanwhile is "nothing; the build stops
     here", and it blocks the next milestone, where there is one. Its recommendation is *continue*
     if the pass line is reached; otherwise the owner's own judgement decides. The need also lists
     the gaps held in the milestone's Notes, which the owner answers with the verdict. Send the
     close's needs and stop, whatever the gate style. Next stays `owner` until the verdict is
     recorded, even when every other need is answered.
   - **The reply.** One commit records it in the run record, writes the verdict into the milestone's
     evidence file under the heading "Verdict", with what was seen, deletes its row in
     `<project>/docs/OPEN-QUESTIONS.md` where there is one, carries out what the verdict asks, and
     sets Next to `implement` while a task of item 5 is still to run; otherwise to `close` while a
     recheck is owed, to `owner` while any other need of the close is unanswered, and to `done` when
     none is. Run the docs checker with `--fix` before it. A verdict another session has already
     written into the evidence file counts: do whatever of this is still missing.
   - **What it asks** is in the project's workflow file, in its section on the prototype and its
     verdict.
     - *Continue* needs no ADR: the next milestone may start. Promote the next sketch, which the
       close held back, where there is one and its goal lets you write a real exit, reading the
       production plan's milestone outline if the project has one; as after any close, the
       promotion is a need of kind scope at the next gate. Where no milestone follows, ask the
       owner in the same message whether to grow the project and to which size, and stop. Growing
       is set-up work, with an ADR, and not this build's: add no milestone.
     - *Change* adds a new prototype milestone, `planned`, with the next free ID and next in the
       roadmap's order. Its first feature corrects the documents the verdict made wrong. Take its
       question, pass line and features from the owner's reply. What the reply does not say,
       propose: create the new milestone's run record with Next `owner` and one need of kind scope
       that gives the proposal, send it, and do not run Ground before the answer, which sets Next to
       `ground`. Where a planning milestone waits, add a new row that blocks it.
     - *Stop* drops the remaining milestones, with an ADR.

## 5. Resuming

A session that invokes the skill and finds a run record acts on its Next line. When the record
shows a start line with no end line, a sitting died:

- the owner's asking to continue the build is the say-so the kit's 24-hour rule asks for before
  taking over a claim of that run; say in one line that you are taking it over, and add your
  stamp under the plan's Sessions;
- compare the plan with the feature's commits (`git log --oneline --grep "^M<n>-<nn>:"`): for
  each task that has commits and no tick, run its Verify; tick what passes; a task that fails, or
  was left half written, goes into the next run with what you found said in its task text;
- a Ground that died leaves plans at `grounding`: run it again, with "earlier plans may stand
  half written; finish them" in `redo`;
- a Close that died before its commit is run again from the start.

Write a line in the record saying what was found and what was redone.

## 6. Without the Workflow tool

Say which case applies at set-up, in S1.

- **Subagents but no workflows.** Run the same stages one at a time as separate subagents, with
  the prompts the scripts give (read them from the script files), the faster model for writers
  where the subagent call lets you name one. No pairs. Add up each subagent's reported tokens as
  the run tokens, and say in the record that the measure differs.
- **Neither.** The build is not automated here. Write the three briefs from
  `assets/templates/briefs.md` into the run record, filled in, for the owner to open as sessions
  by hand, and say so. Never implement the milestone yourself in the session that grounded it,
  and never close it in the session that implemented it.
