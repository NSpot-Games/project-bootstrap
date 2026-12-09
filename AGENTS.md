# AGENTS.md

This repository is the kit itself — three Agent Skills, not a project built on the kit:
`skills/idea-to-design/` (turns a raw idea into a design in `docs/vision/`; Markdown only),
`skills/project-bootstrap/` (holding `references/core/`, `references/profiles/`,
`assets/templates/` and `scripts/check_docs.py`) and `skills/project-build/` (builds a
bootstrapped project a milestone at a time; Markdown and three workflow scripts under
`assets/workflows/`). Read `BOOTSTRAP.md` first: it states the idea, names the machinery, and
points into the skills.

## Rules

- Every path any doc here cites must exist, and every `§N` cited must be a real numbered
  heading. Run `python skills/project-bootstrap/scripts/check_docs.py --root .` before ending
  a session — zero errors, always.
- Paths have three forms. Inside each skill, kit paths are relative to that skill's
  root (`references/core/layers.md §1`) so the skill works when installed alone. At the
  repo root they are full (`skills/project-bootstrap/references/core/layers.md §1`). Paths in
  the project being bootstrapped are written `<project>/...`.
- Templates (`skills/project-bootstrap/assets/templates/*.md`) keep the exact field formats
  `scripts/check_docs.py` parses: status lines, ID forms, checkbox syntax. Changing a
  template's shape without updating the linter breaks every project that copies it.
- A change to what the linter checks adds a test to `tests/test_check_docs.py` and, where the
  change needs one, an edit to a fixture under `tests/fixture/`.
- No double-brace placeholders outside `skills/project-bootstrap/assets/templates/`.
  Elsewhere, a name that isn't fixed yet is written `<angle-bracketed>`.
- Section numbers (`## N. Title`) are contracts once another doc cites them — append a lettered
  section rather than renumbering.
- The version is `2.20.0` in `skills/project-bootstrap/SKILL.md`,
  `skills/idea-to-design/SKILL.md` and `skills/project-build/SKILL.md` metadata,
  `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`; bump all five together.
- A workflow script under `skills/project-build/assets/workflows/` starts with a literal
  `export const meta`, reads no clock and no random number, and takes everything about the
  project from its arguments. Text that project-build writes into a project
  (`skills/project-build/assets/templates/`) never cites a kit file, and uses `<angle-bracketed>`
  names, not double braces.

## Commands

- `python -m pytest tests -q` — the linter's own test suite and the skill package tests.
- `python skills/project-bootstrap/scripts/check_docs.py --root .` — lint the kit's own docs;
  must report zero errors and zero warnings.
