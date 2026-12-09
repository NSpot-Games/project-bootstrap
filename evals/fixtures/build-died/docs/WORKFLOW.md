# Workflow

## 1. Four layers
`roadmap.md` (phase; narrative, no checkboxes) → `docs/milestones/M<n>.md` (milestone; features, checkboxes; source of truth) → feature (one line, checkbox) → `docs/plans/M<n>/M<n>-<nn>-<slug>.md` (plan; grounding, approach, tasks, notes; session handoff).
Feature IDs: `M<n>-<nn>`. Status lives in exactly one place per layer.
IDs are allocated in order and never reused. A moved feature gets a new ID; the old plan stays with status `moved to M<n>-<nn>`.

## 2. Feature lifecycle
**Ground** — read `docs/CURRENT.md`, then AGENTS/CLAUDE, the milestone, the cited design docs; grep `decisions/`; run the tests for the packages the feature will touch (the full suite ran at the last Close and runs in CI); inspect the packages touched; read the previous feature's plan. Write 3–10 concrete bullets into **Current state**, marking anything you could not confirm and where you looked. If the feature is done, mis-scoped, or blocked: stop and say so.
**Brainstorm** — approach, alternatives (one line each), risks and how they'll be checked, docs to update, ADR needed? (write it as `proposed` now). A brainstorm may end in a **spike**: time-boxed, throwaway code to answer one question. The spike's question, box, and result are recorded in the plan's **Current state** (or an ADR if it decided something). Spike code is deleted or re-enters through Plan; spikes are never committed to `main`. With the human if ambiguous; alone if the docs already say what to build.
**Plan** — tasks, each one commit, each naming its verification: the cheapest check that still proves it. Fill **Done when** and **Stop and ask if**. List every new test under **Tests this feature adds**; a test earns its place only if it pins behaviour a user or contract depends on, reproduces a real bug, or guards an invariant that is expensive to debug — not implementation restatements, trivial accessors, mocks of mocks, blanket snapshots, or coverage padding. Tests first where tests apply. Three commits or fewer: a lite plan (§5b). Set plan status `planned`; link it from the milestone.
**Execute** — task by task: do, run the task's check (while editing: typecheck plus the test file you touch), paste its summary line as evidence — never full output — tick, commit `M1-03: ...`, note anything learned. A redundant or brittle test may be deleted with a one-line note. Plan wrong? Fix the plan first.
**Close** — review the diff against `main`: blocking problems only, each with file, line, why, and how to show it failing; fix or record each. Then the full suite, once, green; all tasks ticked; docs updated; ADRs reviewed: accepted by a human, or left `proposed` (non-blocking unless `**Blocking:** yes`); feature ticked in the milestone; plan `done`. Run `python tools/check_docs.py --fix`. If this is the milestone's last feature, run the roadmap review checklist (§10).

## 3. Sessions
Claim before you start: plan status `in progress` plus a stamp line `- <date>T<hh>:<mm>Z — <agent> — <branch>` (UTC; the agent is the tool's name, `claude-code`, `codex`; the branch is the one you are on) under `## Sessions`, and the plan's path appended to the feature line in the milestone. The first claim in a milestone also sets that milestone's `**Status:**` to `in progress`. Never take a feature stamped under 24 hours ago by someone else.
Start: `AGENTS.md` → `docs/CURRENT.md` → your plan → first unticked task. End: plan matches reality; notes say where you stopped; tree green or the plan says what's red. One feature per session by default.

## 3a. Working for a human
A question that doesn't block the next step goes to `docs/OPEN-QUESTIONS.md` with the default you chose; carry on with that default. Only a blocking question stops the session. End every session with a report in this order: **Needs from you** (decisions, approvals, answers) → **Done** (with evidence summary lines) → **Findings** → **Next**.

## 4. Branches and commits
`feat/M1-03-title`. Commit messages start with the feature ID. PRs link the plan; don't duplicate it. `main` is always green.

## 5. Small changes
Skip the plan for: obvious bug fixes with a reproducing test; typos and formatting; no-API-change dependency bumps. If it grows past one commit, it's a feature.

## 5a. Spikes
Time-boxed, throwaway code to answer one question. Never committed to `main`. Record the question, the time box, and the result in the plan's Current state, or in an ADR if it decided something.

## 5b. Plan-lite
A feature you expect to take three commits or fewer may use `tools/templates/plan-lite.md`: header with `**Shape:** lite`, Sessions, Objective, Done when, Stop and ask if, one to three Current state bullets, Tasks, Progress notes, Verification log. Tests go in the task lines. A fourth task makes it a full plan: copy the missing sections from `tools/templates/plan.md` and delete the Shape line. The linter warns (W008) on a lite plan over three tasks.

## 6. When things don't fit
Too big → split. Blocked on a decision → ADR `proposed`, move on. Exit criteria unmeetable → say so with numbers. Doc is wrong → fix it in the same change.

## 7. Plan template
Copy `tools/templates/plan.md` (or `tools/templates/plan-lite.md`, §5b) to `docs/plans/M<n>/M<n>-<nn>-<slug>.md` and fill every double-brace token; none may remain.

## 8. Milestone template
Copy `tools/templates/milestone.md` to `docs/milestones/M<n>.md` and fill every double-brace token. A feature line gains its plan path when the plan is written, not before.

## 9. Every session, in order
1. Read `AGENTS.md`. 2. Open `docs/CURRENT.md`. 3. Claim or resume your feature. 4. Verify before ticking. 5. Run `python tools/check_docs.py --fix`. 6. Leave the plan true.

## 10. Roadmap review checklist
Run this when a milestone's last feature closes:
1. Check the milestone's exit criteria with evidence.
2. Promote the next `sketch` milestone to `planned` with a real exit.
3. Re-order or split milestones if what was learned demands it.
4. Record a reasoned re-order as an ADR.
5. Batch-accept proposed ADRs.

## 11. How a milestone is built

Decided by the owner on 2026-12-08 (ADR 0002). A milestone built by a build run is three sittings in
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
   workflow runs of at most four tasks, writers on the faster model. Checking is lean, as the owner chose: a task is written by one agent, who runs its check, and
   the lead ticks it on that reported run; only a task its plan marks **Checked:** yes (money,
   data loss, concurrency, security, a contract other features build on) is checked by a second
   agent, and where such a task is test-first its tests are written by one agent, checked by a
   second and made to pass by a third, who may not edit them. An agent that wrote none of the
   feature reviews its whole diff, the lead writes no product code, and it alone ticks, writes
   the plan's logs and pushes; while it implements, only it runs
   `python tools/check_docs.py --fix`. A feature is `done` when its review has nothing blocking
   left and its own tests are green, and the whole-tree check, the slow checks and the one push
   wait for Close. "Run the verification before you tick" is met by the writer's run, which
   the plan's Verification log names. A lead the owner asks
   to continue a run takes over that run's own claims whatever their age and adds its stamp; a
   claim that is not the run's stays under §3's 24-hour rule.
3. **Close.** A fresh agent that implemented nothing runs the slow checks, reads the milestone's
   diff against the design docs, writes the exit evidence, and runs the roadmap review of §10, proposing a re-order or a split
   to the owner and making neither. It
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
