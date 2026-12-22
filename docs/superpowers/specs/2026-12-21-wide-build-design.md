# The wide build: design

**Status:** awaiting the owner's approval. Written 2026-12-21. Ships second, after the game profile
(`docs/superpowers/specs/2026-12-21-game-profile-design.md`) and after the trial of §11, as 2.23.0
marked experimental.

Marks: **(owner)** is what the owner said or chose; **(call)** is a choice made while writing this;
**(guess)** is a number nothing has measured.

## 1. What the owner asked for, and why

A mode of project-build that spends more tokens and builds a large part of an application quickly,
with many agents, in 5 to 8 hours **(owner)**. It is for any planned project, not only games. The
owner is not at the keyboard for most of it.

Today a build runs features one at a time, at most two side by side ("never three"), in one working
tree. Raising the numbers inside those rules does not make it wide: agents sharing one folder
already failed checks on each other's half-finished files.

## 2. The promise

**One large slice, merged, tagged and running, plus a list of what is not done.** Never "an
application".

| For 5 to 8 hours | Planning figure **(guess)** |
|---|---|
| Features ("lanes") | 12 to 20, from two to four milestones of one phase |
| Tasks | 40 to 80 |
| Run tokens | 15M to 30M |
| Counted with cached reads | perhaps 15 times that; the share of a subscription is not known |

The arithmetic, from the rates in `references/budget.md §3`: a four-task lane is 0.95M (four
writers at 0.2M and a review at 0.15M). Fifteen lanes are 14M; foundations 2M; merges 2M; wave
reviews and play passes 1.5M; fixes 3M; closes 1M: about 24M. Grounding is spent before the run and
is not in it. Lane count depends on width: four lanes at once for two waves is the bottom of the
range or below it, and six at once for three waves is the top.

