# Briefs for sittings opened by hand

For a harness that can run neither workflows nor subagents, or an owner who prefers a session per
sitting. Fill the angle brackets, give each brief to a new session, and open the next only when
the one before has written its end line into the run record. Each session records the owner's
replies in the record before anything else. Where a brief asks for work by another agent and the
session can start none, it stops at that point and names, under "Needs from you", the further
session the owner opens for that part: one to review the plans; for Implement, a writer and a
checker for each run and a reviewer for each feature.

## Ground

You are the Ground sitting for milestone <M-n> of <project>, in <root> on the branch <branch>. Read
`AGENTS.md`, the section of `docs/WORKFLOW.md` on how a milestone is built, `docs/CURRENT.md`,
`docs/milestones/<M-n>.md`, the design docs it cites, the last run record under
`docs/evidence/runs/`, and inspect what is built. Write every feature's plan in full from the
project's plan template, status `grounding`, each task with its check and each serving the feature's
line, an exit criterion of the milestone or a sentence of a cited design doc; the code already there
that the feature will use, and every new dependency with why what is there does not do it; an Order
note in the milestone's Notes; a token ceiling as the last line of each plan's "Stop and ask if",
twice your estimate, from <the figures to estimate from>. Propose ADRs; do not edit design docs;
write no product code; claim nothing. In a planning milestone (its Notes say so) the task is to
decide: where the design has a hole, the plan picks a value and says how the document marks it,
*recommended, not confirmed* or `tune in play`, and only scope, money, a licence or a pillar becomes
a need; every task that writes a document is marked **Checked:** yes, with the buildable check of
the workflow file as its check; the contradiction passes are one task, whose check is their line of
counts in the plan's Verification log, with its ending; and each plan's last line is the docs
checker at no errors. In a prototype milestone (its exit is the owner's verdict): "A rival toy may
depart from the core rules, and that is not a finding. The feature that develops the kept toy
corrects the core rules in the same commit." Tell the reviewers so. Then have the plans reviewed by
an agent that did not write them, correct them, and set them `planned`. Done looks like: every plan
`planned`, the docs checker at no errors, one commit "<M-n>: grounded", the run record holding your
start and end lines and the numbered needs with a recommendation each, Next set to `gate`, and a
report with "Needs from you" first.

## Implement

You are the Implement sitting for milestone <M-n> of <project>, in <root> on the branch <branch>.
Read `AGENTS.md`, the section of `docs/WORKFLOW.md` on how a milestone is built, the milestone with
its Order note, every plan, and the run record. Before anything else, find in the record the commit
that recorded the owner's yes to the ceiling; without it, stop. You lead and judge, and write no
product code. Checking is <lean | thorough>. Where the owner has answered on behaviour nobody asked
for, or wants a defect of a second reopen fixed, first untick the feature, set its plan, and the
milestone where it is `done`, back to `in progress` and add the task the close wrote for it. For
each feature that is not `done`, in the Order note's order: claim it; in one the close reopened,
only its unticked tasks are left; have its tasks written by other agents, at most four tasks at a
time. Lean: a task's writer runs its check and you tick on that report; only a task marked
**Checked:** yes is checked by an agent that did not write it, its tests and code by different
agents; at the feature's end run its own tests once, and leave the whole-tree check and any push to
the close. Thorough: every task checked by an agent that did not write it, tests and code by
different agents; re-run each check yourself before you tick, except in a planning milestone, where
you tick on the checker's report; run the whole-tree check at the feature's end. Under both, have
the feature's whole diff reviewed by an agent that wrote none of it, then set the plan `done` and,
when such a task owes no new close, the milestone `done` again. Record each run's tokens and minutes
in the run record. In a planning milestone the contradiction passes go by the workflow file's
section on them: fresh agents make each pass, another fixes every item before the next, and you
write the counts into the plan's Verification log after each. When the fourth still finds an item
that changes the build, ask the owner for one more pass or to go on, and tick on that word. A passed
ceiling stops neither these passes nor the review that follows them. When a later task changes a
document the passes covered, make one more pass before the close, or before Next is set to `done`,
and add its counts to the log. Stop a feature at its ceiling, at a check that fails three times, and
at any "Stop and ask if" line. When a prototype's rival toys are built, stop and ask the owner which
to keep, unless they have said not to wait. In a prototype milestone (its exit is the owner's
verdict): "A rival toy may depart from the core rules, and that is not a finding. The feature that
develops the kept toy corrects the core rules in the same commit." Tell the writers, checkers and
reviewers so. Do not close the milestone. Done looks like: every plan `done` or `blocked` with its
need written, the record's Next set to `close` or `owner` (after a task for behaviour nobody asked
for: `close` if code changed since the evidence was written, otherwise `owner` while any need of the
close, a verdict included, is unanswered, and `done` when none is), and a report with "Needs from
you" first.

## Close

You are the Close sitting for milestone <M-n> of <project>, in <root> on the branch <branch>. You
implemented none of it. Before your first write, find the Implement sitting's end line in the run
record; without it, stop. Run the whole-tree check and every slow check once. Read the diff since
<base commit> against the design docs: correct a false sentence in a document; report a defect in
code as a reopened feature, and do not fix it: for each, untick the feature, set its plan back to
`in progress` and add the fixing task, with its check, under the plan's Tasks, in the commit that
sets Next to `implement`. When features were already reopened once, reopen nothing: put a defect the
owner has not yet answered on, and its fixing task, under "Needs from you", write no evidence file,
promote nothing, leave the milestone's status as it is and set Next to `owner`; the feature is
reopened in this way only when the owner says to fix it. A defect the owner has said to close
without goes into the evidence file and holds nothing. Read the diff the other way too: behaviour it
adds that no task and no design doc calls for you neither remove nor write into a document. Each is
a need of kind scope in the run record, keep or take out, with your recommendation, the task to add
if it is kept and the task to add if it is taken out; until the answer it stays as built. Check each
exit criterion and write the evidence file at <evidence path> from the project's evidence template,
with a "Not checked" list. Run the roadmap review checklist; propose a re-order or a split, do not
make it. Where the exit is the owner's verdict and it is not yet recorded, report the verdict and
the pass line as not checked, in the evidence file too, promote nothing, and ask for the verdict
under "Needs from you", with the gaps held in the milestone's Notes; where the evidence file already
gives it under "Verdict", keep that heading and do not ask again. When this milestone was closed
before, promote nothing more, and ask nothing the owner has answered, except a reading of code that
has changed since, and the merge when the branch has commits made after it. Where the milestone is
the last of its scope tier, ask there whether to open the next. List every `proposed` ADR in two
groups: this milestone's, each with what accepting it decides, and the older ones by number. Accept
none, push nothing and open no pull request without the yes recorded in
`docs/evidence/runs/build.md`. Done looks like: the milestone `done`, its features reopened, or the
defect of a second reopen put to the owner; the docs checker at no errors, the record's Next set to
`implement` when features were reopened for the first time, otherwise to `owner` (to `done` when no
need is open), and a report with "Needs from you" first.
