---
name: project-bootstrap
description: Bootstrap a new project or adopt an existing one into the docs-as-contract workflow. Use when the user says "bootstrap a project", "set up docs for this repo", "adopt the bootstrap kit", or pastes BOOTSTRAP.md.
license: MIT
compatibility: Requires Python 3.11+ for scripts/check_docs.py
metadata:
  author: NSpotGames
  version: "2.20.1"
---

# Project Bootstrap

Runs the greenfield, docs-first or brownfield adoption procedure as a guided conversation:
classify the project, ask the setup questions, write the design docs one per session with a
human review gate after each, generate the process files, run the linter, and open the first
session. Follow the sections below in order; do not skip ahead to generation before the docs it
depends on exist.

Every file this skill names lives inside its own directory: rules in `references/core/`,
profiles in `references/profiles/`, templates in `assets/templates/`, the linter in
`scripts/check_docs.py`. Paths are relative to the skill root, so the skill works when installed
on its own. Paths written `<project>/...` are in the project being bootstrapped. Inside the
project's own docs, cite root-relative paths (`docs/design/<name>.md §N`); the linter resolves
them from the project root. A project doc never cites a kit file (a reference, a profile, this
file): those paths resolve only while the kit sits beside the project and break everywhere
else. Say what the kit says, in prose.

## 1. Announce and classify

Look at the target repository and say which of these it is, per `references/core/adoption.md §3`:

- **Greenfield** — an empty repository, or one with nothing but a README: no code, nothing to
  recover, no thinking written down yet.