The nearest published run built a 3D website, not a game, from an empty repository in about eight
hours: 161 agents, at most six at once, 15 streams, 17.2M tokens, no merge conflict; and its
review loop spent about 10M of those without settling
([Very Good Ventures, 2026-12-01](https://verygood.ventures/blog/building-with-an-agent-fleet/),
its makers' own account). Agent count is not what limits such a run. Independent lanes, a fast
check and one merge queue are.

## 3. Goals, non-goals, and what would make it a failure

**Goals:** a build branch that is green at every merge commit and every tag (a test-first commit
inside a lane is red by design and does not count); no lane able to damage another; a run that
can stop at any wave with something usable; every token and minute recorded.

**Non-goals:** replacing the lean build, which stays the default; writing plans during the run;
work whose judge is a person (feel, art, copy) or that spends credits; running unattended past a
stop rule; prototypes, which the normal build serves better.

**A failure even if built as written:** green checks on a product that does not work when used; a
branch nobody can maintain; an allowance drained with nothing merged; loosened rules leaking into
normal builds.

## 4. Approaches considered

| | Approach | Trade-off | Outcome |
|---|---|---|---|
| A | A separate mode: short waves of independent lanes, a worktree each, one integrator | New script, new rules, a trial first | **Chosen (owner)** |
| B | Raise the limits of today's mode | Quickest, but one shared folder, no merge queue, no coverage check | Not taken |
| C | A swarm of dozens or hundreds with planners under planners | Real successes had a complete outside test suite as judge and far more money; a new product has none, and one PC cannot run that width | Not taken |

Inside A, one long script for the whole run was rejected: the workflow tool resumes only the
longest unchanged run of calls, and parallel lanes finish in no fixed order, so a restart could
repeat finished work. Waves are separate runs, and git and the record are the memory.

## 5. Before it may start

The skill checks these and, if one fails, names it and offers the lean build:

1. The owner has said yes twice. **At set-up**, to the scope: which milestones the run covers, at
   most four, with the exits and features of any that must be promoted from `sketch`, and Ground's
   estimate. **After Ground**, to the Lanes note, the ceiling in run tokens and the hours, each by
   its number, with every need of the plans answered. Only the second starts the run. Promoting
   more than the current and next milestone is an exception to the rolling wave; it is written into
   the project's workflow section, ADR and roadmap principles, and removed when the run ends.
2. A **Lanes** note exists (§6).
3. One command builds and tests everything in under five minutes, with no person and no screen.
4. For a product someone uses: a scripted journey or play-through, and a screenshot list. If
   missing, building them is part of the foundations.
5. For a game: the prototype's verdict is `continue` and the open scope tier is frozen. Where the
   owner has recorded that building does not wait for the prototype, only lanes a machine can check
   (rules, servers, tools, simulators), and no content.
6. No lane waits on taste, credits or an unanswered question. Art is approved or a placeholder.
7. Permissions the agents need are granted, the disk holds a working copy per lane, and one
   worktree has been created, built and tested, with its minutes noted.
8. No earlier wide run on this project is still waiting for its repair milestone to close (§9).

## 6. Who owns what: the Lanes note

Ground runs once per milestone, in order, each run reading the plans before it. Then one more agent
writes a single Lanes note over all the plans, and a reviewer checks it. It lives in the run's own
record, `<project>/docs/evidence/runs/wide-<n>.md`, and each milestone's Notes point to it:

- **Foundations:** the features that run first and alone: shared interfaces and data formats, the
  layout, the harness, the one command.
- **Lanes by wave:** each later feature, its wave, and its paths. In one wave no two lanes share a
  path and none depends on another. A feature that depends on a lane goes in a later wave.
- **Shared files** (package lists, registries, the main scene): every line Ground can foresee is put
  in during foundations. For one it missed, the lane edits its own copy in a separate commit and
  names it under a fixed heading in its notes; the integrator settles conflicts in the listed
  shared files and nowhere else.
- **Coverage:** every exit criterion of the milestones, with the lane that meets it. A criterion
  with no lane is a finding: work nobody owned is a known way such runs fail.

## 7. The run

| Stage | Minutes **(guess)** | What happens |
|---|---|---|
| Foundations | 60 | Feature runs in the main tree, one at a time, as today; the contracts' tests are written and checked by different agents. Whole tree green. Tag. |
| Trial lane | 30 | One lane goes all the way through merging. Its figures replace the guesses; the lead sets the width. |
| Waves, two or three | 75 each | §8 |
| Finish | 60 | `wide.js` with no lanes: whole tree, slow checks, the scripted journey, screenshots against the list, performance on this machine; one fix round and a review of it |
| Close | 30 | `close.js`, once per finished milestone, in order |

That is 5 h 30 min with two waves and 6 h 45 min with three. After the foundations the lead posts
a short progress message and goes on without waiting.

**If Finish still fails** after its fix round, the last good wave tag is what is delivered, the
defects are listed as not done, and no milestone they touch is closed.

**Closing milestones that were built together.** Waves are ordered so milestones finish in order.
Only a milestone whose every feature is done is closed; the others stay `in progress`, their blocked
features listed as needs. `close.js` reads the branch's whole diff, so each close is told in its
rules which other milestones that diff holds, that work their plans call for is not `unrequested`,
and that only the last close may promote a sketch. A reopen is run only if the time left allows it;
otherwise it is a need.

**Width.** Start at four lanes at once and go to six only if the trial lane's checks did not wait
on the machine **(call)**. More is allowed only on measured figures. An editor that takes one
writer at a time is one lane.

**Models.** As today: the strongest for contracts, checks, reviews and merging; the faster one for
writers.

**Where the extra tokens go:** checked contract tests, a review of every lane's diff, a review
across each wave, and an agent that uses the product. Not a checker per task: in the one comparison
made, those sent nothing back.

**Ultracode** is the owner's setting. The mode neither needs it nor changes with it; its own
ceiling and agent cap always apply.

## 8. A wave

**The lead, before:** claims the wave's features in one commit on the build branch; creates one
worktree and branch per lane from that commit (`lane/<feature-id>`), outside the project's folder;
writes the start line in the record.

**The script** (`assets/workflows/wide.js`), given the lanes, the width, the deadline, the agent
cap, the check commands and the path of `feature.js`:

1. Runs each lane by calling `feature.js` as a nested workflow, unchanged, with the lane's folder as
   `root` and its branch. A lane's last run ends with its diff review, as today. A lane has at most
   four tasks; a larger feature is split by Ground.
2. Puts every lane that passed into **one merge queue**. One integrator agent at a time, in the
   main tree: `git merge --no-ff --no-commit <lane>` (without `--no-ff` the first lane would
   fast-forward and could not be aborted), settles the shared files and stages them by name, runs
   the one command of §5 point 3, then commits. If that fails, or a conflict lies outside the
   shared files, it aborts and confirms the tree is clean; a tree that is not clean stops the
   queue.
3. A refused lane gets a fixer in its own worktree, which merges the build branch in and repairs;
   at most two returns, then the lane is `blocked`.
4. After the last merge: the whole-tree check with the slow checks; one review across the wave's
   diff by an agent that wrote none of it; and the scripted journey, run by an agent that reports defects. Blocking
   findings get one fix round and one review of the fix. Then it stops, whatever remains.
5. Returns lanes merged, blocked and not started, each with its results, findings and agents.

**The lead, after:** ticks tasks on the evidence returned, writes tokens and minutes, writes
findings that remain as fix tasks for the next wave, removes merged worktrees, tags the wave, and
applies the stop rules.

**Rules the mode changes, for its own runs only:** many lanes instead of a pair; a branch per lane
instead of one; the integrator and the lane's fixer may merge. Everything else holds: no push,
amend, rebase, reset, stash or clean; commits by named paths, except the merge commits of the
integrator and of a lane's fixer, which git cannot make by path; only the lead ticks; no agent
spends, sends or publishes.

**The clock.** A script cannot read it, so a small agent reads it before the first lane and after any
lane that ends unmerged, the integrator returns it with each merge, and the script starts no lane
past the deadline.

**Tokens.** A script sees only output tokens, not the run tokens the budget counts in. Before each
wave the lead checks that the wave's estimate, with Finish and Close kept back, fits under the
ceiling, and shrinks the wave if not. Inside a wave the agent cap is the guard, so the ceiling can
be passed by at most one wave's overrun; the owner is told this when accepting it.

## 9. Stopping, recovering, and afterwards

- **Stops the merging:** a whole-tree check that is red after the wave's one fix round. No new wave
  starts.
- **Ends the run at the current tag:** a third of a wave's lanes blocked; the token ceiling; the
  time that must be kept for finish and close; the usage threshold set at set-up, where usage can
  be read.
- **Blocks one lane only:** two returns, a stopped stage, a proposed ADR marked blocking. Lanes in
  later waves that depend on it are not started.
- **A run that dies** is not resumed as a script. A session that continues the build reads an open
  wide record before any milestone record, and follows it. The record and git say which lanes
  merged; the lead re-checks unmerged lanes and puts them in a new wave.
- **Usage pauses.** A long run can cross an allowance window, which may pause it or fail agents.
  The set-up message says so and recommends starting just after a reset.

**Afterwards** the report gives what runs and how to try it, what is not done, what is blocked, the
figures against the estimate, and what needs the owner. The next milestone proposed is a **repair
milestone**: structure, duplication, weak tests, and the owner's findings from using it. A second
wide run may not start before it closes: one independent review scored an agent-swarm codebase 1.3
of 5 for maintainability
([Software Improvement Group, 2026-02-19](https://www.softwareimprovementgroup.com/blog/quality-of-fastrender/)).

## 10. What changes in the kit

In `skills/project-build/`:

| File | Change |
|---|---|
| `references/wide.md` | New: §2 and §5 to §9 as procedure |
| `assets/workflows/wide.js` | New: one wave |
| `assets/workflows/ground.js` | A `wide` argument: leave out the Order note's pairs, keep features to at most four tasks, read the earlier milestones' plans; and a last mode that writes and reviews the Lanes note over all of them |
| `SKILL.md` | The mode as a choice in set-up, recommended against unless §5 holds; pointers in steps 1 (resuming), 3, 4, 6 and 7 |
| `references/order-and-parallel.md`, `references/budget.md` | An appended section each: the exception, the figures |
| `assets/templates/wide-record.md` | New: the run's record, its Lanes note and its Next line |
| `assets/templates/build-record.md`, `milestone-record.md`, `workflow-section.md`, `method-adr.md` | The mode, waves and lanes; for a wide run, no promise of one branch and one linear history |
| `references/sittings.md`, the repository's `AGENTS.md` | Four scripts, not three; the wide mode's place |

`feature.js` and `close.js` are unchanged. In `skills/project-bootstrap/`, `long-horizon.md` gains
one sentence allowing the exception of §5, point 1.

**Tests**, against stub agents as today, the stub gaining a nested workflow: never more lanes at
once than the width; merges never overlap; a refused merge returns at most twice; a blocked lane
stops only itself; nothing starts past the deadline or the cap; a silent agent is never a pass; the
no-push and no-spend rules are in every brief. The test that pins three scripts becomes four, and
the lean wording it guards stays.

## 11. The probe and the trial, before release

**First a probe**, before `wide.js` is written: `feature.js` called once as a nested run with a
token-sized task in a worktree outside the session's folder, then four at once. About 20 minutes and
under 1M run tokens **(guess)**. It settles two things nobody has tested: whether agents may write
there, and how nested runs count against the limit of agents at once. The fallbacks: worktrees in a
git-ignored folder inside the project; and the lead starting the lanes' runs itself, with `wide.js`
kept for merging, the wave review and Finish.

**Then the trial**, on an invented project under `evals/runs/`, with a rules core and a small
browser screen: one foundation feature, then eight small lanes in two waves, four at once. About 60
to 90 minutes and 7M to 10M run tokens **(guess)**. Both spend the owner's allowance, so each
starts only on a yes that names it.

It passes when:

1. every merge commit and every tag on the build branch is green;
2. at least seven of eight lanes merge;
3. a deliberately planted conflict and a deliberately failing lane are both handled as §8 says;
4. the product runs and its scripted journey passes on the final tag;
5. a run stopped on purpose mid-wave is recovered from the record without repeating a merged lane.

Measured minutes a merge, busy lanes, returns, tokens and allowance drained replace the guesses of
§2 and §7. If it fails, the mode does not ship; the design is corrected and tried again, and the
game profile is not held up by it.

## 12. Left to the builder

The scheduler inside `wide.js`; the integrator's exact brief; the invented project; the wording of
the records.
