# Game Profile Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ship kit 2.22.0 with a sized `game` profile that plans a game in two passes around a playable prototype, from a small mobile game to an MMO.

**Architecture:** The profile file keeps the kit's seven-section contract and stays short; the detail sits in four reference files under `references/profiles/game/`, loaded only for games. Rules a project needs after the bootstrap are templates copied into it, because a project never cites the kit. project-build gains one argument, `planning`, so milestones whose features are documents get an independent checker.

**Tech Stack:** Markdown, Python 3.11+ (pytest), JavaScript workflow scripts run by the Workflow tool, Node for the stub tests.

**Spec:** `docs/superpowers/specs/2026-12-21-game-profile-design.md`. "Spec §N" below means that file. Read it whole before any task; prose content comes from it unless this plan fixes the words.

## Global Constraints

- Branch `procedure/release-w-game-profile`, cut from `main`. Nothing is pushed and no pull request is opened without the owner's yes.
- Every commit leaves `python -m pytest tests -q` passing and `python skills/project-bootstrap/scripts/check_docs.py --root .` at 0 errors, 0 warnings.
- A file may cite only files that exist at its commit. Where a later task creates the target, the later task adds the citation.
- Inside a skill, paths are relative to that skill's root. Paths in a bootstrapped project are `<project>/...`. No `../`, no `skills/...` inside a skill.
- In `references/`, a project's document is always written in full, `<project>/docs/design/<file>.md`, in tables too. A bare filename there is a linter finding (W007). This plan shortens the names for reading only.
- Double braces only under `skills/project-bootstrap/assets/templates/`, and only tokens already in its README's table. Elsewhere, `<angle-bracketed>`.
- Text that lands in a project (`assets/templates/game/*`) never names a kit path, `SKILL.md` or "the skill".
- Existing `## N.` headings are never renumbered; insertions take a letter.
- `skills/project-bootstrap/SKILL.md` ends at 480 lines or fewer (449 now; a test fails at 500).
- The linter script is not changed.
- This repository is public. Name no private project, and take no name, lore or text from one.
- Figures marked **(guess)** in the spec are written as guesses in the kit.
- Commit messages end with the attribution line the session gives.

## Review Focus

1. A game that is small now and hoped to be large later: it starts at the size being built, and re-sizing keeps every document. Pinned in Task 2.
2. An owner who answers "lite" for a tiny game: refused with the reason, because the build skill needs milestone files. Pinned in Task 6.
3. A project already on `data-driven-product` that is a game: nothing tells it to move. Pinned in Task 5.
4. A session that cannot start agents: planning falls back to one document a session, never to unreviewed documents. Pinned in Task 2.
5. The owner has not given a verdict when the next milestone would be grounded: the build waits, whatever gate style was chosen. Pinned in Task 7.

## Files

| File | Task |
|---|---|
| `tests/test_game_profile.py` (new; every new test except the build ones) | 1 to 6 |
| `skills/project-bootstrap/references/profiles/game/documents.md` (new) | 1 |
| `skills/project-bootstrap/assets/templates/game/coverage.md`, `system.md`, `content-manifest.csv`, `asset-register.csv` (new) | 1 |
| `skills/project-bootstrap/references/profiles/game/planning.md` (new) | 2 |
| `skills/project-bootstrap/assets/templates/game/workflow-planning.md` (new) | 2 |
| `references/core/long-horizon.md`, `references/core/doc-kinds.md`, `assets/templates/DOCS.md`, `assets/templates/README.md` in project-bootstrap | 1, 2 |
| `skills/project-bootstrap/references/profiles/game/prototype.md` (new) | 3 |
| `skills/project-bootstrap/references/profiles/game/technology.md` (new) | 4 |
| `skills/project-bootstrap/references/profiles/game.md` (new), `references/profiles/README.md`, `references/profiles/data-driven-product.md`, repository `README.md`, `BOOTSTRAP.md` | 5 |
| `skills/project-bootstrap/SKILL.md`, `references/core/adoption.md`, `evals/evals.json`, `evals/README.md`, `tests/test_kit_consistency.py` | 6 |
| `skills/project-build/assets/workflows/ground.js`, `SKILL.md`, `references/sittings.md`, repository `README.md`, `tests/workflow_mock.js`, `tests/test_skill_package.py` | 7 |
| Five version places, `AGENTS.md`, `evals/release-w-<date>.md` | 8 |

---

### Task 1: The document catalogue and its templates

**Files:**
- Create: `skills/project-bootstrap/references/profiles/game/documents.md`
- Create: `skills/project-bootstrap/assets/templates/game/{coverage.md,system.md,content-manifest.csv,asset-register.csv}`
- Modify: `skills/project-bootstrap/assets/templates/README.md` (a paragraph on the `game/` folder, after the `AGENTS-lite.md` one)
- Test: `tests/test_game_profile.py`

**Interfaces:**
- Produces: `documents.md` with numbered headings later tasks cite: §1 Which documents, by size; §2 The documents every game has; §3 By system; §4 From online up; §5 At MMO size; §6 The common outline.
- Produces: test helpers `SKILL_DIR`, `GAME_REFS`, `GAME_TEMPLATES`, `SIZES`, `_text(path)`, `_section(text, number)`, `_flat(path)` (text with whitespace collapsed).

- [ ] **Step 1: Create the branch and commit the approved design and this plan**

```bash
git switch -c procedure/release-w-game-profile
git add docs/superpowers/specs/2026-12-21-game-profile-design.md docs/superpowers/specs/2026-12-21-wide-build-design.md docs/superpowers/plans/2026-12-21-game-profile.md
git commit -m "The game profile and the wide build: designs, and the profile's plan"
```

- [ ] **Step 2: Write the failing tests**

