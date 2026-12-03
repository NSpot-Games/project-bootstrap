# spec-kit: what our three skills can borrow

**Date:** 2026-12-02. **Source:** `github/spec-kit` at commit `e43b5315` (2026-12-02), read as data
from a shallow clone; nothing in it was run. **Compared against:** this kit at 2.13.0
(`a448465`).

## 1. Verdict in one paragraph

spec-kit and this kit cover different slices of the same idea. spec-kit is a **per-feature**
pipeline (constitution → specify → clarify → plan → tasks → analyze → implement → converge) run
by **one agent in one context**. It ships as a Python CLI that renders the same prompts for
about 40 coding agents. This kit is a **whole-project** chain (idea → design → docs contract →
milestone builds). Its core is **separation of duties**: nobody marks their own work, the owner
is asked in numbered needs at gates, and checks are evidence that the lead re-runs. On that axis
this kit is clearly ahead. spec-kit's implement ticks its own `[X]`, its spec quality checklist
is graded by the agent that wrote the spec, and tests are optional. Where spec-kit is ahead is
**requirements-quality machinery**:
- measurability rules with good and bad examples;
- ambiguity and gap taxonomies with a bounded question budget;
- the four gap types of a post-build convergence check;
- the assess extension's go/kill scorecard, including evidence against the idea.

Those are the things worth taking. Almost all of its bulk (CLI, catalogs, presets, 40-agent
rendering, hook boilerplate) is not.

## 2. What spec-kit is, as of this commit

- **Core commands** (`templates/commands/*.md`, about 2,400 lines): `constitution`, `specify`,
  `clarify`, `plan`, `tasks`, `analyze`, `checklist`, `implement`, `converge`. Each writes
  under `specs/<NNN>-<slug>/`: `spec.md` (user stories P1..Pn with Given/When/Then, `FR-###`,
  `SC-###`, Assumptions), `plan.md` (+ `research.md`, `data-model.md`, `contracts/`,
  `quickstart.md`) and `tasks.md` (`- [ ] T001 [P] [US1] … path`).
- **Extensions**: `assess` (intake → research → define → shape → decide), `bug`
  (assess → fix → test), `git`, `github` (tasks → issues) and `agent-context` (a delimited block
  in AGENTS.md or CLAUDE.md). There are 185 community extensions.
- **Presets**: layered template and command overrides (`replace | prepend | append | wrap`).
  `lean` cuts each core command to about 1 KB.
- **Workflow engine**: YAML steps (`gate`, `fan-out`/`fan-in`, `while`, `prompt` with captured
  output) and resumable run state.
- **Direction** (CHANGELOG 1.4.x, October newsletter): hardening, plus a recast as a "process
  control plane" (MCP introspection, composable workflows). Field reports have started to
  question process weight.

**Doc drift inside spec-kit.** `spec-driven.md` still promises Phase -1 gates, "don't guess,
mark it" and test-first as NON-NEGOTIABLE. The live prompts say otherwise:
- `specify.md` says make informed guesses, with at most 3 `[NEEDS CLARIFICATION]` markers;
- `plan-template.md` has no Phase -1 gates;
- `tasks.md` says tests are OPTIONAL.

This is the failure our linter and `tests/test_kit_consistency.py` exist to prevent. It is
worth keeping in mind when citing spec-kit's philosophy doc, which describes an older tool.

## 3. Side by side

