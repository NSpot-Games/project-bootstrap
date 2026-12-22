## <N>. How a milestone is built

Decided by the owner on <date> (ADR <NNNN>). A milestone built by a build run is three sittings in
separate contexts, so that the plan, the code and the verdict on the milestone come from
different agents. For such a milestone this section replaces
what §2 says about who plans, who ticks and when a feature closes, the "one feature per session"
of §3 and its running a tracker's claim before the plan is written, and the branch per feature
of §4. Everything else in this file stands.

1. **Ground.** A fresh agent on the strongest model reads the milestone, the design docs it cites
   and what is already built, and writes every feature's plan in full: `grounding` while it
   writes, `planned` once other agents have reviewed the plans. It writes an Order note into the
   milestone's Notes and a token ceiling into each plan's "Stop and ask if". It proposes ADRs, and
   does not edit design docs: a hole in the design becomes a question for the owner and the first
   task of the feature that needs it. It writes no product code. Only Ground plans.
2. **Implement.** The lead session claims each feature as it starts it (§3) and runs it as
   workflow runs of at most four tasks, writers on the faster model. Checking is
   <lean | thorough>, as the owner chose. Lean: a task is written by one agent, who runs its check, and
   the lead ticks it on that reported run; only a task its plan marks **Checked:** yes (money,
   data loss, concurrency, security) is checked by a second agent; and the tests that pin a
   contract other features build on are written by one agent, checked by a second, and made to
   pass by a third, who may not edit them. Thorough: every task is checked
   that way, and the lead re-runs each check before it ticks. Under both, an agent that wrote
   none of the feature reviews its whole diff, the lead writes no product code, and it alone
   ticks, writes the plan's logs and pushes; while it implements, only it runs
   `python tools/check_docs.py --fix`. Under lean checking a feature is `done` when its review
   has nothing blocking left and its own tests are green, and the whole-tree check, the slow
   checks and the one push wait for Close; under thorough, a feature is `done` when the
   whole-tree check is green. In this project's instructions, "run the verification before you
   tick" is met under lean checking by the writer's run, which the plan's Verification log names. A lead the owner asks
   to continue a run takes over that run's own claims whatever their age and adds its stamp; a
   claim that is not the run's stays under §3's 24-hour rule.
3. **Close.** A fresh agent that implemented nothing runs the slow checks, reads the milestone's
   diff against the design docs, writes the exit evidence, and runs the roadmap review of §10, proposing a re-order or a split
   to the owner and making neither. Where the milestone's exit is the owner's verdict and it is
   not yet recorded, the close leaves it not checked and promotes nothing, and no later milestone is
   grounded before the verdict is recorded. It
   corrects a false sentence in a document; a defect in code reopens the feature and goes back to
   Implement.
4. **One tree, one branch.** A run works on one branch and keeps one linear history. Two features
   run side by side only where the Order note names the pair. Agents commit their own task by
   named paths and never push, amend, rebase, reset or stash.
5. **The owner.** Every question is a numbered need with a recommendation, and needs are
   batched into one message at each gate. Accepting an ADR, changing a milestone's features or the order of milestones, the
   ceiling, and anything that spends money or leaves the repository are the owner's; the last is never covered by "accept
   all". Replies are recorded word for word in `docs/evidence/runs/`, with the measured tokens and
   minutes of every run.
6. **An agent started by a build run** follows its brief: it claims nothing, stamps nothing, ticks
   nothing, edits no generated file by hand, and regenerates them only where its brief says to.
7. **A planning milestone**, whose Notes carry `- **Planning milestone:** yes`, differs in two ways,
   under lean and thorough checking alike. A hole in the design is decided in the document and
   marked *recommended, not confirmed* or `tune in play`; only scope, money, a licence or a pillar
   becomes a question for the owner. Every task that writes a document is marked **Checked:** yes
   and is checked by an agent that did not write it, and the lead ticks it on that agent's report.
   The contradiction passes are one task and go by this file's section on them: the lead ticks it on
   the counts of the last pass, or on the owner's word to go on.