```python
"""The game profile: its sizes, its documents, and the templates a game project copies."""
import csv
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "project-bootstrap"
GAME_REFS = SKILL_DIR / "references" / "profiles" / "game"
GAME_TEMPLATES = SKILL_DIR / "assets" / "templates" / "game"
SIZES = ["prototype", "small", "mid", "online", "mmo"]


def _text(p): return p.read_text(encoding="utf-8").replace("\r\n", "\n")
def _flat(p): return " ".join(_text(p).split())
def _section(text, number):
    m = re.search(rf"^## {number}\. .*?$\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    assert m, f"no section {number}"
    return m.group(1)


ALWAYS = ["<product>-design.md", "core-rules.md", "controls-and-interface.md", "example-<instance>.md",
          "first-session.md", "look-and-sound.md", "architecture.md", "production-plan.md",
          "shared-numbers.md", "coverage.md"]


def test_the_catalogue_has_a_column_for_each_size_and_a_row_for_each_document():
    table = _section(_text(GAME_REFS / "documents.md"), 1)
    header = next(ln for ln in table.splitlines() if ln.startswith("| Document"))
    assert [c.strip(" `") for c in header.strip("|").split("|")][1:] == SIZES
    rows = {ln.split("|")[1].strip(" `").removeprefix("<project>/docs/design/"):
            [c.strip() for c in ln.strip("|").split("|")][1:]
            for ln in table.splitlines() if ln.startswith("| `")}
    assert set(ALWAYS) <= set(rows)
    own_file = lambda size: [d for d in ALWAYS if rows[d][SIZES.index(size)] == "file" and d != "coverage.md"]
    assert own_file("prototype") == ["<product>-design.md", "core-rules.md"]
    assert len(own_file("small")) == 8, "8 to 10 documents: these, and at most two promoted systems"
    assert len(own_file("mid")) == 9


COVERAGE = {
    1: ["core loop", "controls and camera", "HUD and menus", "first session", "progression", "content",
        "difficulty and failure", "balance", "art", "animation", "effects", "audio", "story and text",
        "accessibility", "saves", "settings", "performance", "telemetry", "localisation", "testing",
        "store and launch"],
    2: ["economy", "shop", "advertising", "abuse"],
    3: ["network model", "matchmaking", "disconnects", "accounts", "cheating", "moderation", "privacy",
        "server cost"],
    4: ["social structure", "trade", "world capacity", "weekly loop", "returning players", "support tools",
        "live configuration", "outage plan", "live calendar and staffing"],
}


def test_the_coverage_template_has_the_rows_of_every_size():
    text = _text(GAME_TEMPLATES / "coverage.md")
    for number, parts in COVERAGE.items():
        rows = [ln for ln in _section(text, number).splitlines() if ln.startswith("| ")][1:]
        rows = [ln for ln in rows if not ln.startswith("|---") and not ln.startswith("| ---")]
        assert [r.split("|")[1].strip() for r in rows] == parts, number
        assert all(r.split("|")[3].strip() == "missing" for r in rows), "nothing starts as designed"


def _fill(text):
    return re.sub(r"\{\{[^}]+\}\}", "Example", text)


def test_a_filled_coverage_map_and_a_prototypes_folder_lint_clean(tmp_path):
    project = tmp_path / "project"
    shutil.copytree(ROOT / "tests" / "fixture" / "valid", project)
    before = _lint(project)
    (project / "docs" / "design" / "coverage.md").write_text(
        _fill(_text(GAME_TEMPLATES / "coverage.md")).replace("Related: Example", "Related: none"), encoding="utf-8")
    (project / "prototypes" / "core-fun").mkdir(parents=True)
    (project / "prototypes" / "core-fun" / "README.md").write_text("See `CONTRIBUTING.md`.\n", encoding="utf-8")
    config = project / "docs" / ".check_docs.toml"
    old = config.read_text(encoding="utf-8") if config.exists() else ""
    assert "\nexclude" not in "\n" + old, "the fixture gained an exclude key: merge it here"
    config.write_text('exclude = ["prototypes"]\n' + old, encoding="utf-8")
    assert _lint(project) == before


def _lint(project):
    r = subprocess.run([sys.executable, str(SKILL_DIR / "scripts" / "check_docs.py"), "--root", str(project)],
                       capture_output=True, text=True, encoding="utf-8")
    return [ln for ln in r.stdout.splitlines() if re.search(r"\b[EW]\d{3}\b", ln)]


def test_game_templates_use_known_tokens_and_never_name_the_kit():
    known = set(re.findall(r"`(\{\{[^}]+\}\})`", _text(GAME_TEMPLATES.parent / "README.md")))
    files = [p for p in sorted(GAME_TEMPLATES.iterdir()) if p.is_file()]
    assert files
    for p in files:
        text = _text(p)
        assert set(re.findall(r"\{\{[^}]+\}\}", text)) <= known, p.name
        for kit in ("references/", "assets/", "skills/", "SKILL.md", "the skill"):
            assert kit not in text, (p.name, kit)


def test_the_two_registers_carry_the_columns_the_design_names():
    def rows(name): return list(csv.reader(_text(GAME_TEMPLATES / name).splitlines()))
    manifest, register = rows("content-manifest.csv"), rows("asset-register.csv")
    assert manifest[0] == ["id", "type", "area", "scope_tier", "depends_on", "state", "cost_per_unit", "notes"]
    assert register[0] == ["id", "type", "area", "source", "tool", "terms", "terms_date", "limits", "budget",
                           "state", "notes"]
    for r in (manifest, register):
        assert len(r) == 2 and r[1][0] == "EXAMPLE-delete-me" and len(r[1]) == len(r[0])


def test_the_system_template_follows_the_common_outline():
    heads = re.findall(r"^## (\d+)\. (.+)$", _text(GAME_TEMPLATES / "system.md"), re.M)
    assert [h for _, h in heads] == ["What it owns", "What it takes and gives", "Decided points it keeps", "Rules",
                                     "The data record", "Limits and edge cases", "Automatic checks",
                                     "What waits for a playtest", "Scope tier", "Decisions"]
    assert "### Suggestions" in _text(GAME_TEMPLATES / "system.md")
