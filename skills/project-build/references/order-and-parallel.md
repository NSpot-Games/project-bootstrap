# Order and parallel work

A build is fast because checking is done by other hands, not because many features are written
at once. In the reference build, of eight features built, one feature's two runs each overlapped
a neighbour's, which by estimate saved about eleven minutes of run time and went with 27 minutes
in which nothing could be pushed; whole-tree checks failed on the neighbour's files twice, once
on tests that were red by design. Pair features only where it is plainly safe.

## 1. The Order note

Ground writes one **Order** bullet into the milestone's Notes. The lead follows it and nothing
else; where it is silent, features run one at a time in the order of their "Depends on" lines.
It says:

- **The first feature**, and whether the others run on what it sets up (the toolchain, the
  layout, a shared contract). If they do, it runs with nothing beside it, and the next feature
  starts when it is `done`.
- **The order of the rest.**
- **A pair**, where there is one: which two features, and from which task to which ("M2-03 T1 to
  T3 beside M2-04; M2-03 T4 after M2-04 is done"). Never three.
- **Each paired feature's files**, as paths or folders.
- **Shared files**: for each file both features change, the task that writes it first.
- **Scoped checks**: for each feature of a pair, the commands that check its own files only,
  beside the whole-tree command. Where a check cannot be scoped (a type check across the project
  often cannot), the note says so, and that check waits for the end of the pair.
- **Features that wait on the owner's judgement** (§4), each with its gate.

A pair is named only when the two file lists are disjoint apart from the shared files named, and
neither feature depends on the other.

## 2. One tree, one branch, one history

- **The branch.** If the project's workflow file names a single working branch, the build uses
  it. Otherwise: when the repository is on a branch that is not merged into the default branch, with a pull
  request or without (the bootstrap's, or an earlier run's), the run continues on it, unless the owner merges it first at set-up (`references/needs-and-gates.md §6`); when it is on the default branch,
  the run creates `build/M<n>`, named for the first milestone it builds. One branch carries the
  whole run, so no branch is ever stacked on an unmerged one.
- **Commits.** Each agent commits its own task with `git add -- <paths>` and
  `git commit -m "<id>: <what>" -- <paths>`. Nobody uses `git add -A` or `git commit -a`. Nobody
  amends, rebases, resets, stashes or cleans. An index that is locked is waited for, never
  unlocked by hand.
- **The lead alone** ticks boxes, writes the plans' Progress notes and Verification logs, and
  pushes. During Implement it alone runs the docs checker with `--fix` and commits the
  regenerated indexes; the Ground and Close agents each run it as their briefs say; no writer,
  checker or reviewer of a feature run does.
- **Pushing** happens only when the whole-tree check is green at the head, and only after the
  owner's yes (`references/needs-and-gates.md §6`): once, after the close, under lean checking;
  after each feature under thorough (`references/sittings.md §3a`). A test-first commit that is red by design
  therefore never reaches the remote on its own; with a pair, that means one push for both.
- **Throwaway files** live outside the working tree, in the scratch folder the lead names.

## 3. Running a pair

The lead starts the two features' runs in the background and handles each completion as it
arrives. While both are running:

- each run is given `wholeTree: false`, the feature's file list in `files`, and its scoped checks
  in `checks`, which its agents run in place of the whole-tree command;
- a check that fails only in files outside a feature's list is the neighbour's unfinished work:
  it is noted, and counts toward no stop rule;
- the lead may re-run a finished task's scoped check and tick it, and may run the docs checker,
  but does not run the whole-tree check and does not push;
- a task that writes a shared file is not in a run until the task named as its first writer has
  been committed: the lead holds it back for a later run of the same feature.

When both runs have ended, the lead runs the whole-tree check. If it fails, the failure belongs
to the feature whose files it names, and goes back to that feature as one more run with a single
fixing task. A feature of a pair is `done` only after that check is green.

## 4. Features that wait on the owner's judgement

Some features cannot be checked by a machine: artwork that must look right, copy that must read
well, a claim a person must verify. Ground marks them in the Order note with the gate ("M2-03:
the owner approves each screen's artwork before the next is made"). The lead runs
every machine-checkable feature first, then these one at a time, stopping at each gate with what
there is to judge and a recommendation. A prototype's rival toys are not left for last, because the
features after them depend on the choice: `references/sittings.md §3`, item 9. A step that spends money or credits is a need of kind
money, costed, every time. After a yes that names the need's number, the step goes into a
feature run with that yes quoted in `rules`: "the owner approved, as N<k> in commit <hash>,
exactly this spend: <the step and its cost>; the ban holds for everything else." The lead never
makes the spend itself.

No milestone of this kind has been built this way yet. Expect such a milestone to take as long as
the owner's attention allows, not as long as §1 of `references/budget.md` says.
