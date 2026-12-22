# Tiers

Not every project needs every file the kit offers. Tiers scale the ceremony to the size of the project instead of making a solo weekend build carry the same machinery as a twenty-milestone team effort — or letting the twenty-milestone effort get away with the solo build's structure.

## 1. The tier table

| Tier | Files | For |
|---|---|---|
| Lite | `<project>/AGENTS.md`, `<project>/docs/design.md`, `<project>/docs/roadmap.md` with checkboxes, `<project>/docs/decisions/` | Solo, one phase, under ten features. The roadmap is the milestone. |
| Standard | v1's set plus `<project>/docs/CURRENT.md` and the linter | Most projects |
| Full | Standard plus more than one non-sketch phase, per-area design docs, evidence, profile optional docs | Multi-phase, multi-agent, or regulated |
| Minimal | `<project>/docs/` with no roadmap yet | A project mid-bootstrap, before the roadmap exists; the linter checks citations and placeholders only. A pin at `minimal` moves to `lite` the moment the roadmap is written — at `minimal` the roadmap is not parsed and its sketch placeholders become errors — and to the chosen tier at generation |

The linter runs at every tier (`tools/check_docs.py`); what it checks scales with the tier, detailed per tier below. The tier is auto-detected from the file layout, or pinned with the `tier` key in `<project>/docs/.check_docs.toml`; a value outside `minimal`, `lite`, `standard`, `full` is reported as `E012` and auto-detection is used instead, so a typo never silently disables checking.

## 2. Lite in detail

Lite carries three files: `<project>/AGENTS.md` (from `assets/templates/AGENTS-lite.md`), a single `<project>/docs/design.md`, and `<project>/docs/decisions/` for ADRs, beside the linter under `<project>/tools/`, its config, and `<project>/docs/OPEN-QUESTIONS.md`. Layered on top is `<project>/docs/roadmap.md`, written from `assets/templates/roadmap-lite.md`, which — uniquely at this tier — carries checkboxes directly under its one phase: there is no separate `<project>/docs/milestones/` directory, because the roadmap *is* the milestone. This fits a solo project with one phase and under ten features, where a full `<project>/docs/plans/` tree and generated indexes would be more process than the work needs.

At this tier the linter runs `E001`, `E002`, `E004`, and `E005`, and generates the decisions index only — it skips milestone and plan checks entirely, since there is nothing at those layers to check. A project is auto-detected as `lite` when `<project>/docs/milestones/` is absent (`tools/check_docs.py`, the `tier` key in `<project>/docs/.check_docs.toml`). A lite project never gets `<project>/docs/CURRENT.md`, so the generated decisions index is what marks its bootstrap as over: until `--fix` has written `<project>/docs/decisions/README.md`, a citation to a file not yet written is `W007`, and the Stop hook does not block; after it, the same citation is `E001`. The procedure for bootstrapping at this tier is `§6`. Neither the tracker mirror nor the project-build skill works at lite: both read milestone files.

## 3. Standard in detail

Standard is v1's whole set, plus `<project>/docs/CURRENT.md` and the linter, both new in v2: `<project>/AGENTS.md`, `<project>/CLAUDE.md`, `<project>/DOCS.md`, `<project>/README.md`, `<project>/docs/WORKFLOW.md`, `<project>/docs/GLOSSARY.md`, `<project>/docs/OPEN-QUESTIONS.md`, `<project>/docs/design/` (the design docs the profile lists, `references/profiles/<name>.md`), `<project>/docs/roadmap.md`, `<project>/docs/decisions/`, `<project>/docs/milestones/`, `<project>/docs/plans/`, and `<project>/docs/evidence/`, plus `<project>/tools/` holding the linter, its config in `<project>/docs/.check_docs.toml`, and the object templates under `<project>/tools/templates/`. A standard roadmap carries one phase, `P1`, and may sketch what comes after it; a second phase that is `active` or `done` is what makes a project full. This is the tier most projects land on: enough structure to survive several months and more than one contributor, with `<project>/docs/CURRENT.md` bounding read cost (`references/core/long-horizon.md §7`) and `tools/check_docs.py` catching drift that used to be caught by nobody.

## 4. Full in detail