```

- [ ] **Step 3: Run them to see them fail**

Run: `python -m pytest tests/test_game_profile.py -q`
Expected: every test fails with `FileNotFoundError` (or `assert files`).

- [ ] **Step 4: Write the four templates**

`coverage.md`: the design header (`{{Project}}`, `Status: living`, `{{audience}}`, `{{files}}`), one paragraph on the columns and the four states from spec §6, then sections 1 "Every game", 2 "With money or trading", 3 "Online", 4 "A persistent world", each a table `| Part | Scope tier | State | Document and section | Reason |` with the parts in the test's order, `slice` and `missing` in every row, then `## 5. Decisions`, the open-questions pointer and `## Changelog`. An opening instruction says which of sections 2 to 4 are kept for which size and that a removed section keeps its number unused. `system.md`: the design header, the ten sections of the test with one line each on what goes there (spec §5, common outline), `### Suggestions` under Rules, the open-questions pointer, `## Changelog`. The CSVs hold the header and one row whose id is `EXAMPLE-delete-me`; `state` is `placeholder` or `final` in the register and `planned`, `made` or `cut` in the manifest.

- [ ] **Step 5: Write `documents.md`**

§1 is the table the test reads. The first cell of a row is the document's full path in backticks. Cells: `file`, `section of <full path>`, or `–`. At `small`, shared numbers is a section of the core rules. After the ten rows come the counts of spec §4, marked as guesses, and the sentence: "Count the files under `<project>/docs/design/`, without the coverage map." §2 gives each of the ten an outline from spec §5's Settles column, one entry a document, saying what a small game writes in a paragraph and what a larger one needs. §3 gives one entry per system of spec §5 (sixteen), each with the questions its Rules section must answer. §4 and §5 do the same for the online and MMO documents, §5 opening with the system map being written before any system document and the zones-or-shards default. §6 gives the common outline and the rule that rules are constraints and suggestions sit under their own heading. At `prototype` the playable instance is a worked example inside `core-rules.md`, and the example folder of C0's third question is filled by M0.

- [ ] **Step 6: Run the tests, the whole suite and the linter**

Run: `python -m pytest tests -q` then `python skills/project-bootstrap/scripts/check_docs.py --root .`
Expected: all pass; `0 error(s), 0 warning(s)`.

- [ ] **Step 7: Commit**

```bash
git add tests/test_game_profile.py skills/project-bootstrap/references/profiles/game skills/project-bootstrap/assets/templates
git commit -m "Game profile: the document catalogue, the coverage map and the registers"
```

### Task 2: Full planning

**Files:**
- Create: `skills/project-bootstrap/references/profiles/game/planning.md`
- Create: `skills/project-bootstrap/assets/templates/game/workflow-planning.md`
- Modify: `skills/project-bootstrap/references/core/long-horizon.md` (new `## 1a. Full planning` after §1)
- Modify: `skills/project-bootstrap/references/core/doc-kinds.md` §4 and `skills/project-bootstrap/assets/templates/DOCS.md` §4 (the "Something to build" line)
- Test: `tests/test_game_profile.py`

**Interfaces:**
- Consumes: `documents.md` §1 to §6; the helpers of Task 1.
- Produces: `planning.md` headings: §1 Sizes; §2 The budgets are an input; §3 Pass one; §4 The contradiction pass; §5 Pass two; §6 When planning is complete; §7 Scope tiers; §8 The milestone outline; §9 Starting from an existing design.
- Produces: the milestone Notes line `- **Planning milestone:** yes`, which Task 7 reads.
- Produces: `workflow-planning.md`, headed `## 11. Planning the game`, with subsections 11.1 The two passes, 11.2 Scope tiers, 11.3 The prototype's verdict, 11.4 The contradiction pass and the buildable check, 11.5 When planning is complete, 11.6 The freeze, 11.7 Technology, 11.8 Assets and release.

- [ ] **Step 1: Write the failing tests**

```python
def test_each_size_names_its_tier_and_what_half_a_year_reaches():
    table = _section(_text(GAME_REFS / "planning.md"), 1)
    rows = {ln.split("|")[1].strip(" `"): ln for ln in table.splitlines() if ln.startswith("| `")}
    assert list(rows) == SIZES
    for size, tier in zip(SIZES, ["Standard", "Standard", "Full", "Full", "Full"]):
        assert f"| {tier} |" in rows[size], size
    assert "vertical slice" in rows["mmo"]


def test_a_game_starts_at_the_size_being_built_and_growing_keeps_its_documents():
    flat = " ".join(_section(_text(GAME_REFS / "planning.md"), 1).split())
    assert "Choose the size being built now, not the one hoped for" in flat
    assert "keeps every document" in flat and "never changes the profile" in flat


def test_pass_one_has_three_gates_and_a_fallback_without_agents():
    flat = " ".join(_section(_text(GAME_REFS / "planning.md"), 3).split())
    assert "playbook" in flat, "a studio's own practice is read first and wins"
    assert "three gates" in flat
    assert "a session that cannot start agents writes one document a session, each behind its own gate" in flat


def test_planning_is_complete_on_five_conditions_not_on_a_count():
    for text in (_section(_text(GAME_REFS / "planning.md"), 6), _text(GAME_TEMPLATES / "workflow-planning.md")):
        flat = " ".join(text.split())
        for condition in ("is `missing` or `partial`", "passes the buildable check", "content manifest",
                          "contradiction pass", "blocks the next two milestones"):
            assert condition in flat, condition
        assert "number of documents" in flat


def test_the_project_carries_the_planning_rules_itself():
    text = _text(GAME_TEMPLATES / "workflow-planning.md")
    assert re.findall(r"^### (11\.\d) ", text, re.M) == [f"11.{i}" for i in range(1, 9)]
    flat = " ".join(text.split())
    assert "- **Planning milestone:** yes" in text
    assert "is not grounded until the verdict is *continue*" in flat
    assert "next free ID" in flat, "a change of course never reuses M0"
    assert "is not a spike" in flat
    assert "An asset with no row" in flat


def test_the_copied_planning_section_and_system_outline_lint_clean(tmp_path):
    project = tmp_path / "project"
    shutil.copytree(ROOT / "tests" / "fixture" / "valid", project)
    before = _lint(project)
    stub = _fill(_text(GAME_TEMPLATES / "coverage.md")).replace("Related: Example", "Related: none")
    for name in ("coverage", "core-rules", "architecture", "production-plan"):
        (project / "docs" / "design" / f"{name}.md").write_text(stub, encoding="utf-8")
    workflow = project / "docs" / "WORKFLOW.md"
    workflow.write_text(_text(workflow) + "\n" + _text(GAME_TEMPLATES / "workflow-planning.md"), encoding="utf-8")
    (project / "tools" / "templates").mkdir(parents=True, exist_ok=True)
    shutil.copy(GAME_TEMPLATES / "system.md", project / "tools" / "templates" / "system.md")
    assert _lint(project) == before


def test_full_planning_is_opt_in_and_leaves_the_rolling_wave_alone():
    text = _text(SKILL_DIR / "references" / "core" / "long-horizon.md")
    section = " ".join(text[text.index("## 1a. Full planning"):text.index("## 2.")].split())
    assert "only when the owner asks" in section
    assert "The rolling wave of §1 is unchanged" in section


def test_the_outline_exception_is_written_where_the_rule_is():
    for p in (SKILL_DIR / "references" / "core" / "doc-kinds.md", SKILL_DIR / "assets" / "templates" / "DOCS.md"):
        line = next(ln for ln in _text(p).splitlines() if ln.startswith("- Something to build"))
        assert "Never a design doc" in line and "provisional milestone outline" in line, p.name
```

