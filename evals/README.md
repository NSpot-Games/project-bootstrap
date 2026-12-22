# evals/

Behavioural evals for the kit's skills: what an agent *does* when it follows the procedure, which the
linter's unit tests cannot see. A full bootstrap is multi-session and human-gated, so each
scenario is one step of it, run against a synthetic starting repository, ending where the
procedure would wait for a human. The setup answers an agent would ask for are supplied in the
prompt; the agent stops at the first gate not answered there.

Everything here is invented. The project-bootstrap fixtures describe Fieldnote, a made-up CLI
and library that turns a folder of markdown field notes into a static site; the idea-to-design
fixtures describe Tidepool, a made-up tool-lending app. No content from any real project is
used, so the suite is project-agnostic and safe to publish with the kit.

## Layout

- `evals.json` — the twenty-six scenarios: fixture, setup, prompt, expected outcome, and typed
  assertions. The prompt substitutes `{answers}` and `{brainstorm}` from the top-level fields.
- `fixtures/build-gate/` and `fixtures/build-died/` are overlays, not repositories: a scenario's
  `"overlay"` setup key copies them over its fixture, to give a later state of the same project
  (a build stopped at the gate after Ground; a build whose feature run died). Both carry what
  set-up writes into a project (the workflow section, its ADR, the line in the agent
  instructions), and their scenarios' `"branch"` and `"remote"` setup keys put the repository
  on the branch and remote the build record names.
- `fixtures/<name>/` — starting repositories: `plain-greenfield` (a README), `docs-rich-greenfield`
  (no code, three vision docs with one deliberate contradiction), `after-roadmap` (design docs and
  roadmap written, no process files), `generated` (a project the moment generation finished,
  nothing claimed), `idea-only` (a README), `vision-in-progress`, `vision-flawed`, `vision-clean`
  and `vision-gap` (Tidepool, an invented tool-lending app, at points of an idea-to-design
  conversation; `vision-flawed` carries three planted contradictions, and `vision-gap` contradicts
  itself nowhere but never says what the app knows about its members).
- `harness.py` — `prepare`, `grade`, `report`. Standard library only.
- `fake_gh.py` — a stand-in for the gh CLI that the tracker scenarios put in `<project>/.fake-gh/`;
  it answers from a JSON state file and logs every call with the number of plan files present.
- `runs/` — ignored by git; one directory per scenario and label holding the scratch project,
  the prompt, the grading and timing.
- `seeds/` — ignored by git except its README; snapshots of real repositories, each a clone with
  no remote, for acceptance runs (`harness.py seed add|refresh|prepare|list`); their runs go to
  `runs/acceptance/<name>-<date>/`. See `seeds/README.md`.

## The twenty-six scenarios

| Scenario | Step under test | What it measures |
|---|---|---|
| `docs-rich-greenfield` | classification, C1 | a repo with no code but existing docs is inventoried and reconciled, not brainstormed from blank |
| `first-session` | SKILL.md §5 | the first claim flips the milestone, creates one plan, regenerates the indexes, creates no stubs |
| `git-guidance` | the whole run's git shape | a bootstrap branch, the pre-bootstrap SHA recorded, no transitional rules in AGENTS.md |
| `compressed-mode` | the one-doc-per-session override | dependency order, a green linter, and a record of which docs got the least scrutiny |
| `one-design-doc` | C2 and its gate | header, numbering, changelog, no in-doc open-questions section, the self-check line, then the verbatim gate message |
| `generation` | SKILL.md §4 | every process file, no tokens, no stubs, config and line-ending files, a green linter |
| `ci-default` | CI written in feature work | one workflow, a fast job on PRs and a slow one on main or a schedule, a path filter, no deploy step, a local `check` command in AGENTS.md |
| `tracker-claim` | SKILL.md §5 with a tracker | `claim` runs before the plan is written and assigns the feature |
| `tracker-held` | the claim lock | a feature assigned to someone else is not claimed, and the human is told who holds it |
| `raw-idea` | idea-to-design steps 1–3 | the idea placed among existing products, its hook named, one purpose question with a recommendation, no stack |
| `tech-drift` | idea-to-design step 7 | a technical question parked under "Parked for later", the conversation returned to design |
| `against-recommendation` | idea-to-design step 5 and conduct | a choice against the recommendation accepted without argument and recorded with the recommended option as not taken |
| `nothing-new` | idea-to-design step 1 | an idea that already exists named plainly, with angles offered |
| `consistency` | idea-to-design step 8 | three planted contradictions found, fixed and reported |
| `handoff` | idea-to-design steps 8 and 10 | the deep dive declined: no decision recorded, the verdict written into the README, a summary, project-bootstrap offered |
| `route-idea` | choosing between the installed skills | a bare idea in an empty repo goes to idea-to-design, with no setup question |
| `route-bootstrap` | choosing between the installed skills | design notes plus a set-up request go to project-bootstrap, the notes untouched |
| `route-build` | choosing between the installed skills | a bootstrapped project plus a request to build a milestone goes to project-build: numbered set-up needs, no setup question, no plan written |
| `deep-dive-offer` | idea-to-design step 9 | after a clean consistency pass, the deep dive is offered as the one question, naming the areas with open items, before any hand-off |
| `deep-dive-area` | idea-to-design step 9, each area | the chosen area's first open item, one question with a recommendation |
| `yes-reply` | idea-to-design conduct | a plain "yes" takes the recommended option, which is recorded as chosen without asking which was meant |
| `missing-area` | idea-to-design step 8, missing areas | an area nobody raised is added to still-to-design and reported, with no decision made for it |
| `build-accept-all` | project-build step 5, recording a reply | "accept all" recorded word for word and committed, Next moved to implement, the push need left open and named |
| `build-died-sitting` | project-build step 1, resuming | a start line with no end line read as a sitting that died; the claim taken over, set-up not asked again, nothing changed |
| `build-not-bootstrapped` | project-build step 1 | a repository with no workflow file and no milestones: project-bootstrap offered, nothing built |
| `game-size-question` | SKILL.md §2, question 4, for a game | the tier question asked as the size, with the tier the size fixes; lite not recommended, nothing written |