| Concern | spec-kit | This kit | Who is ahead |
|---|---|---|---|
| Raw idea → go/no-go | `assess` five stages, scorecard, kill as success | idea-to-design step 1: what exists, hook, "already exists" verdict | spec-kit on rigour of the verdict; ours on the design that follows |
| Design questions | `clarify`: 10-category coverage map, Impact×Uncertainty, ≤5 questions, one at a time, recommended option | `idea-to-design` question rule, `references/questions.md`; bootstrap C1 | Ours on question craft; spec-kit on finding *what was never asked* |
| Requirement quality | `specify` self-checklist, `checklist` ("unit tests for English"), measurability examples | "measurable exit" required (E009 checks presence only); no examples; no pre-gate self-check | spec-kit |
| Principles | `constitution.md`, semver, Sync Impact Report, MUST conflicts = CRITICAL | AGENTS.md non-negotiables, ADRs never edited, design-doc changelog, pillars | Ours (ADRs); spec-kit's "fix the plan, not the principle" is a good line |
| Traceability | `FR`/`SC`/`US`/`AC` IDs, coverage % in `analyze` | `§N` anchors as contracts (E002), plan cites sections, Ground's reviewer checks every exit criterion has a task | Ours, both linted and reviewed; one direction missing (§4.F) |
| Cross-artifact check | `analyze`: read-only, severity rubric, ≤50 findings | Ground per-plan and cross-plan reviewers by non-authors; `consistency-pass.md` | Ours (non-author) |
| Build | `implement`, one context, self-ticks | `feature.js` writer / checker / non-author reviewer; lead re-runs every check | Ours |
| After the build | `converge`: missing / partial / contradicts / unrequested; append-only | `close.js`: docs vs diff, exit criteria, reopen | Close; spec-kit has *unrequested* |
| Parallelism | `[P]` per task | Order note, at most one pair, measured as rarely paying (`order-and-parallel.md` intro) | Ours, on evidence |
| Reach | 40+ agents, CLI, MCP | Agent Skills + Claude Code plugin | spec-kit (not our goal) |

## 4. Ideas, ranked

For each idea: the source, what we do today, the verdict, where the change would land, and its
cost under AGENTS.md rules.

### A. A requirements-quality self-check before every review gate — **adapt (high)**

- **Source.** `templates/commands/specify.md` step 8 (checklist, fix, re-validate, at most 3
  iterations); `templates/commands/checklist.md`, whose items ask whether the requirement is
  written well, not whether the code works. The quality dimensions are completeness, clarity,
  consistency, measurability and scenario coverage (primary / alternate / error / recovery /
  non-functional).
- **Today.** project-bootstrap §3(b) ends each design doc with the bare review line. idea-to-design
  has no check until the consistency pass at the end, and that pass looks for contradictions,
  not vagueness.
- **Change.** A short reference, `skills/project-bootstrap/references/core/doc-quality.md`: five
  questions per doc, a vague-word list (fast, scalable, intuitive, robust, seamless,
  user-friendly, "appropriate") that must carry a number or a named check, and one line in the
  gate message ("Self-check: 3 fixed, 1 moved to open questions"). Unlike spec-kit, the result
  is reported to the owner. It never stands in for the owner's review.
- **Cost.** SKILL.md text, one new reference, one eval scenario that grades the gate line. No
  template or linter change.

### B. A "never asked" pass: gap taxonomy for the design — **adapt (high)**

- **Source.** `clarify.md` step 3 classifies each category as Clear / Partial / Missing (scope,
  roles, data lifecycle, error/empty/loading states, non-functional, integrations and their
  failure modes, edge cases, terminology, completion signals). Step 4 ranks by Impact ×
  Uncertainty, and anything over the question budget is reported as *Deferred*.
- **Today.** `idea-to-design/references/questions.md §6` orders structure → flow → parts →
  details, which finds what the person talks about. Nothing finds the area nobody raised.
  `consistency-pass.md` §1–§5 are all contradiction checks.
- **Change.** Append `consistency-pass.md §7 Missing areas`, with a design-level, technology-free
  taxonomy: who and with what roles; the core loop; failure, empty and first-run states;
  content lifecycle; money and abuse; privacy and data kept; scale assumed; how success is
  measured. A Missing area of high impact becomes the next question; the rest go into "Still to
  design". The same list could seed bootstrap's C1 brainstorm.
- **Cost.** Reference edit (appended section, no renumbering) and an idea-to-design eval scenario
  with a deliberately missing area. Watch the eval rule that domain words must not leak into the
  skill.

### C. Measurable exits with good and bad examples — **adopt (medium-high)**

- **Source.** `specify.md` "Success Criteria Guidelines": measurable, technology-agnostic,
  user-focused, verifiable, with four good and four bad examples. `analyze.md` §4B flags vague
  adjectives without metrics.
- **Today.** "Measurable exit" appears in `adoption.md`, `long-horizon.md §4`, `roadmap.md` and
  lessons item 13. No examples are given anywhere, and E009 only checks that an exit exists.
- **Change.** Examples in `long-horizon.md` (appended lettered section) and a one-line pointer
  from SKILL.md §3(c). Optionally a linter warning `W010`: a planned milestone's exit that uses a
  listed vague word and contains no digit and no backticked command.