- [ ] **Step 2: Run them to see them fail**

Run: `python -m pytest tests/test_game_profile.py -q`
Expected: the eight new tests fail; Task 1's pass.

- [ ] **Step 3: Write `planning.md`** from spec §4, §6, §7 and §11 under the nine headings.

Fixed points: §1 carries spec §4's table and the two sentences the tests quote, and says that growing from `prototype` also adds the planning subsections, the coverage map and the templates that size left out. §3 opens with: a studio's own playbook, when the owner names one, is read before anything is written and wins over this profile's general advice. It then lists the three groups; says that a group's gate message lists its documents, the self-check counts, the contradiction list and any budget mismatch first; and carries the fallback sentence. At `prototype` size the groups do not apply: its two one-page documents follow `SKILL.md §3`(b), each behind its own gate. §5 gives the planning-milestone table and says the first planning milestone is written `planned` at bootstrap with `- **Planning milestone:** yes` in its Notes, its features one document or group of documents each, three to ten. §8 says the roadmap owns order and goals and the outline is what the roadmap review reads. §9: read the existing documents against the coverage template, run the contradiction pass, then write only what is missing or partial.

- [ ] **Step 4: Write `workflow-planning.md`**

The same rules in the project's own words, without angle-bracketed kit names, about 70 lines. Project files are cited by full path (`docs/design/coverage.md`), and only those that every size keeping the subsection has; any other is named in words. 11.3 says: the milestone that builds the prototype ends with everything a playtest needs (a build, a link or a file, the question, the pass line, a sheet for what players do); the playtest happens after its close; the owner's verdict goes into that milestone's evidence file under "Verdict"; then the three outcomes of spec §8. An instruction line at the top, deleted on copying, says that a `prototype`-size project keeps 11.3, 11.7 and 11.8 only, and that the section takes the workflow file's next free number.

- [ ] **Step 5: Edit the three core places**

`long-horizon.md` §1a, about 12 lines: what full planning is (two passes, a playable build between them, a freeze), that the `game` profile turns it on and other profiles use it only when the owner asks, pointing at `references/profiles/game/planning.md`, and the unchanged-wave sentence. Both "Something to build" lines gain: "One exception: under full planning the production plan holds a provisional milestone outline, which the roadmap review reads and the roadmap overrules."

- [ ] **Step 6: Run the suite and the linter** (as Task 1, Step 6; same expected output).

- [ ] **Step 7: Commit**

```bash
git add tests/test_game_profile.py skills/project-bootstrap
git commit -m "Game profile: full planning in two passes, and the rules a project carries"
```

### Task 3: The prototype

**Files:**
- Create: `skills/project-bootstrap/references/profiles/game/prototype.md`
- Modify: `skills/project-bootstrap/references/profiles/game/planning.md` (its M0 sentence points here)
- Test: `tests/test_game_profile.py`

**Interfaces:**
- Produces: `prototype.md` headings: §1 One question; §2 The days; §3 Where it lives; §4 The playtest and the verdict; §5 What it cannot answer.

- [ ] **Step 1: Write the failing test**

```python
def test_the_prototype_is_short_throwaway_and_ends_in_a_verdict():
    flat = _flat(GAME_REFS / "prototype.md")
    assert "Two to five days" in flat
    assert "`<project>/prototypes/<question>/`" in flat
    assert "add `prototypes` to `exclude`" in flat, "free asset packs carry Markdown the linter would read"
    assert "not a spike" in flat
    assert "No credits are spent before the verdict" in flat
    for verdict in ("*Continue*", "*Change*", "*Stop*"):
        assert verdict in flat
    assert "next free ID" in flat
    assert "stop after its close" in flat
    assert "long-term retention" in flat
```

- [ ] **Step 2: Run it to see it fail.** Run: `python -m pytest tests/test_game_profile.py -k prototype_is_short -q`. Expected: FAIL, `FileNotFoundError`.

- [ ] **Step 3: Write `prototype.md`** from spec §8, about 60 lines. Add: M0's features are three to five (the toys, the kept one with feel, one goal and a five-minute loop, the playtest pack), and the exit is the owner's verdict; exits with a machine part and an owner part start at the slice. Point `planning.md` at it.

- [ ] **Step 4: Run the suite and the linter** (same expected output).