Full adds what a project needs once it outgrows a single sequence of work: phases, each with its own exit criteria stated in the roadmap (`references/core/layers.md §1`, `references/core/long-horizon.md §2`); per-area design docs under `<project>/docs/design/<area>/`, written when each phase becomes `active` rather than all at bootstrap (`references/core/long-horizon.md §3`); evidence linked from every milestone's exit rather than kept informally; and whichever of the chosen profile's optional docs (`references/profiles/<name>.md`) the project has actually put to use. This is the tier for multi-phase work, more than a couple of agents in parallel, or anything regulated enough that "we measured it" needs a citable record.

The linter runs every standard-tier check at full, plus the phase rules (`E016`: one phase `active` at a time, an active phase states its `**Exit:**`, a `done` phase holds only `done` or `dropped` milestones). A project is auto-detected as `full` once its roadmap carries two or more phases that are not `sketch`; pin `tier = "full"` in `<project>/docs/.check_docs.toml` to get the phase rules from the first session.

## 5. Promotion rules

Lite promotes to standard when the roadmap passes ten features, or when a second person or agent joins the project — either one means the informal roadmap-as-milestone stops being enough to coordinate on. Standard promotes to full when a second phase is planned, or when one of the profile's optional docs becomes load-bearing rather than aspirational. A project on the `game` profile is the exception: its size fixes its tier, even when it has several phases (`references/profiles/game/planning.md §1` and its §7). So is a project with full planning on request: its tier stays (`references/core/long-horizon.md §1a`).

Promotion is one feature, not a rewrite: run the relevant templates to generate the files the new tier adds, move the existing checkboxes into their proper home (lite's roadmap checkboxes into real milestone files, for example), and run `python tools/check_docs.py --fix` to regenerate the indexes and confirm nothing the new tier expects is missing.

## 6. Bootstrapping at lite

The bootstrap procedure (`SKILL.md §1` through `§3`) runs as written with the differences below, and these five steps replace its generation and first session.

1. **One design doc.** `<project>/docs/design.md`, in one session behind one gate: the profile's
   primary design doc, with the data model and the architecture as numbered sections of it and
   the Decisions section and open-questions pointer of `SKILL.md §3`, part (b) at its end. The example instance is
   still written in that session. Whatever else the profile lists at bootstrap becomes a section
   here or waits for promotion.
2. **The roadmap carries the checkboxes.** Write `<project>/docs/roadmap.md` from
   `assets/templates/roadmap-lite.md`: one phase, its measurable exit, and one checkbox line per
   feature, ordered so the first can start at once. No milestone IDs and no sketches. The gate
   is the roadmap's (`SKILL.md §3`, part (c)); the pin in `<project>/docs/.check_docs.toml`, where there is one, stays `lite`.
3. **Generation.** Copy `assets/templates/AGENTS-lite.md` to `<project>/AGENTS.md` and
   `assets/templates/CLAUDE.md` beside it, `scripts/check_docs.py` to
   `<project>/tools/check_docs.py`, `assets/templates/check_docs.toml` to
   `<project>/docs/.check_docs.toml` with the tier pinned `lite`, `assets/templates/adr.md` to
   `<project>/tools/templates/adr.md` and `assets/templates/decisions-AGENTS.md` to
   `<project>/docs/decisions/AGENTS.md`. Then the generation steps of `SKILL.md §4`: 2a (line endings, ignores), 3 (tokens,
   an existing README or `AGENTS.md`) and 4a (the ADR backfill) as written. Nothing else is
   generated: no docs map, workflow file, glossary, milestone files, plans or evidence folder.
   `<project>/docs/OPEN-QUESTIONS.md` is always there, since the agent instructions and the
   roadmap both send questions to it: copy `assets/templates/OPEN-QUESTIONS.md` if no question
   has arisen yet, and have each row's *Blocks* name the roadmap line it blocks.
4. **Lint.** From the project root, `python tools/check_docs.py --root . --fix`. At lite it
   writes one file, `<project>/docs/decisions/README.md`, and that file is what tells the linter
   and the Stop hook that generation has run: from then on a citation to a missing file is an
   error, not `W007`.
5. **End.** Commit, and end with the review-gate line for `<project>/AGENTS.md` and the roadmap,
   the Stop hook question of `SKILL.md §4` step 2, and the ADRs awaiting acceptance. Offer neither the
   tracker nor the project-build skill: both need milestone files. On the user's reply, open the
   pull request (`SKILL.md §1a`) and end with the session report, naming the roadmap's first unticked line
   as what comes next. There is nothing to claim: at lite a feature is done when its line is
   ticked on its evidence.