- **Docs-first** — no code, but the repository already carries thinking: vision notes, research,
  specs, journals, a notes file. Any written thinking counts, however small; a six-line notes
  file is docs-first. A vendored design reference — mock-ups, tokens, component source the
  repository itself calls a reference and not a dependency — is not code for this purpose. Say
  so in those words ("docs-first: no code, existing docs under
  `<project>/docs/vision/`" or wherever they are), because the brainstorm step changes shape.
- **Brownfield** — any repository with real code in it, even rough or partial, or with code but
  no docs.

Before classifying, check whether a bootstrap is already under way (§1b); if one is, resume it
and ask nothing of §2 again. Every path runs §1a and §2 first. Greenfield then follows
§3 through §5. Docs-first runs §6a in place of §3(a) and continues with §3(b) onward. Brownfield
follows §6. A project whose tier is lite follows §5a in place of §4 and §5. The first setup
question may follow the announcement in the same message.

If the repository is greenfield and the person brings only an idea — nothing written down beyond
a sentence or two — offer the idea-to-design skill first, in one line, when it is installed: it
turns the idea into a design in `<project>/docs/vision/`, which this procedure then reads as a
docs-first project. Ask nothing else in that message. If they decline, continue here.

## 1a. Record the starting point in git

The bootstrap is reviewable as one diff and reversible with one command because it lives on its
own branch, starting from a commit that captures the repository as it was:

1. If the repository has no commits, `git init` and commit what is there as
   `pre-bootstrap: the repository before the docs-as-contract bootstrap`.
2. Record `git rev-parse --short HEAD` now. Create `bootstrap/<codename>` from it as soon as the
   codename is known (§2, question 1); nothing is written to disk before then, so nothing is
   lost by waiting. The first commit on the branch, whatever it contains — in docs-first it is
   the rename-and-relink commit of §6a — names the SHA in its subject (`bootstrap: starting from
   <sha>`), so the starting point survives even if the branch is squashed, and carries
   `assets/templates/gitattributes` as `<project>/.gitattributes` if the project has none, so
   no commit before generation mixes line endings. Its body lists C0's five answers, so a
   later session can read them back (§1b).
3. Commit after every step that ends in a file: one commit per design doc, one for the roadmap,
   one for generation, one for the first claim. Open one pull request when §5 is reached, or at
   §4 step 6 when the user takes the build offer made there; with no remote configured, say so
   in one line and leave the branch for the user.
4. Never write a rule about the bootstrap branch into `<project>/AGENTS.md` or
   `<project>/docs/WORKFLOW.md`. The branch expires at merge; a rule about it would outlive it.
   If the user asks for such a rule anyway, add a row to `<project>/docs/OPEN-QUESTIONS.md` to
   remove it at merge.

The linter knows the bootstrap is running because `<project>/docs/CURRENT.md` does not exist
yet (at the lite tier, because the generated decisions index does not): until then a citation to a project file that a later step will create — a design doc, the
example instance's folder, a milestone file — is a warning (`W007`), not an error. Cite the real path the procedure will create; do not angle-bracket it.
A doc the profile schedules for a later phase is different: it is not created by the bootstrap,
so name it in prose until it exists. Before the project has its own linter copy, run the kit's
read-only after each commit (`python <skill>/scripts/check_docs.py --root <project>`); never
`--fix` before generation. In docs-first, that read-only run would drown in frozen history, so
the relink commit (§6a, step 2) already carries `<project>/docs/.check_docs.toml` from
`assets/templates/check_docs.toml`: the history folders in `citation_exclude`, any vendored
bundle in `exclude`, and the tier pinned `minimal`. The pin follows the files — `lite` in the
roadmap commit, the chosen tier at generation — because a pin behind the files reports every
sketch as a placeholder and a pin ahead of them checks files that do not exist.

## 1b. Where the bootstrap stands

A bootstrap takes several sessions, and the scratch list (§2) is a file outside the repository
that a later session may not have. So the repository itself must be enough to resume from:

- **Commit bodies carry what no file holds yet.** The first commit on the bootstrap branch lists
  C0's five answers and, in docs-first, the classification of §6a step 1. The roadmap commit
  lists the exits and the feature lines agreed at its gate (§3(c)). Everything else the scratch
  list holds is already in a file by the time it is committed: the brainstorm's decisions in the
  primary design doc's Decisions section, the open questions in their file.
- **Every session starts by looking.** If a `bootstrap/<codename>` branch exists and generation
  has not run (no `<project>/docs/CURRENT.md`; at the lite tier, no
  `<project>/docs/decisions/README.md`), the bootstrap is under way. Check the branch out, read
  its commit bodies (`git log --format=%B <starting sha>..HEAD`) and the design docs it holds,
  rebuild the scratch list from them, and say in one line which step is next: the profile's next
  design doc, the roadmap, or generation. What cannot be read back — a brainstorm that ended
  before its first design doc was committed — is asked for once, as one message.

## 2. C0: five questions, one at a time

Ask these one per message, in this order, and wait for the answer before asking the next.
Record each answer in a scratch list — a file outside the project, never inside it; write
nothing to disk in the project yet.

1. **Name and codename.** What is the project called? Propose the name an existing README
   gives, if there is one. The codename is a kebab-case slug used for the branch
   (`bootstrap/<codename>`) and the primary design doc (`docs/design/<codename>-design.md`).
2. **Naming convention.** Recommend kebab-case, unnumbered — numbered prefixes look tidy and
   then break every cross-reference the first time something is reordered.
3. **Example location.** Where will the example instance live? Recommend `<project>/cases/<id>/`
   when instances are named things (a tenant, a garden, a level, a customer) and
   `<project>/fixtures/` when they are anonymous samples. `<id>` is a kebab-case name for the
   instance; when the real one is anonymised, invent a plausible one. The instance is written in
   the schema's native format when the data model names one (CSV, SQL, YAML); otherwise one
   JSON file per collection plus a manifest listing them, which also fits an ORM's models. It
   carries a README stating where it came from, with a numbered *Gaps* section (see §3(b)), and,
   when the project imports data, the source the import reads (the spreadsheet sheets as CSV)
   beside it, so the import journey can be exercised; the architecture doc will cite the folder.
4. **Tier.** Recommend one from `references/core/tiers.md`, based on scope: solo, one phase,
   under ten features suggests lite; most projects land on standard; multi-phase, multi-agent,
   or regulated suggests full. No feature list exists yet: estimate from whatever notes or
   requests exist, and default to standard when nothing does. Say what lite leaves out when
   recommending it: no milestone files, no plans, no generated current-state file, no tracker
   and no build runs by the project-build skill until the project is promoted (§5a).
5. **Profile.** Read the candidate in `references/profiles/README.md §1`, then the profile file
   itself, and recommend it naming the design docs it writes at bootstrap and what its M0 does.

Do not write any file until all five are answered. The technology stack, hosting and runtime
are not setup questions; they are brainstorm decisions (§3(a)).

## 3. Brainstorm, design docs, roadmap — one document per session

This section runs C1 through C8 of `references/core/adoption.md §1`, one session per step
below, in order.

**(a) Brainstorm (C1).** Hold this as its own session, with no file written: what the project
is, who it's for, what's hard, what the real alternatives are, what will not be built. Push on
the hardest technical constraint early, and settle the stack before the session ends —
language, runtime, hosting, the one or two libraries the architecture doc will commit to — since
that doc cannot be written without them and should not invent them. End the session with a list
of decisions made and questions left open, held in the scratch list alongside C0's answers.

The user may batch: answer several questions in one message, or ask to close the brainstorm and
write the first design doc in the same session. Do so; one design doc per session still holds.
The user may delegate ("take your recommendation"): record each recommendation as a decision
marked *recommended, not confirmed* in the Decisions section of the doc that rests on it
(§3(b)), and put every one that a wrong guess would make expensive to change into
`<project>/docs/OPEN-QUESTIONS.md` with the user as owner.

**(b) Design docs (C2 through C7), one per session.** State the rule and the reason to the
user: this skill writes at most one design doc per session, because a one-shot bootstrap that
writes several docs back to back produces shallow docs — each later one gets less scrutiny
than the last. Write the docs the chosen profile calls for (`references/profiles/<name>.md`),
phase 1 only, in the order the profile lists.

The example instance (C4: the profile's seed fixture, golden example or worked instance) is
written in the session of the doc it belongs with — the data-model doc for most profiles —
before that doc is finished, so the gaps it exposes are folded in while the doc is open. Where
the profile gives the instance a design doc of its own (a walkthrough), that doc and the
instance folder are one session, and the data-model doc follows in the next, folding the gaps
the README lists. Every gap goes into the instance README's numbered *Gaps* section, marked
*folded*, *held for M0*, or both when the model change is folded and the policy behind it is
held; the data-model doc points at that section, and the held ones are copied into M0's notes
at generation (§4, step 4). Fold the clear gaps at once; hold the ones that need a decision. A gap
found before the data-model doc exists is marked *to fold* until that doc folds it, and the
data-model doc states each held gap's interim behaviour — what the model does until M0 decides. When
the real instance cannot be obtained at bootstrap, or the project's own rules forbid real data
in an example, write a constructed stand-in in the actual schema, say so in its README, mark
every invented value so it cannot be taken for a real one (reserved example domains,
impossible dates, all-zero identifiers — the README states the convention), include the
related records the walkthrough cannot be read without, and make replacing it with the real
one an M0 feature. The README's *Gaps* section is a numbered heading, so a gap is cited as
`§N`. Any script that generated the instance stays out of the project unless it becomes a tool.

Every design doc, whatever its profile outline says, ends with two things before its changelog:
a numbered *Decisions* section listing the decisions the doc rests on — each marked *owner*,
*recovered* (from pre-bootstrap history, with the date) or *recommended, not confirmed* — and
the one-line pointer to the open-questions file (`references/core/doc-kinds.md §3`). The
primary design doc's Decisions section is where the brainstorm's decision list is written down;
the ADR backfill (§4, step 4a) reads these sections and nothing else. A value the bootstrap
chooses alone while writing — a budget, a due date, a retention period, an invented name — is a
decision like any other: it is marked *recommended, not confirmed*, and only a choice that would be expensive
to change gets an open-questions row and a line in the gate message. When a decision taken in
a later session contradicts an earlier doc, edit the earlier doc in the same commit, with a
changelog line naming the decision; a design doc is never left saying something the project has
decided against. When a later doc extends the schema, the data-model doc and the example
instance change in the same commit too, and the instance README gains a numbered gap for it.
An edit to a doc that has passed its gate is named in the next gate message when it changes a
decision; any other edit — wording, a schema extension, a reordered step — needs only its
changelog line. A contradiction the bootstrap finds between two of its own reviewed docs is put
to the user like any other contradiction.

A design doc never carries an open-questions section. Every question goes to
`<project>/docs/OPEN-QUESTIONS.md` — create it from `assets/templates/OPEN-QUESTIONS.md` the
first time a question arises, before generation — and the doc carries one line pointing there
(`references/core/lessons.md §1`, lesson 5). A question inside a doc is the one place nobody
looks for it again. Editing that file alongside a design doc is normal; commit them together.
When a doc depends on a question still open, ask once; if no answer comes, write the doc on a
stated assumption, name it in the doc's first paragraph and its Decisions section, and move the
row's *Needed by* to the first thing the assumption would make expensive to change. A row the
user decides during the bootstrap is not deleted at once: mark it *decided* with the answer, so
the ADR backfill (§4, step 4a) writes its ADR and deletes the row then. Before the roadmap
exists, *Blocks* names the design doc that needs the answer, or the event that does ("the
first deployment") when no doc depends on it; a decided row keeps its question and says
*decided: <answer>* in *Needed by*. §4 step 4 rewrites every row to milestone and feature IDs
once they exist.

After finishing each doc, run the self-check of `references/core/doc-quality.md §1` on it: fix
what the brainstorm or an earlier doc already settles, write a conventional default as a
decision marked *recommended, not confirmed*, and send what is the owner's to
`<project>/docs/OPEN-QUESTIONS.md` (`references/core/doc-quality.md §4`). Commit, then stop and
post two lines and nothing after them: the self-check's result as one line of counts
(`references/core/doc-quality.md §5`: "Self-check: 3 fixed, 1 recommended (§7.2), 1 open
question.", or "Self-check: nothing found."), then exactly:

> Review `<path>`. Say 'next' to continue or tell me what to change.

The self-check asks the user nothing and never stands in for their review. Do not start the next
doc, or move on to the roadmap, until the user replies.

**(c) Roadmap (C8), its own session.** Decide phase 1's exit, then the current and next
milestones' goals and measurable exits, each written so that someone who did not build the
milestone can decide it in one session (`references/core/doc-quality.md §3` gives the test and
examples); everything beyond those two is `sketch` — a goal sentence and nothing more. Write
`<project>/docs/roadmap.md` from `assets/templates/roadmap.md`. At the standard tier the roadmap
still carries `P1` as its one phase and sketches anything after it; a single non-sketch phase is
how the linter tells standard from full.

Decide the current and next milestones' feature lines here — ID and title — ordered so that
`M0-01` is claimable at once (no open-question row blocks it), three to ten per milestone
(`references/core/layers.md §5`). A feature may be any work its exit needs — a user test, timed
runs, labelling an evaluation set — not only code. The roadmap holds only goals, so the exits and
the feature lines live in the scratch list and in the roadmap commit's body (§1b) until
generation writes them into the milestone files; list them in the gate message, so the user
reviews them now.

The template's sketched second phase stays as it ships, its milestone taking the next free ID
after the first phase's sketches — the template's `M2` and `M3` are placeholders, and IDs never
restart. When the source names more — a build order, later phases from the history — add a
sketch per named milestone or phase, one goal sentence each, IDs in order; a sketch costs a line
and holds the name until its phase is active.

Then apply the same self-check and review gate as (b), the self-check reading the roadmap and
the exits in the gate message against `references/core/doc-quality.md §2` and `§3`: stop and
post the two lines above. Do not move on to generation (§4) until the user replies.

## 3a. Compressed bootstrap

When the user explicitly asks to finish in one sitting, the one-doc-per-session rule is
overridden, but not the reason for it: the later docs will get less scrutiny, and that fact
must be recorded rather than lost. In compressed mode:

1. Write in dependency order: the example instance (or golden example) before any doc that
   cites it; the profile's primary design doc before the surface, runtime or architecture docs;
   the roadmap last.
2. Post one review gate per group instead of per doc — one after the design docs, one after the
   roadmap — unless the user has also waived the gates, in which case post none and carry on.
   The self-check (§3(b)) still runs on every doc, gates or none; its counts go into the group's
   gate message, or into the message that ends the run.
3. Before generation, add one row to `<project>/docs/OPEN-QUESTIONS.md`: *Question* "Revisit
   `<the docs written last>`: written in a compressed bootstrap with the least review";
   *Blocks* the first milestone that depends on them; *Needed by* before that milestone starts.
4. In the message that ends the run, name which docs got the least scrutiny and point at that
   row. Every design doc written this way stays `draft`.

## 4. Generation

Once the brainstorm, phase 1's design docs, and the roadmap are all written and reviewed:

1. Copy the files `assets/templates/` provides for the chosen tier into the project;
   `references/core/tiers.md` lists which files each tier gets. Skip `assets/templates/CURRENT.md`;
   the linter writes that file. Copy the object templates `assets/templates/plan.md`, `assets/templates/plan-lite.md`,
   `assets/templates/milestone.md`, `assets/templates/adr.md` and `assets/templates/evidence.md`
   unchanged to `<project>/tools/templates/`; sessions copy and fill one each time they create a
   plan, a milestone, an ADR or an evidence file.
2. Copy `scripts/check_docs.py` to `<project>/tools/check_docs.py`, and
   `assets/templates/check_docs.toml` to `<project>/docs/.check_docs.toml` with the tier
   pinned, any history folders (docs-first, §6a) in `citation_exclude`, and any vendored
   bundle in `exclude`; in docs-first the file exists since the relink commit (§1a) and only
   its pin changes here. `<project>/tools/` is shared ground: the kit's files
   (`tools/check_docs.py`, `tools/templates/`, `tools/hooks/`) sit beside whatever tooling the
   project keeps there, the layout line in `<project>/AGENTS.md` names both, and the project
   never puts its own files under the kit's two subfolders. The Stop hook is the user's choice: ask once, in the gate message that
   ends this session, not as a stop in the middle of it. If they want the linter to run at the
   end of every session without being remembered, and the kit is not installed as a Claude Code
   plugin (which already runs it), copy `scripts/hooks/stop.sh` to
   `<project>/tools/hooks/stop.sh` and wire it as `scripts/hooks/README.md` shows.
   The tracker is the user's choice too, asked in the same gate message and only when the
   repository has a GitHub remote: "This repository has a GitHub remote. Create a
   GitHub Project and sync the milestones to it?" Nothing is created on GitHub before a yes
   (step 7).
2a. Copy `assets/templates/gitattributes` to `<project>/.gitattributes` if the project has
   none, and add `tools/__pycache__/` to `<project>/.gitignore` if it is not there, so the
   linter's LF output and a Windows checkout never produce a mixed-ending diff. Add any secrets
   file the design docs name (`.env`, a key file) to the same ignore list — the security doc
   where the profile has one, otherwise whichever doc describes configuration or hosting.
3. Substitute every `{{token}}` using the table in `assets/templates/README.md`; values come
   from C0's answers, the brainstorm's decisions, the design docs, and the roadmap just written.
   Before any code exists, `{{commands}}` is the linter command plus one line naming the
   milestone that adds the rest, and the `check` command among them — the one command that runs
   what CI's fast job runs (`references/core/economy.md §3`); `{{rule}}` and `{{deferred}}` may each expand to several lines.
   A template line written as an instruction ("one line per top-level entry", "note what is
   test-first") is replaced by the content it asks for, never kept. Cite design docs by their
   full path from the project root everywhere, including the layout section of
   `<project>/AGENTS.md`; a bare filename resolves against the citing file's folder and fails.
   If a README already exists, keep whatever it offered a human that the template does not — a
   reading order, related repositories, a per-version map — and add the template's three
   sentences (what it is, for whom, its current state) and its "Where things are" table to it,
   rather than replacing it. If an `AGENTS.md` already exists, keep every rule it states as a
   non-negotiable in the generated file, move any workflow it describes (branches, reviews,
   pull requests) into `<project>/docs/WORKFLOW.md` as an appended numbered section, as
   written, except that you drop any line that names the bootstrap branch (§1a, rule 4). Drop
   the rest of the old file, and record the merge as an owner decision that names every
   line dropped. `CLAUDE.md` becomes `@AGENTS.md` regardless.
   Seed the glossary's areas from the profile's vocabulary table and the design docs' section
   headings.
3a. In docs-first and brownfield, write the pre-bootstrap document classification into
   `<project>/DOCS.md §1`: one line per file, its class, and the design doc that supersedes it.
4. Create the milestone files for the current and next milestone from
   `<project>/tools/templates/milestone.md`, with the feature lines decided at the roadmap gate;
   the next milestone depends on the current one (`**Depends on:** M0`) unless the roadmap says
   otherwise; everything beyond stays `sketch` in the roadmap only. Fill `**Evidence of exit:**`
   with the path the evidence file will have under `docs/evidence/`, never a sentence; the linter
   warns (`W005`) until the file exists, which is the expected state. Copy the instance README's *held for
   M0* gaps into M0's notes. Rewrite every open-question row's *Blocks* and *Needed by* to the
   milestone or feature IDs that now exist. Add `<project>/docs/evidence/.gitkeep` so the empty
   directory is tracked. Create no plans: a plan is written at the Ground step of the session
   that claims its feature, never at generation.
4a. Backfill the ADRs. One per entry in the design docs' Decisions sections, from
   `<project>/tools/templates/adr.md`, dated today, with the source section under Related.
   Status follows who decided: a decision the owner made — in this bootstrap's conversation, or
   recovered from pre-bootstrap history — is `accepted`, with `**Deciders:**` "the owner" (or
   the note and its date, and `**Date:**` that date when the note has one, else `recovered`), because a human made it and
   asking them to re-decide it would be noise; a decision the bootstrap recommended is
   `proposed`, with `**Deciders:**` "bootstrap recommendation, not confirmed". Merge entries that
   stand or fall together into one ADR, even across docs; split an entry that carries two
   markers into one ADR per marker. A backfilled ADR's Context, Alternatives and Consequences
   are one or two sentences each, taken from the design doc that states the decision. Keep the filename to the number plus
   at most sixty characters, cut at a word. Delete every open-question row marked *decided* as
   its ADR is written. Fill the backfill table in `<project>/docs/decisions/AGENTS.md` from the
   same list.
5. From the project root, run `python tools/check_docs.py --root . --fix` and fix whatever it
   reports. `--fix` writes the four generated files before it checks, so a clean project passes
   on the first run; a warning about an evidence file not written yet (`W005`) is expected
   until the milestone closes. Open-question rows that block a later milestone do not appear in
   `<project>/docs/CURRENT.md` until that milestone is listed; that is by design.
6. Commit, then end the session with the review-gate line for `<project>/AGENTS.md` and the
   milestone files, the hook and tracker questions from step 2, and the ADRs awaiting
   acceptance. When the project-build skill is installed, the same message offers it in one
   line (at the standard and full tiers; it needs milestone files), as the other way to go on: building the first milestone as a build run, in place of
   §5's first session. §5 starts when the user replies, unless they took that offer: then the
   bootstrap ends here without §5's claim, because in a build run the claim belongs to the run
   that implements, and the user starts the build by asking for it.
7. On a yes to the tracker: `gh project create --owner <owner> --title "<Project>"` (the owner
   from the remote), `gh project link <number> --owner <owner> --repo <owner>/<name>`, copy
   `scripts/sync_tracker.py` to `<project>/tools/sync_tracker.py`, uncomment the `[tracker]`
   table in `<project>/docs/.check_docs.toml` with that owner and number, then run
   `python tools/sync_tracker.py sync` and commit the `(tracker: #N)` links it writes. The
   project's built-in "Item closed" workflow sets Done when a PR with `Closes #N` merges; say so
   in one line. A `gh` that is missing or not logged in is the user's to fix: name the command
   (`gh auth login --scopes project`) and carry on without the tracker.

## 5. First session

Open `<project>/docs/CURRENT.md` and claim `M0-01`. With a tracker, run
`python tools/sync_tracker.py claim M0-01` first: exit 3 means someone else holds it, so stop
and report who; exit 2 means the board was not reached, so claim in the repo and say so under
Needs from you; exit 1 means the board refused or answered wrong, so stop and report it. Then copy `<project>/tools/templates/plan.md` to
`<project>/docs/plans/M0/M0-01-<slug>.md`, set `**Status:** in progress`, add a session stamp
in the form `<project>/docs/WORKFLOW.md §3` gives (`- <date>T<hh>:<mm>Z — <agent> — <branch>`,
UTC; `<agent>` is the tool's name, `claude-code`, `codex`, and `<branch>` the branch you are on,
the bootstrap branch at this point), fill the header's design-doc and ADR citations and the
Objective, delete the template's placeholder task line, and leave Current state and Tasks for
the Ground step. The header's `**Branch:**` field names the feature branch the work will use
once the bootstrap has merged (`feat/M0-01-<slug>`), not the branch of the stamp. Append the plan's path to the feature line in
`<project>/docs/milestones/M0.md`, and — because this is the milestone's first claim — set `M0`
itself to `in progress` in the same edit (`references/core/parallel-agents.md §1`). Run
`python tools/check_docs.py --root . --fix` so `<project>/docs/CURRENT.md` shows the claim, and
commit. End with the session report `references/core/economy.md §4` orders, Needs from you
first. The bootstrap ends here; the feature's Ground step is the next session's work unless
the user says to continue. Follow `<project>/docs/WORKFLOW.md` from there.

## 5a. Lite tier

When C0's tier is lite, §1 through §3 run with the differences `references/core/tiers.md §6`
gives, and that section replaces §4 and §5: one design doc at `<project>/docs/design.md`, a
roadmap from `assets/templates/roadmap-lite.md` that carries the checkboxes, `<project>/AGENTS.md`
from `assets/templates/AGENTS-lite.md`, the linter, the ADR backfill, and nothing else — no
milestone files, no plans, no claim. Lite is for a solo project of one phase and under ten
features; if the feature list passes ten while the roadmap is written, say so and recommend
standard before going on. Offer neither the tracker nor the project-build skill at lite: both
need milestone files.

## 6. Brownfield variant

Follow the seven steps of `references/core/adoption.md §2`, in order: inventory;
reverse-engineer the architecture doc from the code; recover the data model and an anonymised
example instance; backfill ADRs from git history; write the design doc as a
vision-and-current-state document; build the roadmap from the issue tracker; generate, lint,
and open on a feature named "close the gaps the inventory found". Generation follows §4 steps
1 through 6. The same one-doc-per-session gate from §3 applies to every doc this variant
writes — stop after each one and post the review-gate message before continuing.

## 6a. Docs-first variant

Follow `references/core/adoption.md §4`. In outline:

1. **Inventory and classify** every existing document as *contract* (it becomes, or feeds, a
   design doc), *history* (a dated record of thinking: vision notes, journals, research;
   frozen, never edited, cited as history), or *external reference* (someone else's material).
   A pre-existing README is none of these: it is merged at §4 step 3. Research is history. A
   contract stays *contract* on its map line after its design doc supersedes it; one whose
   design docs belong to a later phase is superseded by nothing yet, and the line names the
   phase. Hold the classification in the scratch list; it is written into `<project>/DOCS.md §1`
   at §4 step 3a, in these three classes and no other.
2. **Fix names and inbound links first**, in one commit, if any file will be renamed or moved,
   so no later doc cites a path that then changes. History goes under `<project>/docs/history/`
   unless it already has a folder of its own, keeping each file's name unless it breaks the
   naming convention, in which case a kebab-case name for what the file is
   (`<project>/docs/history/first-conversations.md`, `<project>/docs/history/market-notes.md`),
   never a date prefix. A renamed file keeps its title even when the title repeats the old
   number: history is relinked, never edited. A plain-text mention of a moved file counts as an
   inbound link: relink it as a citation; the words around it may change only as far as the
   citation needs (a number becomes a path), never the sentence. This commit is the first on the
   bootstrap branch, carries the starting-SHA subject (§1a) and the linter config of step 5, and
   may share a session with step 3, since it writes no design doc.
3. **Reconcile instead of brainstorming from blank.** C1 becomes a reconciliation pass over the
   history: the decisions already taken (with their dates — an undated note's decisions take the
   note's commit date), the questions still open, and every contradiction between documents.
   Each contradiction is a decision the user makes before the design doc that depends on it is
   written; put them to the user one per message, hardest constraint first, as C1 would, unless
   the user batches. When the user takes your recommendation on a contradiction, the result is
   an *owner* decision, not a recommendation; a contradiction settled before `<project>/docs/OPEN-QUESTIONS.md` exists needs
   no row. With no contradictions, lead with C1's hardest technical constraint. Settle the stack here too, as §3(a) says.
4. **Derive, and say what supersedes what.** Each design doc is derived from the history with
   citations back to it, and its first paragraph states what it supersedes ("supersedes
   `<project>/docs/history/<file>.md` for <topic>"). History is never edited to match.
5. **Keep the linter off frozen prose.** History folders go into `citation_exclude` in
   `<project>/docs/.check_docs.toml`, written in the relink commit with the tier pinned
   `minimal` (§1a), so an anchor that no longer resolves in a dated note never forces a rewrite
   of the record. A folder that mixes contract and history is excluded whole. The questions the
   reconciliation leaves open go into `<project>/docs/OPEN-QUESTIONS.md` in the same commit or
   the next; the rule that the file travels with a design doc (§3(b)) applies once there is one.

Then continue with §3(b): the profile's design docs, one per session, each behind its gate.

**When the documents are a design from the idea-to-design skill** — a vision folder whose README
carries a hook, a purpose, pillars, a decided table, a still-to-design table, a verdict and a
"Parked for later" list — read each part for what it is, and say so in the announcement:

| In the vision folder | Here |
|---|---|
| The README and the area files | *contract*: they feed the design docs, which supersede them |
| The alternatives file | *history*: cited for why an option was not taken, never edited |
| Hook and purpose | the opening of the primary design doc |
| Pillars | carried into the primary design doc word for word; each is proposed as a non-negotiable rule at generation |
| The decided table | step 3's decisions already taken: *owner*, dated by the commit that recorded each |
| Still-to-design rows marked open | rows in `<project>/docs/OPEN-QUESTIONS.md`; a row that could change a decided rule is asked in step 3 |
| "Parked for later" | the agenda for settling the stack in step 3: each parked question is put to the user there |
| The verdict | its riskiest assumption and smallest version are proposed as M0's goal and exit at the roadmap gate; a verdict of "rework the hook" is put to the user before C0's second question |

## 7. What this skill never does

- Write more than one design doc in a single session, unless the user explicitly says to —
  and then only as §3a describes, with the least-reviewed docs recorded.
- Tick a box. Ticking happens in feature work, with verification evidence.
- Accept an ADR it wrote. An ADR the bootstrap recommends moves to `accepted` by human
  decision, never by this skill. An ADR that records a decision a human made — in this
  bootstrap's conversation, or in pre-bootstrap history — is written `accepted` (§4 step 4a),
  because the human decided it; the skill is recording, not accepting.
- Edit a generated file by hand (`<project>/docs/CURRENT.md`,
  `<project>/docs/milestones/README.md`, `<project>/docs/plans/README.md`,
  `<project>/docs/decisions/README.md`); only the project's `tools/check_docs.py --fix` writes
  those.