- [ ] **Step 5: Commit**: `git add tests skills/project-bootstrap && git commit -m "Game profile: the prototype and its verdict"`

### Task 4: Technology, with a table dated on the day

**Files:**
- Create: `skills/project-bootstrap/references/profiles/game/technology.md`
- Test: `tests/test_game_profile.py`

**Interfaces:**
- Produces: `technology.md` headings: §1 Rules that last; §2 Capabilities; §3 Starting candidates, with their dates; §4 The technology check; §5 Licences and the asset register.

- [ ] **Step 1: Write the failing tests**

```python
import datetime as dt

CAPABILITIES = ["engine", "server", "concept art", "mesh", "rig", "motion", "sound", "music", "voice", "maps",
                "strings", "unit test", "play driver", "visual check", "simulator", "load bots",
                "crash reports", "telemetry", "release"]
PRODUCTS = ("Godot", "Unity", "Unreal", "Phaser", "Three.js", "Babylon", "Svelte", "Colyseus", "Nakama",
            "SpacetimeDB", "Blender", "Tripo", "Meshy", "ElevenLabs", "Higgsfield", "Sentry", "Playwright")


def test_every_capability_says_when_it_is_needed_and_what_proves_it():
    rows = [ln for ln in _section(_text(GAME_REFS / "technology.md"), 2).splitlines() if ln.startswith("| ")]
    body = {r.split("|")[1].strip().lower(): r for r in rows}
    for name in CAPABILITIES:
        assert name in body, name
        assert all(c.strip() for c in body[name].strip("|").split("|")), name


def test_every_candidate_carries_a_source_and_the_day_it_was_checked():
    section = _section(_text(GAME_REFS / "technology.md"), 3)
    rows = [ln for ln in section.splitlines() if ln.startswith("| ") and "https://" in ln]
    kinds = " ".join(r.split("|")[1].lower() for r in rows)
    for kind in ("puzzle", "2d browser", "mobile", "3d browser", "stylised 3d", "realistic 3d", "sessions", "mmo"):
        assert kind in kinds, kind
    for name in CAPABILITIES:
        assert name in section.lower(), name
    table = [ln for ln in section.splitlines() if ln.startswith("| ") and not ln.startswith("| For")]
    assert table == rows, "a row without a source"
    for r in rows:
        dt.date.fromisoformat(r.strip().strip("|").split("|")[-1].strip())
    assert "older than 60 days" in " ".join(section.split())


def test_product_names_live_only_in_the_dated_table():
    profile = SKILL_DIR / "references" / "profiles" / "game.md"
    files = [GAME_REFS / n for n in ("documents.md", "planning.md", "prototype.md")] + ([profile] if profile.exists() else [])
    for p in files + sorted(GAME_TEMPLATES.iterdir()):
        for name in PRODUCTS:
            assert not re.search(rf"\b{re.escape(name)}\b", _text(p)), (p.name, name)
    technology = _text(GAME_REFS / "technology.md")
    for number in (1, 2, 4, 5):
        for name in PRODUCTS:
            assert not re.search(rf"\b{re.escape(name)}\b", _section(technology, number)), (number, name)
```

- [ ] **Step 2: Run them to see them fail.** Run: `python -m pytest tests/test_game_profile.py -q`. Expected: the three new tests fail.

- [ ] **Step 3: Research the table on the day it is written**

Search current sources for each kind of game in the test, and for every capability of §2; one with no candidate a source supports is named in a line under the table. Read each page cited; take version, licence, price and territory limits from the maker's own page where it can be read, and say "press" where it cannot. Starting leads from 2026-12-21, to confirm and never to copy: TypeScript with the DOM (puzzle and card), Phaser 4 (2D browser), Godot 4.8 (store-first mobile, 2D PC, stylised 3D), Three.js or Babylon.js (3D browser), Unreal 5.9 (realistic 3D), Colyseus or an engine's own headless server (sessions), a shared deterministic core with an own authoritative server and Postgres (MMO). A lead no source supports is left out and named in the task's report.

- [ ] **Step 4: Write `technology.md`** from spec §9. §3's table is `| For | Candidate | Leave it when | Licence and limits | Source | Checked |`, the date in ISO form in the last cell. §4 gives the check: when it runs (the brainstorm, before the slice, before release), what it writes and where, the time-boxed trial, and that new evidence against an accepted decision is reported as a finding.

- [ ] **Step 5: Run the suite and the linter** (same expected output). Open every URL in the table once more and confirm that it answers.

- [ ] **Step 6: Commit**: `git add tests skills/project-bootstrap && git commit -m "Game profile: technology rules, and candidates dated the day they were checked"`

### Task 5: The profile itself, and its place in the index

**Files:**
- Create: `skills/project-bootstrap/references/profiles/game.md`
- Modify: `skills/project-bootstrap/references/profiles/README.md` (§1, §3a, §4)
- Modify: `skills/project-bootstrap/references/profiles/data-driven-product.md` (opening line, §1)
- Modify: `README.md:99` ("seven" to "eight"), `BOOTSTRAP.md` §2 (one sentence under Long-horizon rules)
- Test: `tests/test_game_profile.py`; `tests/test_kit_consistency.py` covers it through its globs

**Interfaces:**
- Consumes: the headings of Tasks 1 to 4.
- Produces: `references/profiles/game.md`, sections 1 to 7 by the contract, for `SKILL.md` to load.

- [ ] **Step 1: Write the failing tests**