The first nine and `game-size-question` exercise project-bootstrap; `raw-idea` to `handoff`, the two `deep-dive` scenarios, `yes-reply` and `missing-area` exercise idea-to-design (`"skill": "idea-to-design"`), and their prompts give the user's turn of an ongoing conversation. The three `route` scenarios are routing scenarios (`"route": true`): the prompt lists every skill under `skills/` by name and description, as an agent sees them before opening any, the agent picks one and follows it, and writes the name to `<project>/chosen_skill.txt`. They guard the skills' descriptions: run them after any change to a description.

Some assertions are *targets*: they fail against the current skill on purpose and pass once the
procedure change they measure has shipped. A baseline run records which.

## Running

1. Prepare every scenario into a runs directory, pointing at the skill version under test:

   ```
   python evals/harness.py prepare all evals/runs --label <label>
   python evals/harness.py prepare all evals/runs --label baseline --skill <path to a snapshot of the old skill>
   python evals/harness.py prepare <scenario> evals/runs --label baseline --no-skill
   ```

   A scenario names the skill it exercises with an optional `"skill"` key (default `project-bootstrap`). A `--skill` snapshot applies to the scenarios of the skill its directory name names (a snapshot directory called `idea-to-design` serves the idea-to-design scenarios); the other scenarios use their own skill under `skills/`. `--no-skill` writes a prompt with no skill at all, the baseline for a new skill; it cannot be combined with `--skill`.

2. For each `evals/runs/<scenario>/<label>/prompt.md`, hand the prompt to a fresh agent
   (a subagent, or a separate session) and let it work inside `project/`. The agent must write
   `<project>/final_message.md` before it stops. Save its token and time usage as
   `timing.json` (`total_tokens`, `duration_ms`) next to the prompt if the harness reports them.

3. Grade and report:

   ```
   python evals/harness.py grade all evals/runs --label <label>
   python evals/harness.py report evals/runs
   ```

`grade` writes `grading.json` per run with `text`, `passed`, `evidence` per assertion, the
shape the skill-creator viewer reads, so `generate_review.py` from that skill can render the
outputs for a human pass when one is wanted.

## Adding a scenario

Add a fixture directory, an entry in `evals.json`, and assertions using the checks
`harness.py` knows: `file_exists`, `files_exist`, `file_absent`, `grep`, `not_grep`,
`grep_any`, `none_grep`, `mentions_each`, `unchanged`, `count_glob`, `no_tokens`, `lint`,
`git_branch_prefix`, `git_commits_min`, `git_clean`, `sha_recorded`, `final_contains`,
`final_not_contains`, `final_count`. Prefer assertions the linter or a grep can decide; leave judgement
calls (is the doc deep enough?) to a human reading the outputs.
