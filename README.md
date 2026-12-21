# project-bootstrap

A bootstrap kit: docs, templates, and a linter that a software project copies in, or is pointed
at, so a human and their AI agents — Claude Code, Codex, others — share one set of design docs,
one workflow, and one source of truth for progress. It fits new projects and existing
codebases, solo weekend builds and multi-agent, multi-phase efforts, by picking a profile and a
tier instead of assuming one fixed shape of project.

The kit ships as three Agent Skills that follow the [Agent Skills](https://agentskills.io) layout:
`skills/idea-to-design/` turns a raw idea into a design, `skills/project-bootstrap/` turns a
design into a project, and `skills/project-build/` builds that project a milestone at a time;
project-bootstrap keeps its procedure in `SKILL.md`, its rules in `references/`, its templates in
`assets/` and its linter in `scripts/`. Install all three into your agent or just read them.

## Install

**Any agent, via the `skills` CLI** (Claude Code, Codex, Cursor, Gemini CLI, Copilot, Cline
and others):

```
npx skills add NSpot-Games/project-bootstrap
```

**Claude Code, as a plugin** (adds a Stop hook that runs the linter in projects built on the
kit):

```
claude plugin marketplace add NSpot-Games/project-bootstrap
claude plugin install project-bootstrap@project-bootstrap
```

A freshly installed plugin is not visible to the running session: run `/reload-plugins`, or
start a new session, before asking for the skill.

or `/plugin marketplace add NSpot-Games/project-bootstrap` and
`/plugin install project-bootstrap@project-bootstrap` inside a session.

**By hand:** clone this repo and copy `skills/idea-to-design/`,
`skills/project-bootstrap/` and `skills/project-build/` into your agent's skills directory (`.claude/skills/`,
`.agents/skills/`, `~/.codex/skills/`, or wherever it reads them). Or skip installing and hand your agent `BOOTSTRAP.md`.

## Use

**From an idea.** Tell your agent "I have an idea for …". `idea-to-design` places the idea among
what already exists and names what is new, asks what it is for, then settles every structural
decision one question at a time, each with a recommendation, writing each decision into
`<project>/docs/vision/` as it is made and every option not taken into
`<project>/docs/vision/alternatives.md`. It holds technology back until the design is agreed,
checks the whole design for contradictions at the end, then offers an optional deep dive —
refining each area's open content and numbers one by one, resumable across sessions — before
offering project-bootstrap as the next step.

**From a design or an existing repo.** Tell your agent to bootstrap the project. The skill
classifies the repo as greenfield or brownfield, asks five setup questions, writes the design docs one per session with a review
gate after each, generates the process files for the chosen tier, copies the linter into the
project, and opens the first session. Without a skill-aware agent, read `BOOTSTRAP.md` for the
idea in one page and follow `skills/project-bootstrap/references/core/adoption.md` by hand.

**Building a bootstrapped project.** Tell your agent to build the project, or its next
milestone. `project-build` runs one milestone per run as three sittings in separate contexts, so
that the plan, the code and the verdict on the milestone come from different agents: a fresh agent grounds the milestone and writes every feature's
plan, which other agents review; your session leads workflow runs in which other agents write
the code and review each feature's diff; a fresh agent that implemented nothing closes the
milestone against its exit. Checking is lean by default: a task's writer runs its check, a second
agent checks only the tasks marked as expensive to get wrong, and the whole test suite and the
one push wait for the close; choose thorough checking at set-up to have every task checked twice
(`skills/project-build/references/sittings.md §3a`). Questions come as numbered needs with a recommendation each, batched into one message at set-up
and one at each gate (one message a milestone is the aim, and is not yet measured), and anything that spends money or leaves the
repository waits for a yes of its own. Every answer and every run's measured tokens and minutes
are committed under `<project>/docs/evidence/runs/`. It is built for Claude Code's Workflow
tool. In the one build measured so far, the one milestone taken through all three sittings (four
features, 21 tasks) took about three and a half hours of machine time, and nearly six with the
owner's answers, under thorough checking (`skills/project-build/references/budget.md §1`);
lean checking has been measured on one small build (`skills/project-build/references/budget.md §9`).

Projects built on the kit run the linter and generator as
`python tools/check_docs.py --root . --fix` at the end of every session. It is Python 3.11+,
standard library only. `skills/project-bootstrap/scripts/hooks/README.md` shows how to run it
from a Stop hook, a pre-commit hook, or CI.

## Tracker sync

At generation the skill offers to mirror the project's milestones and features onto a GitHub
Project (`skills/project-bootstrap/scripts/sync_tracker.py`, copied to `tools/`). The repository
stays the source of status; the board is a one-way mirror plus the claim lock: a session runs
`tools/sync_tracker.py claim <id>` before it writes a plan, and stops if someone else is
assigned. Merging a PR whose body says `Closes #N` moves the card to Done through the project's
built-in workflow, so no CI or stored token is needed. It needs the GitHub CLI logged in with the
`project` scope (`gh auth login --scopes project`). Linear and Jira are not supported yet.

## Repository layout

- `BOOTSTRAP.md` — the idea and the machinery, one page each, with pointers into the skills.
- `skills/idea-to-design/` — the idea-to-design skill: `SKILL.md`, the question method and the consistency pass in `references/`, the `docs/vision/` file shapes in `assets/templates/`.
- `skills/project-build/` — the project-build skill: `SKILL.md`, the sittings, the owner's needs, parallel work and the budget in `references/`, the run records and the project's workflow section in `assets/templates/`, the three workflow scripts in `assets/workflows/`.
- `skills/project-bootstrap/SKILL.md` — the guided procedure.
- `skills/project-bootstrap/references/core/` — document kinds, layers, lifecycle,
  long-horizon rules, parallel agents, tiers, economy, document quality, adoption, lessons.
- `skills/project-bootstrap/references/profiles/` — eight project profiles and how to pick one.
- `skills/project-bootstrap/assets/templates/` — the files a project copies in.
- `skills/project-bootstrap/scripts/` — `check_docs.py` and hook snippets.
- `tests/` — the linter's test suite and fixture project.
- `.claude-plugin/`, `hooks/` — Claude Code plugin manifests and the plugin Stop hook.

## Develop

- `python -m pytest tests -q` — test suite.
- `python skills/project-bootstrap/scripts/check_docs.py --root .` — lint this repo's own
  docs; must report zero errors and zero warnings.