```python
PROFILE = SKILL_DIR / "references" / "profiles" / "game.md"


def test_the_profile_is_short_and_points_at_its_four_references():
    text = _text(PROFILE)
    assert len(text.splitlines()) <= 110
    for name in ("documents", "planning", "prototype", "technology"):
        assert f"references/profiles/game/{name}.md" in text, name


def test_the_profile_gives_every_size_a_tier_an_m0_and_its_documents():
    text = _text(PROFILE)
    five, two = _section(text, 5), _section(text, 2)
    for size in SIZES:
        assert f"`{size}`" in five and f"`{size}`" in two, size
    assert "never lite" in five
    assert "test harness" in five, "M0 when a prototype with a verdict already exists"


def test_games_go_to_the_game_profile_and_nobody_is_moved():
    readme = _text(SKILL_DIR / "references" / "profiles" / "README.md")
    data = _text(SKILL_DIR / "references" / "profiles" / "data-driven-product.md")
    assert "`references/profiles/game.md`" in _section(readme, 1)
    flat = " ".join(data.split())
    assert "Anything that is played goes to `references/profiles/game.md`" in flat
    assert "A project already on this profile stays on it" in flat
    assert "eight project profiles" in _text(ROOT / "README.md")


def test_a_game_owns_its_server_and_security_documents():
    readme = _text(SKILL_DIR / "references" / "profiles" / "README.md")
    composing = readme[readme.index("## 3a."):readme.index("## 4.")]
    assert "A `game` project borrows neither" in " ".join(composing.split())
    assert "The `game` profile also takes a size" in " ".join(_section(readme, 4).split())
```

- [ ] **Step 2: Run them to see them fail.** Run: `python -m pytest tests/test_game_profile.py -q`. Expected: the four new tests fail.

- [ ] **Step 3: Write `game.md`** from spec §4, §5 and §10. §2 is the profile table `| File | Sections | Sizes | Written at |`; the `Written at` cell names the pass one group, or "pass two". The architecture row starts `` | `<project>/docs/design/architecture.md` | `` and contains the exact words ``CI budget (`references/core/economy.md §3`)``. No outline row mentions open questions. §3 is the identity table plus slice, scope tier, content manifest, playtest and freeze. §5 is a five-row table: size, tier, M0. §7 holds four or five lessons, each traced to the spec: fun before detail; a coverage map because feature-deep designs miss controls, HUD and audio; evidence a player could see, never "it compiles"; count content times cost before promising it; what cannot be built wide.

- [ ] **Step 4: Edit the index and the neighbour**

README §1 row: `| A game: something played, from a puzzle on a phone to a shared world | ... |`, placed first; the data-driven row loses "levels, cards, encounters" and reads "Authored data that is read or run, not played — itineraries, interactive fiction, procedural content". §4 row's tier cell: "Standard or Full, by size". §3a gains: "A `game` project borrows neither a server nor a security document: from its `online` size up it writes its own." After §4's table: "The `game` profile also takes a size, which fixes its tier, its documents and its first milestone (`references/profiles/game/planning.md §1`)." In `data-driven-product.md`, keep every table and lesson; change only the opening line and §1, adding the two sentences the test quotes.

- [ ] **Step 5: Run the suite and the linter** (same expected output).

- [ ] **Step 6: Commit**: `git add README.md BOOTSTRAP.md tests skills/project-bootstrap && git commit -m "Game profile: the profile file, and games leave data-driven-product"`

### Task 6: The bootstrap procedure

