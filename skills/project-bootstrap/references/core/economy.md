# Economy

Agents write the code; humans direct the work. Every check an agent runs costs time and tokens,
and every test it adds is a test every later session runs and reads. This page is how the kit
keeps that cost proportional: tests and code that earn their place, checks sized to the moment, one lean
CI workflow, a working loop that spends the human's attention on decisions only, and
instructions free of filler. It is the default for every project; a profile or an ADR may raise
any bar here, with its reason written down. Each project states these rules in its own words in
`<project>/AGENTS.md` and `<project>/docs/WORKFLOW.md`; this page is where the reasons live.

## 1. Tests that earn their place

A test is written only when it does at least one of three things:

- pins behaviour a user or a contract depends on — a public API, a primary journey, a schema;
- reproduces a bug that actually happened;
- guards an invariant that is expensive to debug when broken — concurrency, money, data loss,
  security.

These do not earn a place: tests that restate the implementation; trivial accessors and
constructors; mocks asserting on mocks; blanket snapshots; a second test for a path already
covered; tests written to raise a coverage number.

Pruning is allowed. An agent may delete a redundant or brittle test in the same commit as the
change that exposed it, with one line in the plan's Progress notes saying why.

Every full plan lists its tests up front under **Tests this feature adds**, one line each, so the
human reviews test scope once, in the plan, instead of discovering it in the diff. A lite plan
(`references/core/lifecycle.md §3a`) names its tests in its task lines.

## 1a. Code that earns its place

The same rule, for code. Every line an agent adds is read, tested and carried by every later
session, so a plan builds what the milestone calls for and no more. Each rule below is a case a
reviewer who did not write the plan can point at; "keep it simple" is not, and is never written
into a project's instructions (`§5`).

- **Every task traces.** Each task of a plan serves something the planner did not write: the
  feature's line in its milestone, an exit criterion of that milestone, or a sentence of a design
  doc the plan cites. A line of Done when is held to the same test, so a plan cannot justify a
  task by a line it added for it. A test, a refactoring another task needs, a task that writes a
  decision into its design doc, and what the project's own rules require all trace. A task that
  serves none is cut. Where the agent thinks the project needs it anyway, that is a row in
  `<project>/docs/OPEN-QUESTIONS.md`, not a task.
- **Reuse is named.** Ground's Current state names the code already in the repository that the
  feature will use. A plan builds nothing that the repository, the language's standard library or
  a dependency already present provides.
- **A new dependency is named in the plan**, under Approach, with what it is needed for and why
  what is already there does not do it. A lite plan names it in the task line that adds it. One
  the plan does not name is not added during Execute: the plan is fixed first, or, for an agent
  that may not edit the plan, the task stops and says so.
- **No part with one use.** An interface, a base class, a plugin point, a configuration option or
  a layer is written when a second implementation, caller or value exists in this milestone, or
  when a design doc names it (the architecture doc's key interfaces are named). Otherwise the
  direct code is written; the second use, when it arrives, pays for the abstraction.
- **The smallest approach is on the list.** A full plan's Alternatives considered includes the
  least that would meet Done when. Where the approach chosen is larger, that line says what the
  smallest one fails.
- **Dead code leaves with the change that killed it.** Code a feature leaves without a caller is
  deleted in the same commit, with one line in the plan's Progress notes.

None of this is a reason to leave out a failure case. Which failures are handled is the design
doc's to say (`references/core/doc-quality.md §1`, check 5): a case it names is built and tested,
and a case it rules out of scope is not handled.

## 2. When checks run

| When | What runs |
|---|---|
| While editing | typecheck or lint, plus the test file for the module being edited |
| At a task's end | the task's named check — the affected packages' tests, one test, or a run command, whichever is cheapest and still proves the task |
| At Close | the full suite, once |
| In CI | the full suite plus slow and end-to-end tests (`§3`) |

Ground runs the tests for the packages the feature will touch, not the full suite: the full suite
ran at the previous feature's Close and runs in CI.

Evidence is the summary line — `142 passed, 0 failed in 3.1s` — or the one assertion that
matters, never the full output. On a failure, paste only the failing excerpt. A plan is read by
every later session that touches the area; pasted logs are a cost each of them pays.

## 3. CI

The kit does not write a project's CI; agents build it during feature work, from the testing
strategy and CI budget in `<project>/docs/design/architecture.md`. The default they follow:

- **One workflow file, two jobs.** A fast job on every pull request — lint, typecheck, fast
  tests, the docs linter — with a budget of under five minutes. A slow job on merge to `main` or
  nightly — end-to-end, integration, load.
- **A path filter.** A change that touches only docs runs only the docs linter.
- **No matrix** unless the profile needs one.
- **No deploy or release pipeline** until the milestone that actually ships something.
- **Dependencies cached.**
- **One local `check` command** runs exactly what the fast job runs. Agents run it before
  pushing and never push to find out.

A budget raised by a profile or an ADR says why in the same place.

## 4. Working for a human

- **Stopping rules.** Keep going when a step needs no input, and put the status in the same
  message as the next action. Stop before anything destructive — deleting data, force-pushing,
  rewriting history — anything outside the repository (pushing its own branch is fine), or
  anything that spends money.
- **Done when and Stop and ask if.** Every plan, full or lite, states checkable end states and
  the conditions that bring the human in, before work starts.
- **Questions.** A question that does not block the next step goes to
  `<project>/docs/OPEN-QUESTIONS.md` with the default the agent chose, and work continues on that
  default. Only a question that blocks stops the session.
- **Self-review before human review.** At Close, review the diff against `main` and list only
  blocking problems, each with the file, the line, why it is wrong, and how to show it failing.
  Fix each, or record it in the plan, before asking a human to review.
- **The session-end report**, in this order: Needs from you (decisions, approvals, answers) →
  Done (with evidence summary lines) → Findings → Next. The human reads the first part first.

## 5. Instruction hygiene

What agents write into `<project>/AGENTS.md`, plans and prompts:

- No "think carefully" or "think step by step". Current models reason before they answer;
  the line costs every session and buys nothing.
- Concrete anti-patterns over adjectives: "don't use X, Y or Z", not "keep it clean". An
  adjective swaps one default for another; a list removes the defaults named.
- In Ground bullets and research, mark anything unconfirmed and say where you looked.
- Independent work fans out to subagents, one per package or service; check each one's evidence
  before accepting its result.
- Working lists live in files — the plan — because a long session's context is summarised and
  a file survives it.