- **Cost.** Prose only, or with W010: linter code, a test in `tests/test_check_docs.py`, and a
  fixture line. W010 is cheap and deterministic but may be noisy; try it on the seeds first.

### D. "Unrequested" as a finding class at Close — **adopt (medium-high)**

- **Source.** `converge.md` §4: gaps are `missing`, `partial`, `contradicts`, `unrequested`;
  "completion claims are not evidence"; append-only, with intent never rewritten to match the
  code.
- **Today.** `close.js` step 2 catches *contradicts* (doc sentence vs code) and step 3 catches
  *missing*/*partial* (exit criteria). Nothing looks for code that no plan or design asked for,
  which is scope creep by writer agents. The lead re-running checks already covers "claims are
  not evidence".
- **Change.** `close.js` step 2 also lists behaviour in the milestone's diff that no plan task
  and no design sentence calls for. Each item is a need of kind scope (keep and document, or
  remove), never deleted by the close. Optionally the same question goes into `feature.js`'s
  final review brief.
- **Cost.** Workflow script text (the `export const meta` header unchanged, no clock or random
  number), CLOSE schema field, and a project-build eval if one covers Close.

### E. A go / needs-work / kill verdict with evidence against — **adapt (medium)**

- **Source.** `extensions/assess/commands/speckit.assess.decide.md`: six criteria rated
  strong/adequate/weak/unknown; hard rules (no `go` on weak evidence; no `go` without a shaped
  concept); a kill must state its decisive reason and counts as a success.
  `speckit.assess.research.md` has a mandatory **Evidence Against the Idea** section (say so if
  none is found), and every claim is cited or tagged `ASSUMPTION`. `speckit.assess.shape.md`
  always includes a "smallest thing that could work" option and, where relevant, "do nothing /
  buy", with **rabbit holes** listed.
- **Today.** idea-to-design step 1 names the existing products and gives an "already exists"
  verdict. Beyond that it assumes the idea goes ahead: there is no evidence-against step, and
  no point where killing it is offered as a good outcome.
- **Change.** Keep step 1 as it is, since it is the conversation's opening and must stay one
  message. Add, at the hand-off (step 10) or after the consistency pass, a short **verdict
  block** in `<project>/docs/vision/README.md`:
  - the strongest evidence against;
  - the riskiest assumption;
  - the smallest version that would test it;
  - go, or rework the hook.

  The "smallest thing" option also fits `questions.md §2` as a standing option for structural
  decisions.
- **Cost.** SKILL.md step text, the vision-readme template (idea-to-design templates are not
  linter-parsed, but check `tests/` for shape assertions) and an eval scenario.

### F. The reverse coverage direction: design rules nothing builds — **adapt (medium)**

- **Source.** `analyze.md` §4E: requirements with zero tasks, and tasks with no requirement.
- **Today.** We cover plan → design (Ground's per-plan reviewer: "a case the cited docs give
  that no task and no test covers") and exit → task (cross-plan reviewer). Nobody checks
  design → roadmap: a numbered section of a phase-1 design doc that no milestone, feature or plan
  cites.
- **Change.** A question in the roadmap review (`long-horizon.md §4`, appended item) answered with
  a linter report: `check_docs.py --uncited` lists design sections no progress doc cites. It is
  informational, never an error, because sections for later phases are legitimately uncited.
- **Rejected alongside.** spec-kit's `FR-###`/`SC-###` ID scheme. Our `§N` anchors already are
  stable, linted requirement IDs, and a second ID system would compete with `layers.md`.
- **Cost.** New linter flag, tests, and a fixture section left uncited on purpose.

### G. Rules and pillars checked in the plan review — **adapt lightly (low-medium)**

- **Source.** `plan-template.md` "Constitution Check" (gate before and after design) and the
  **Complexity Tracking** table (the violation, why it is needed, the simpler alternative
  rejected). `analyze.md`: a principle conflict is CRITICAL and is fixed in the plan, never by
  diluting the principle.
- **Today.** Plans list alternatives and risks. Ground's reviewer checks plans against cited
  design docs, but not against the project's AGENTS.md non-negotiables or the vision's pillars.
- **Change.** One clause in `ground.js`'s REVIEWER brief: "a task that breaks a rule in the
  project's agent instructions or a pillar, without saying why the simpler way fails". No plan
  template change, so the linter is not touched.
- **Cost.** Script text only.

### H. Smaller borrowings (low cost, take if convenient)

- **"Yes takes the recommendation"** (`clarify.md` step 5): say once, in idea-to-design's first
  question, that "yes" accepts the recommended option. It shortens owner replies.
- **"Why it matters" in one sentence** after each question (`clarify.md` step 5). Our options
  already carry gain and cost; this would be one line per question, so try it in an eval before
  adopting.
- **Write existing rules only** (`docs/how-to/existing-projects.md`): in brownfield adoption, the
  generated AGENTS.md states rules already true in the repository (README, CI, ADRs), never
  invented ones. Check `adoption.md §2` says this explicitly, and add a line if not.
- **Compact returns from forked contexts.** spec-kit set `FORK_CONTEXT_COMMANDS = {}` after a
  forked `analyze` returned 300–500-line reports into the main chat and froze long sessions. Our
  workflow scripts already return schema-bound JSON. Keep it a rule when adding new scripts.
- **A role line per stage** ("you X; you do not Y"): already the pattern in our workflow briefs.

## 5. Already have it, or better

- **Write-back of each answer** (`clarify.md` step 6). idea-to-design §5 writes and commits each
  decision as it is made, alternatives included.
- **A cap on clarification markers** (`specify.md`: at most 3). Covered by `questions.md §7` (too
  small to ask) and *recommended, not confirmed* with OPEN-QUESTIONS rows.
- **No technology in the spec** (`specify.md`). idea-to-design §7, which is stricter: no lean.
- **Constitution semver + Sync Impact Report.** ADRs (never edited, superseded) plus design-doc
  changelogs carry the same information with less ceremony.
- **"Upstream is the contract; record deviations"** (`speckit.bug.fix.md`). `feature.js` WORK
  `notes` already asks for deviations from the plan and anything that proved wrong, and the lead
  does not edit plans by hand.
- **quickstart.md validation scenarios.** "Done when" lines with exact commands, and the
  evidence file.
- **Verification ladder** (`speckit.bug.test.md`: pass/fail/skipped/not-run, downgrade when the
  reproduction was not exercised). Close's met / not met / not checked, and "met on the owner's
  word".
- **Bounded runs** (`docs/how-to/complex-features.md`). At most four tasks a run, with ceilings
  and stop rules (`budget.md §4`).
- **Spec-of-specs roadmap with immutable IDs.** `layers.md`: IDs never reused, rolling wave.

## 6. Not transferable, and why

- **The CLI, catalogs, presets stack, bundles, 40-agent rendering, MCP server.** This is
  distribution machinery for a product with 185 extensions. Our skills are plain Agent Skills
  and our templates are copied into the project, so a project already customises them by
  editing its own copies.
- **Per-command hook boilerplate** (about 40 lines repeated in every core command) and the URL
  Trust Policy blocks in `assess`/`bug` (a third of each prompt). These are prompt bloat. Our
  `economy.md` rules against filler are the right instinct. If we ever need either, it belongs
  in one shared reference.
- **`[P]` task markers and story-parallel implementation.** Our measured run
  (`order-and-parallel.md`, intro) showed pairing saved about 11 minutes and cost 27 minutes of
  blocked pushes. Keep the conservative Order note.
- **Tests optional by default** (`tasks.md`). Our `economy.md §1` already has a sharper rule:
  tests only when they earn their place, listed up front.
- **The workflow YAML engine.** Our `assets/workflows/*.js` run on the Workflow tool, and run
  records give resume. The one idea worth noting is gates placed before a fan-out or after a
  fan-in, never inside, which our scripts already follow by returning to the lead for every
  owner question.

## 7. Suggested grouping

| Release | Items | Skill(s) | Linter? | Verified by |
|---|---|---|---|---|
| 1. Requirement quality | A, C (prose), H "yes" | project-bootstrap, idea-to-design | no | eval scenario on the gate message; existing scenarios unchanged |
| 2. Design completeness | B, E | idea-to-design | no | idea-to-design eval with a missing area and a weak idea |
| 3. Build hygiene | D, G | project-build | no | project-build eval or a reference run on a seed |
| 4. Coverage tooling | F, C's W010 | project-bootstrap | yes (tests + fixture) | `tests/test_check_docs.py`, seeds dry run |

Each release bumps all five version files together, per AGENTS.md.