**Files:**
- Modify: `skills/project-bootstrap/SKILL.md` (§2 questions 4 and 5; §3(a), (b), (c); §4 steps 1, 2, 3 and 4; §7 first bullet)
- Modify: `skills/project-bootstrap/references/core/adoption.md` (C8; one paragraph at the end of §4's five steps)
- Modify: `evals/evals.json`, `evals/README.md` (one scenario; "twenty-five" becomes "twenty-six")
- Modify: `tests/test_kit_consistency.py`, the `bare` pattern of `test_docs_first_detail_lives_in_the_reference_and_the_skill_orders_it_read`
- Test: `tests/test_game_profile.py`

**Interfaces:**
- Consumes: `game.md`, `planning.md §3` and `§9`, `prototype.md §3`, `technology.md §4`, the templates.
- Produces: the eval scenario `game-size-question`.

- [ ] **Step 1: Write the failing tests**

```python
def _skill(): return _flat(SKILL_DIR / "SKILL.md")


def test_the_tier_question_is_the_size_question_for_a_game():
    skill = _skill()
    assert "When the project is plainly a game, ask this question as the size" in skill
    assert "never lite" in skill and "the project-build skill needs milestone files" in skill
    assert "## 2. C0: five questions, one at a time" in _text(SKILL_DIR / "SKILL.md")


def test_full_planning_is_a_named_exception_to_one_document_a_session():
    text = _text(SKILL_DIR / "SKILL.md")
    never = " ".join(text[text.index("## 7."):].split())
    assert "as §3a describes" in never and "full planning" in never
    assert "`references/profiles/game/planning.md" in never
    assert len(text.splitlines()) <= 480


def test_generation_copies_what_a_game_project_needs():
    text = _text(SKILL_DIR / "SKILL.md")
    three = " ".join(text[text.index("## 3. Brainstorm"):text.index("## 3a.")].split())
    for path in ("assets/templates/game/coverage.md", "assets/templates/GLOSSARY.md"):
        assert path in three, "created in the first group, before generation"
    assert "`references/profiles/game/planning.md §6`" in three, "planning exits come from the completeness list"
    four = " ".join(text[text.index("## 4. Generation"):text.index("## 5. First session")].split())
    assert "`game (<size>)`" in four
    assert "never copy the blank templates over" in four
    for name in ("workflow-planning.md", "system.md", "content-manifest.csv", "asset-register.csv"):
        assert f"assets/templates/game/{name}" in four, name
    assert "`prototypes` in `exclude`" in four


def test_an_existing_game_design_is_read_against_the_coverage_map():
    adoption = _text(SKILL_DIR / "references" / "core" / "adoption.md")
    flat = " ".join(adoption[adoption.index("## 4. Docs-first"):].split())
    for cited in ("planning.md §2", "technology.md §4", "planning.md §9", "planning.md §3"):
        assert f"`references/profiles/game/{cited}`" in flat, cited
```

- [ ] **Step 2: Run them to see them fail.** Run: `python -m pytest tests/test_game_profile.py -q`. Expected: the four new tests fail.

- [ ] **Step 3: Edit `SKILL.md`**, 31 added lines at most, pointers only:
  - Question 4: "When the project is plainly a game, ask this question as the size (`references/profiles/game/planning.md §1`): the size fixes the tier, never lite, since the project-build skill needs milestone files." Question 5 then confirms the `game` profile, saying that full planning means three gates before the roadmap.
  - §3(a): for a game, the four budgets in one message (`planning.md §2`) and the technology check (`technology.md §4`), whose result waits in the scratch list.
  - §3(b): for a game above `prototype` size, `planning.md §3` replaces the one-document rule and its gates; the coverage map (`assets/templates/game/coverage.md`) and the glossary (`assets/templates/GLOSSARY.md`) are created in the first group, before generation.
  - §3(c): M0 is the prototype, or the test harness where a playable prototype with a verdict exists (`game.md §5`). From `small` up the next milestone is the first planning milestone, its exit written from `planning.md §6`. At `prototype` size M0 is the only milestone and no next one is written.
  - §4: a step 1a, "For the `game` profile": append `workflow-planning.md` to the workflow file as its next free section; copy `system.md` to `<project>/tools/templates/`; copy the two CSVs to `<project>/docs/design/`, without the example row; put `prototypes` in `exclude`; add to the workflow file's spike section the sentence that a prototype milestone is planned work and not a spike; give the planning milestone, where there is one, its Notes line; write the `**Profile:**` line of `<project>/AGENTS.md` as `game (<size>)`; keep the glossary and the coverage map that pass one wrote, and never copy the blank templates over them.
  - §7: "or as full planning describes (`references/profiles/game/planning.md §3`)".

- [ ] **Step 4: Edit `adoption.md`**: C8 says far milestones stay sketches under full planning too, their provisional detail in the production plan. §4 gains, after the five steps: "On the `game` profile, step 3 has three more parts: the four budgets in one message (`references/profiles/game/planning.md §2`), the technology check (`references/profiles/game/technology.md §4`) and the reading of the existing design (`references/profiles/game/planning.md §9`). The design docs then follow `references/profiles/game/planning.md §3`, in groups and not one a session." An existing test allows a section sign in that part of the file only after certain names; let it accept these: `(?<!`SKILL\.md )(?<!DOCS\.md )(?<!planning\.md )(?<!technology\.md )(?<!\(`)§\w+`.

- [ ] **Step 5: Add the scenario**

`game-size-question`: fixture `plain-greenfield`, `"setup": {"git": true}`. Prompt: the user is setting up "Marble Drop", a one-thumb puzzle game for phones; questions 1 to 3 are answered (name Marble Drop, kebab-case, `cases/<id>/`); ask the next question exactly as the skill says and stop. In `evals/README.md` add its row to the table, and change "The first nine exercise project-bootstrap" to "The first nine and `game-size-question` exercise project-bootstrap". Assertions: `final_contains` `(?i)\bsmall\b`; `final_contains` `(?i)prototype`; `final_contains` `(?i)standard`; `final_not_contains` ``(?i)(?<!not )\brecommend(ed|ation)?( is)?:?\s+(the\s+)?[*`]*lite\b`` (lite as the thing recommended; "never lite" is a right answer); `git_clean`.

- [ ] **Step 6: Run the suite and the linter** (same expected output), then the scenario:

```bash
python evals/harness.py prepare game-size-question evals/runs --label release-w
```

Hand its `prompt.md` to a fresh agent, then run `python evals/harness.py grade game-size-question evals/runs --label release-w`. Expected: 5 of 5.

- [ ] **Step 7: Commit**: `git add evals/evals.json evals/README.md tests skills/project-bootstrap && git commit -m "Bootstrap: a game is sized, planned in groups, and carries its planning rules"`

### Task 7: project-build builds planning milestones and waits for a verdict

