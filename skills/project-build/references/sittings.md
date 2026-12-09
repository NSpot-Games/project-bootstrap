# The sittings, step by step

The conductor is the session the owner invoked the skill in. It runs set-up, starts Ground and
Close as workflow runs of fresh agents, leads Implement, and is the only session that asks the
owner anything. It writes no product code and no plan. The three scripts are
`assets/workflows/ground.js`, `assets/workflows/feature.js` and `assets/workflows/close.js`, each
with its arguments and what it returns listed at its top. The Workflow tool takes a script by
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

1. Create `<project>/docs/evidence/runs/M<n>.md` from `assets/templates/milestone-record.md`.
   Write the sitting's start line (the time from the clock, the head commit, the models) and
   commit it.
2. Run `assets/workflows/ground.js`. Besides the four common arguments: the milestone and its
   file; `features`, the features that are unticked and have no plan with a ticked task, each
   with the path its plan has or will have (`docs/plans/M<n>/M<n>-<nn>-<slug>.md`); `built`,
   naming the last milestone's run record and evidence file; `estimates`, the rates of
   `references/budget.md §3` or the last record's, as a sentence; `checking`, `lean` or
   `thorough` as the build record has it; `assumed`, only when running ahead of the owner
   (step 8 of the skill); `models`: `ground` and `reviewer`, both the
   strongest.
3. When it returns, read the plans yourself. You are the judge: a plan whose tasks you could not
   check from its Verify lines goes back through one more run of the script, with what you found
   in `redo` and only that plan's feature in `features`.
4. Write into the run record: the end line with the run's tokens, minutes and agents; how many
   problems the reviewers found (`findings`) and how many were judged mistaken
   (`corrected.rejected`); the needs, numbered, from `corrected.needs`, which is the whole list;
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
5. **When it returns**, for each entry of `results` with `passed: true`: under lean checking,
   tick the task on the check the run reports for it, the writer's `verification` or, for a
   marked task, its last checker's, and add that summary line to the plan's Verification log,
   dated, with who ran it ("run by the writer, not re-run"). An entry with no reported check is
   not ticked: it goes into the next run. Under thorough checking, run the task's Verify
   yourself first and log your own line. A tests task, whose own check was that the tests fail,
   is ticked when its `tests-check` stage passed and the code task's Verify is green, in the
   run's report or, under thorough checking, in your own run. Add to Progress notes what the agents'
   notes say a later session needs, and under "decided by agents" in the record what they
   decided alone. Write the run's end line: run tokens, minutes, agents, send-backs, review
   findings (blocking, fixed, left). Run the docs checker with `--fix` and commit as "M<n>-<nn>:
   tasks T<a> to T<b> ticked on their evidence".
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

When every feature is `done`, or `blocked` with its need written: set Next to `close` if all are
done; otherwise to `owner`, and send the gate message. Close does not start with a feature not
done unless the owner says so.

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
Lean checking has not been measured (`references/budget.md §7`).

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
   agents", "not checked" and any finding overruled; `readable`, from the build record;
   `models`: `close`, the strongest.
2. **Closed**: read the evidence file and the diff of the close's commits yourself. Under lean
   checking the close's whole-tree run is the first there has been, and the push that follows it
   the only one. Write the end
   line, the needs (the ADR lists of `references/needs-and-gates.md §2`, any milestone the close
   promoted, any external reading for the commit the close names, the merge, and one of kind
   scope for each behaviour the close lists as `unrequested`: built, but called for by no task
   and no design doc) and the prepared pull request text into the record. Push and open the
   pull request only on the yes recorded at set-up. A branch that already has an open pull
   request gets no second one: on that same yes, set its title and body to the prepared text,
   keeping below it whatever the body said before (`references/needs-and-gates.md §6`). Set
   Next to `owner`.
3. **Reopen**: for each item, untick the feature and set its plan back to `in progress` in one
   commit made after the docs checker with `--fix`; add the task the close wrote, word for word
   (the one thing the lead writes under a plan's Tasks); and run it as a feature run with a
   review. One reopen takes every item the close returned, whatever their number. Then run the
   close again with `recheck`. A second reopen is not run: it is reported as a need.
4. **Stopped**: its reason is the first need. A run that returns `stoppedAt: 'close'` is not
   that: the agent answered nothing, so the close died, and it is run again from the start
   (§5).
5. **Unrequested behaviour, once the owner has answered**: the close wrote a task for each
   answer. Do as for a reopen: untick the feature and set its plan back to `in progress`, add the
   task for the owner's answer word for word, and run it as a feature run with a review, before
   the next milestone's Implement. A task that took behaviour out changed code after the
   evidence was written, so run the close again with `recheck`; a task that only wrote it into
   the design doc does not need one. Until the answer, it stays as built, whatever the
   recommendation, and the next milestone's plans do not build on it.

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
