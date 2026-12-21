# Profiles

A profile chooses which design docs a project writes, what its templates call things, its default tier, what "example instance" and "evidence" mean for it, and what its first milestone nearly always does. Everything else — doc kinds, layers and IDs, tiers, lifecycle, long-horizon rules, parallel-agent rules, adoption — is shared machinery in `references/core/` that every profile sits on top of unchanged.

## 1. How to pick

Pick by asking what the project's central artefact is — the one thing that, if you got it right, the rest follows:

| The central artefact is... | Profile |
|---|---|
| A game: something played, from a puzzle on a phone to a shared world; also the question whether a game would be fun | `references/profiles/game.md` |
| Authored data that is read or run, not played — itineraries, interactive fiction, procedural content, a level editor on its own | `references/profiles/data-driven-product.md` |
| Tenants and the journeys they take through a shared product | `references/profiles/web-app-saas.md` |
| A public API surface other code calls | `references/profiles/library-sdk-cli.md` |
| Datasets and the metrics computed over them | `references/profiles/data-ml.md` |
| Environments and the SLOs they must hold | `references/profiles/infra-platform.md` |
| A question worth answering before committing to build anything, unless it is about a game | `references/profiles/research-prototype.md` |
| A curated body of entities with provenance — a guide, directory, catalogue, registry | `references/profiles/curated-directory.md` |

If a project genuinely straddles two of these, pick the one that matches phase 1's central artefact and revisit at the next phase's design docs (`references/core/long-horizon.md §3`) — a profile choice is not permanent, but changing it mid-phase means redoing whichever design docs the new profile calls for and the old one didn't.

## 2. What every profile shares

A profile plugs into machinery it does not redefine:

- **Document kinds** (`references/core/doc-kinds.md`) — design, decision, direction, progress, reference, and the rules that keep each trustworthy.
- **Layers and identifiers** (`references/core/layers.md`) — phase, milestone, feature, plan, and their ID rules. `M<n>` and `M<n>-<nn>` never change meaning between profiles; only the word a profile's templates use for "milestone" or "feature" in prose might.
- **Tiers** (`references/core/tiers.md`) — Lite, Standard, Full. A profile names a default; the project can still promote or start elsewhere, except on `game`, whose size fixes the tier (§4).
- **Lifecycle** (`references/core/lifecycle.md`) — Ground, Brainstorm, Plan, Execute, Close, and the escape hatches (spikes, small changes).
- **Long-horizon rules** (`references/core/long-horizon.md`) — the rolling wave, phase exits, and when per-area design docs get written.
- **Parallel agents** (`references/core/parallel-agents.md`) — claiming, generated files, per-milestone plan directories.
- **Adoption** (`references/core/adoption.md`) — greenfield and brownfield procedures; `references/core/adoption.md §1`'s C0 step is where the tier and profile get decided.

## 3. The seven-section contract

Every profile file (`references/profiles/<name>.md`) carries exactly these seven numbered `## ` sections, in this order, and no others — `references/core/adoption.md` and `SKILL.md` point at them by number, so the order and count are fixed:

1. **Fits when** — one or two sentences on the kind of project this profile suits.
2. **Design docs** — a table: file, section outline, written at bootstrap or at phase start (`references/core/long-horizon.md §3`). The `game` profile adds a size column, and writes its docs in pass one, which is the bootstrap, or in pass two, the planning milestones after the prototype's verdict (`references/profiles/game/planning.md §5`).
3. **Vocabulary** — a table: the word the templates use → the word this profile's projects use instead.
4. **Example instance and evidence** — what a complete example instance is for this profile, and what counts as evidence at a milestone's exit.
5. **Default tier and M0** — which tier (`references/core/tiers.md §1`) a project on this profile starts at, and what its first milestone (`M0`) nearly always does.
6. **Suggested non-goals** — categories of work this kind of project tends to over-build early; a starting point for the design doc's non-goals section, not a mandate.
7. **Profile-specific lessons** — lessons for bootstrapping this kind of project, in the spirit of `references/core/lessons.md` but specific to this profile.

An outline in section 2 lists what is specific to the doc. Whatever it lists, every design doc also ends with the Decisions section and the open-questions pointer that `references/core/doc-kinds.md §3` requires, and the profile's example instance carries a README with a numbered *Gaps* section (`SKILL.md §3`).

## 3a. Composing profiles

A project may borrow one doc from another profile when its subject genuinely needs it — a data-driven product that keeps reader accounts borrows `<project>/docs/design/security-and-privacy.md` from `references/profiles/web-app-saas.md`. The rules: borrow whole docs, not sections; the borrowed doc keeps its own profile's outline; list it in `<project>/DOCS.md §1` with the profile it came from; and write the composition on the `**Profile:**` line of `<project>/AGENTS.md` as `<profile> plus docs/design/<doc>.md from <profile>` — the doc's full project path, never a bare filename, which the linter would read as a citation — so the next reader knows which outline governs which file. If a project borrows two or more docs, the profile is probably wrong — pick again before writing more. A `game` project borrows neither a server nor a security document: from its `online` size up it writes its own, and at `small` and `mid` what it stores or sends about its players is a section of its architecture doc.

## 4. Profiles at a glance

| Profile | Fits when | Default tier |
|---|---|---|
| `references/profiles/game.md` | Something is played | Standard or Full, by size |
| `references/profiles/data-driven-product.md` | Authored data, read or run and not played, drives a runtime | Standard |
| `references/profiles/web-app-saas.md` | Tenants and journeys through a shared product | Standard |
| `references/profiles/library-sdk-cli.md` | A public API surface other code calls | Standard |
| `references/profiles/data-ml.md` | Datasets and metrics over them | Standard |
| `references/profiles/infra-platform.md` | Environments and the SLOs they hold | Standard |
| `references/profiles/research-prototype.md` | A question worth answering before building | Lite |
| `references/profiles/curated-directory.md` | Curated entities with provenance, a public site and a curation tool | Standard |

The `game` profile also takes a size, which fixes its tier, its documents and its first milestone (`references/profiles/game/planning.md §1`).