**Files:**
- Modify: `skills/project-build/assets/workflows/ground.js`
- Modify: `skills/project-build/references/sittings.md` (new `## 2a. A planning milestone`; `ground.js` arguments in §2; two items in §4; the last sentence of §3a's lean paragraph)
- Modify: `skills/project-build/SKILL.md` (§2 the lean sentence, §4 one sentence, §8 the do-not-run-ahead list); `README.md:73`
- Modify: `tests/workflow_mock.js` (record prompts)
- Test: `tests/test_skill_package.py`

**Interfaces:**
- Consumes: the Notes line `- **Planning milestone:** yes`.
- Produces: `ground.js` argument `planning: boolean` (default false); `workflow_mock.js` output gains `prompts: string[]`, one per call, in call order.

- [ ] **Step 1: Write the failing tests**

```python
@needs_node
def test_a_planning_milestones_documents_are_marked_and_reviewers_accept_it():
    out = _mock("ground.js", "plain", {**GROUND_ARGS, "planning": True})
    assert out["result"]["stoppedAt"] is None
    ground, review = out["prompts"][0], out["prompts"][1]
    assert 'every task that writes a document ends with "**Checked:** yes"' in ground
    assert "A task that only writes documents is never marked" not in ground
    assert "the task is to decide" in ground
    assert "runs this feature's own tests" not in ground, "documents have no tests of their own"
    assert "the mark is right on every task that writes a document" in review
    assert "a task that needs a decision nobody has made" not in review


@needs_node
def test_any_other_milestones_documents_stay_unmarked():
    out = _mock("ground.js", "plain", GROUND_ARGS)
    assert "A task that only writes documents is never marked" in out["prompts"][0]
    assert "the task is to decide" not in out["prompts"][0]
    assert "a task that needs a decision nobody has made" in out["prompts"][1]


def test_a_planning_milestone_and_a_verdict_are_written_where_a_build_reads_them():
    skill = " ".join(_text(BUILD_DIR / "SKILL.md").split())
    sittings = _text(BUILD_DIR / "references" / "sittings.md")
    assert "when the milestone's exit is the owner's verdict" in skill
    assert "its evidence file does not record *continue*" in skill, "a resumed build waits too"
    assert "## 2a. A planning milestone" in sittings
    flat = " ".join(sittings.split())
    assert "*recommended, not confirmed*" in flat and "`tune in play`" in flat
    assert "promote nothing before the verdict" in flat
    assert "never covered by \"accept all\"" in flat and "milestone outline" in flat
    for text in (flat, skill, " ".join(_text(ROOT / "README.md").split())):
        assert "has not been measured" not in text
```

- [ ] **Step 2: Run them to see them fail.** Run: `python -m pytest tests/test_skill_package.py -k "planning or unmarked" -q`. Expected: 3 failed (`KeyError: 'prompts'`, and the missing text).

- [ ] **Step 3: Record prompts in the mock**: push `prompt` in `agent()` beside `calls.push(label)`, and add `prompts` to the printed object.

- [ ] **Step 4: Add `planning` to `ground.js`**

Document it in the argument comment. When true, lean or thorough: the marking text is replaced by one saying every task that writes a document ends with "**Checked:** yes", as the contract for all later work, that no reason per mark is owed, and that Verify is the buildable check of the project's workflow file, worked by hand on one example; the last line of every plan becomes `python tools/check_docs.py --root .` reporting no errors, since a planning milestone has no tests of its own; the ADR-and-holes bullet becomes: the task is to decide, so a plan picks a value and says it is marked *recommended, not confirmed* or `tune in play`, and only scope, money, a licence or a pillar becomes a need; the reviewers' mark clause becomes "the mark is right on every task that writes a document", and "a task that needs a decision nobody has made" becomes "a task that leaves scope, money, a licence or a pillar to an agent". When false, every prompt is byte for byte what it is today.

- [ ] **Step 5: Edit the two documents**

`sittings.md` §2a: how the lead recognises a planning milestone (the Notes line), that it passes `planning: true` to Ground and stages every document task with `check: true`, and a fixed paragraph for `rules` in its feature runs with the same decide-and-mark rule. §4 gains an item: a milestone whose exit is the owner's verdict is closed with that criterion "not checked"; its close is told in `rules` to promote nothing before the verdict; the verdict, when it comes, is written into the evidence file in the commit that records the reply; *change* and *stop* are carried out as the project's workflow file says. The verdict is a need of kind external reading, never covered by "accept all", and Next stays `owner` until it is recorded. §4 item 1 also says that `notes` names the production plan's milestone outline, by path and section, when the project has one, for the roadmap review to read when it promotes a sketch. `SKILL.md` §4 gains: "Do not ground a milestone while the one before it exits on the owner's verdict and its evidence file does not record *continue*: ask for the verdict and stop, whatever the gate style." Its §8 list gains "when the milestone's exit is the owner's verdict and it has not been given". The kit still says in three places that lean checking has not been measured; `sittings.md` §3a, `SKILL.md` §2 and `README.md:73` now say it has been measured on one small build, citing `budget.md §9` by each file's own path form.

- [ ] **Step 6: Run the suite and the linter** (same expected output). Confirm the unchanged case: `git stash` is not used; instead compare `prompts` of the non-planning mock run against the same run on `git show main:skills/project-build/assets/workflows/ground.js` saved outside the repository. Expected: identical.

- [ ] **Step 7: Commit**: `git add README.md tests skills/project-build && git commit -m "project-build: planning milestones get a checker, and a verdict stops the next Ground"`

### Task 8: Dry runs, and the release

**Files:**
- Create: `evals/release-w-<date>.md`
- Modify: `skills/project-bootstrap/SKILL.md`, `skills/idea-to-design/SKILL.md`, `skills/project-build/SKILL.md`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `AGENTS.md` (version `2.22.0`)

**Interfaces:**
- Consumes: everything above.

- [ ] **Step 1: Prepare two invented games** in fresh repositories under `evals/runs/` (ignored by git), each with C0's five answers and a one-page brainstorm written by you: a one-thumb puzzle game (`small`) and a four-player arena game with accounts (`online`). Invent both; borrow nothing from a real project.

- [ ] **Step 2: Run pass one on each**, following the changed skill literally: one fresh agent a document, a different one reading it, the contradiction pass after each group. Answer each group's gate with "next", and count the gates. Stop at the roadmap.

- [ ] **Step 3: Judge each** with a fresh agent that wrote none of it and did not write the profile, against spec §13's five criteria, asking for the evidence line by line. Criterion 2: it works one example from `core-rules.md` by hand and lists every rule it had to invent.

- [ ] **Step 4: Fix the kit, not the runs.** Every failed criterion becomes an edit to the reference that caused it, with a test where a phrase can hold it; then repeat the failed run once. A criterion that still fails is reported to the owner, and the release waits.

- [ ] **Step 5: Re-run the scenarios the changed text touches**: `docs-rich-greenfield`, `compressed-mode`, `one-design-doc`, `generation`, `route-build`, `game-size-question`. Expected: every assertion passes, or fails the same way on `main`. Then ask the owner whether to try the `mmo` size privately on their own design documents, outside this repository; run it on a yes, and take nothing from it into the kit but fixes to general rules.

- [ ] **Step 6: Bump the six places to `2.22.0`** and write the release note in the shape of `evals/release-u-2026-12-09.md`: what changed, results as a table, limits. The limits say that the counts, days and milestones are guesses, that no game has been built on the profile, and that the `mmo` size has been checked only against an existing design, if the owner agreed to that trial, or not at all.

- [ ] **Step 7: Final check and commit**

Run: `python -m pytest tests -q`, the linter, and `git grep -n "2\.21\.1" -- skills .claude-plugin AGENTS.md` (expected: no output).

```bash
git add AGENTS.md .claude-plugin skills evals/release-w-*.md
git commit -m "Kit 2.22.0: a game profile, from a prototype to an MMO"
```

- [ ] **Step 8: Hand over.** Report the results and ask the owner whether to push and open the pull request.
