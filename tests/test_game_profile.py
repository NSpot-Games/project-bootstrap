"""The game profile: its sizes, its documents, and the templates a game project copies."""
import csv
import datetime as dt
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
    for doc in ALWAYS:
        assert [rows[doc][SIZES.index(s)] for s in ("online", "mmo")] == ["file", "file"], doc
    design = "`<project>/docs/design/"
    pointers = {(d, s): rows[d][i] for d in ALWAYS for i, s in enumerate(SIZES) if rows[d][i] not in ("file", "–")}
    assert pointers == {
        ("example-<instance>.md", "prototype"): f"section of {design}core-rules.md`",
        ("architecture.md", "prototype"): f"section of {design}<product>-design.md`",
        ("shared-numbers.md", "small"): f"section of {design}core-rules.md`",
    }


HEADINGS = ["Which documents, by size", "The documents every game has", "By system", "From online up",
            "At MMO size", "The common outline"]
SYSTEMS = ["Enemies and AI", "Characters and builds", "Items", "Crafting", "Economy", "Shop and monetisation",
           "Levels or zones", "Traversal", "Quests and events", "Story and cast", "Procedural generation",
           "Player creation", "Versus play", "Side modes", "Localisation", "Live generative AI"]
ONLINE = {"Network rules and servers": "network-and-servers.md",
          "Accounts, privacy and moderation": "accounts-and-moderation.md",
          "Cheating and abuse": "cheating-and-abuse.md", "Telemetry": "telemetry.md",
          "Live operations and running cost": "live-operations.md"}
MMO = {"System map": "system-map.md", "World capacity and zones": "world-capacity.md",
       "Persistence, migration and restore": "persistence.md", "Social structure": "social-structure.md",
       "Economy sources, drains and simulation": "systems/economy.md", "Content pipeline": "content-pipeline.md",
       "Weekly and returning-player loop": "weekly-loop.md", "End of service": "end-of-service.md"}


def _entries(section):
    """Each `- **Name**` entry of a section, with its text collapsed to one line."""
    found = re.findall(r"^- \*\*(.+?):?\*\*(.*?)(?=^- \*\*|^\S|\Z)", section, re.M | re.S)
    return {name: " ".join(body.split()) for name, body in found}


def test_the_catalogue_has_an_entry_for_every_document_and_system():
    text = _text(GAME_REFS / "documents.md")
    assert re.findall(r"^## (\d+)\. (.+)$", text, re.M) == [(str(i), h) for i, h in enumerate(HEADINGS, 1)]
    assert re.findall(r"^### 2\.(\d+) `<project>/docs/design/(.+)`$", _section(text, 2), re.M) == [
        (str(i), d) for i, d in enumerate(ALWAYS, 1)]
    systems = _entries(_section(text, 3))
    assert list(systems) == SYSTEMS
    assert all("?" in body for body in systems.values()), "every system asks its questions"
    for number, documents in ((4, ONLINE), (5, MMO)):
        entries = _entries(_section(text, number))
        assert list(entries) == list(documents)
        for name, file in documents.items():
            assert f"`<project>/docs/design/{file}`" in entries[name], name
            assert "?" in entries[name] or name == "System map", name
    outline = re.findall(r"^\d+\. \*\*(.+?)[:.]?\*\*", _section(text, 6), re.M)
    template = re.findall(r"^## \d+\. (.+)$", _text(GAME_TEMPLATES / "system.md"), re.M)
    assert outline == template


COVERAGE = {
    1: ["core loop", "controls and camera", "HUD and menus", "first session", "progression", "content",
        "difficulty and failure", "balance", "art", "animation", "effects", "audio", "story and text",
        "accessibility", "saves", "settings", "performance", "telemetry", "crash reports", "localisation", "testing",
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
    assert "error(s)," in r.stdout, "the linter did not finish: " + r.stdout + r.stderr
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
    project = _text(GAME_TEMPLATES / "workflow-planning.md")
    project = project[project.index("### 11.5 "):project.index("### 11.6 ")]
    for text in (_section(_text(GAME_REFS / "planning.md"), 6), project):
        assert re.findall(r"^(\d+)\. ", text, re.M) == list("12345")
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
    for name in ("workflow-planning.md", "system.md"):
        assert f"assets/templates/game/{name}" in section, "a project that asks for it gets the rules its agents read"


def test_the_outline_exception_is_written_where_the_rule_is():
    for p in (SKILL_DIR / "references" / "core" / "doc-kinds.md", SKILL_DIR / "assets" / "templates" / "DOCS.md"):
        line = next(ln for ln in _text(p).splitlines() if ln.startswith("- Something to build"))
        assert "Never a design doc" in line and "provisional milestone outline" in line, p.name


def test_the_planning_section_a_prototype_keeps_lints_clean_and_stands_alone(tmp_path):
    head, *parts = re.split(r"^(?=### )", _text(GAME_TEMPLATES / "workflow-planning.md"), flags=re.M)
    kept = ["11.3", "11.7", "11.8"]
    parts = [p for p in parts if p.split()[1] in kept]
    assert [p.split()[1] for p in parts] == kept
    assert set(re.findall(r"§(11\.\d)", "".join(parts))) <= set(kept), "no pointer to a subsection left out"
    project = tmp_path / "project"
    shutil.copytree(ROOT / "tests" / "fixture" / "valid", project)
    before = _lint(project)
    workflow = project / "docs" / "WORKFLOW.md"
    workflow.write_text(_text(workflow) + "\n" + head.splitlines()[0] + "\n\n" + "".join(parts), encoding="utf-8")
    assert _lint(project) == before


def test_the_one_page_system_document_says_what_it_holds():
    text = _section(_text(GAME_REFS / "planning.md"), 3)
    page = text[text.index("**The page for a system** holds:"):text.index("**Who writes.**")]
    items = [" ".join(i.split()) for i in re.findall(r"^- (.*?)(?=^- |^\S|\Z)", page, re.M | re.S)]
    for item, held in zip(items, ["owns", "takes and gives", "must keep", "rules in outline", "data record",
                                  "scope tier", "decisions"], strict=True):
        assert held in item, held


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


def _project_prototype_rules():
    text = _text(GAME_TEMPLATES / "workflow-planning.md")
    return text[text.index("### 11.3 "):text.index("### 11.4 ")]


def _assert_verdict_actions(text):
    bullets = {label.lower(): " ".join(body.split()) for label, body in
               re.findall(r"^- \*(\w+)\*: (.*?)(?=^- |^\S|\Z)", text, re.M | re.S)}
    assert list(bullets) == ["continue", "change", "stop"]
    actions = {"continue": ["the next milestone may start", "promotes the next sketch"],
               "change": ["next free ID", "corrects the documents", "where one exists, depend on it",
                          "A verdict follows its close under these same rules"],
               "stop": ["to `dropped`", "with an ADR that says why", "The prototype milestone stays `done`"]}
    for label, phrases in actions.items():
        for phrase in phrases:
            assert phrase in bullets[label], (label, phrase)
            assert not any(phrase in body for other, body in bullets.items() if other != label), (label, phrase)


def test_each_verdict_has_its_own_action_in_the_kit_and_in_the_project():
    for text in (_text(GAME_REFS / "prototype.md"), _project_prototype_rules()):
        _assert_verdict_actions(text)
    assert "`references/profiles/game/prototype.md`" in _section(_text(GAME_REFS / "planning.md"), 5)


def test_the_project_carries_the_rules_for_building_a_prototype():
    kit, project = _flat(GAME_REFS / "prototype.md"), " ".join(_project_prototype_rules().split())
    for rule in ("one after another", "drop the goal first", "Never cut the pack",
                 "Ask when the toys feature closes", "the work stops for it", "Only when the owner has said not to wait",
                 "propose what the reply does not say", "ask the owner whether to grow", "The choice binds the prototype only",
                 "No credits are spent before the verdict *continue*",
                 "only when a review approves that part by name", "it never judges whether the game is fun",
                 "A reached pass line is the recommendation to continue, never the verdict itself",
                 "The feature that develops the kept toy corrects", "long-term retention",
                 "the feature that builds the loop saves its playable instance in the example folder",
                 "The close sets the prototype milestone `done` when its features are ticked and the playtest "
                 "pack opens; the evidence file lists the verdict and the pass line as not checked yet"):
        assert rule in kit and rule in project, rule


def test_a_frozen_document_changes_only_with_the_owners_acceptance():
    for path in (GAME_REFS / "planning.md", GAME_TEMPLATES / "workflow-planning.md"):
        text = _flat(path)
        assert "While it is `proposed`, the frozen documents stay as they are" in text, path.name
        assert "The commit that records the owner's acceptance in the ADR also edits every document" in text, path.name
        assert "Changing a value marked `tune in play` takes no ADR." in text, path.name


CAPABILITIES = ["engine", "server", "concept art", "mesh", "rig", "motion", "sound", "music", "voice", "maps",
                "strings", "unit test", "play driver", "visual check", "simulator", "load bots",
                "crash reports", "telemetry", "release"]
GAPS = ["purchases", "hosting", "CI"]  # needed, and no candidate was read: technology.md §3 says so
PRODUCTS = ("Godot", "Unity", "Unreal", "Phaser", "Three.js", "Babylon", "Svelte", "Colyseus", "Nakama",
            "SpacetimeDB", "Blender", "Tripo", "Meshy", "ElevenLabs", "Higgsfield", "Sentry", "Playwright",
            "TypeScript", "Capacitor", "PixiJS", "PlayCanvas", "MonoGame", "GDScript", "Node.js", "Redis",
            "PostgreSQL", "World of ClaudeCraft", "OpenAI", "FLUX", "TRELLIS", "SkinTokens", "Quaternius",
            "Stable Audio", "ACE-Step", "VoxCPM2", "Tiled", "Terrain3D", "Gettext", "Translate Toolkit", "i18next",
            "Vitest", "GdUnit4", "GUT", "Gauntlet", "godot-e2e", "AltTester", "pixelmatch", "BugSplat", "PostHog",
            "GameAnalytics", "butler", "itch.io", "Steam", "SteamPipe", "fastlane")


def _candidate_rows(section):
    return [ln for ln in section.splitlines() if ln.startswith("| ") and "https://" in ln]


def _without_a_candidate(rows):
    """The capabilities no row's first cell names: `rig`, `engine: 2D PC`, `engine and server: MMO`."""
    named = {part.strip() for r in rows for part in r.split("|")[1].split(":")[0].lower().split(" and ")}
    return [name for name in CAPABILITIES if name not in named]


def test_every_capability_says_when_it_is_needed_and_what_proves_it():
    rows = [ln for ln in _section(_text(GAME_REFS / "technology.md"), 2).splitlines() if ln.startswith("| ")]
    body = {r.split("|")[1].strip().lower(): r for r in rows}
    for name in CAPABILITIES:
        assert name in body, name
        assert all(c.strip() for c in body[name].strip("|").split("|")), name


def test_a_capability_has_a_candidate_or_is_named_as_a_gap():
    text = _text(GAME_REFS / "technology.md")
    named = [r[0].lower() for r in _rows(_section(text, 2), "| ") if not r[0].startswith(("Capability", "---"))]
    assert sorted(named) == sorted(n.lower() for n in CAPABILITIES + GAPS)
    gaps = _part(GAME_REFS / "technology.md", "**Gaps on that day.**", "## 4. ").lower()
    for name in GAPS:
        assert name.lower() in gaps, name


def test_every_candidate_carries_a_source_and_the_day_it_was_checked():
    section = _section(_text(GAME_REFS / "technology.md"), 3)
    rows = _candidate_rows(section)
    kinds = " ".join(r.split("|")[1].lower() for r in rows)
    for kind in ("puzzle", "2d browser", "mobile", "3d browser", "stylised 3d", "realistic 3d", "sessions", "mmo"):
        assert kind in kinds, kind
    assert _without_a_candidate(rows) == []
    assert _without_a_candidate([r for r in rows if not r.startswith("| rig |")]) == ["rig"], "the check sees a gap"
    table = [ln for ln in section.splitlines() if ln.startswith("| ") and not ln.startswith("| For")]
    assert table == rows, "a row without a source"
    for r in rows:
        *_, source, checked = [c.strip() for c in r.strip().strip("|").split("|")]
        assert source.startswith("https://"), r
        assert dt.date.fromisoformat(checked) <= dt.date.today(), "a row checked in the future"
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


PROFILE = SKILL_DIR / "references" / "profiles" / "game.md"


def test_the_profile_is_short_and_points_at_its_four_references():
    text = _text(PROFILE)
    assert len(text.splitlines()) <= 110
    for name in ("documents", "planning", "prototype", "technology"):
        assert f"references/profiles/game/{name}.md" in text, name


def _rows(section, start="| `"):
    return [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in section.splitlines() if ln.startswith(start)]


def _profile_tiers(text):
    return {size.strip("`"): (tier, m0) for size, tier, m0 in _rows(_section(text, 5))}


def _profile_sizes(text):
    """Each document's sizes: those at which it is a file, and those the cell says are held elsewhere."""
    found = {}
    for file, _, cell, _ in _rows(_section(text, 2)):
        own, _, elsewhere = cell.partition(";")
        named = re.findall(r"`(\w+)`", own)
        sizes = SIZES if own.strip() == "all" else SIZES[SIZES.index(named[0]):] if own.strip().endswith(" up") else named
        for doc in re.findall(r"`<project>/docs/design/([^`]+)`", file):
            found[doc] = (sizes, re.findall(r"`(\w+)`", elsewhere))
    return found


def _profile_mismatches(text):
    """What the profile says differently from planning.md §1 and documents.md §1, §3, §4 and §5."""
    planned = {r[0].strip("`"): r[2] for r in _rows(_section(_text(GAME_REFS / "planning.md"), 1))}
    tiers, sizes = _profile_tiers(text), _profile_sizes(text)
    wrong = [s for s in SIZES if s not in tiers or tiers[s][0] != planned[s] or "the prototype" not in tiers[s][1]]
    expected = {"systems/<system>.md": SIZES[2:]}
    expected |= {doc: SIZES[3:] for doc in ONLINE.values()}
    expected |= {doc: SIZES[4:] for doc in MMO.values() if doc != "systems/economy.md"}
    held = {}
    for doc, *cells in _rows(_section(_text(GAME_REFS / "documents.md"), 1), "| `<project>"):
        doc = doc.strip("`").removeprefix("<project>/docs/design/")
        expected[doc] = [s for s, c in zip(SIZES, cells) if c == "file"]
        held[doc] = [s for s, c in zip(SIZES, cells) if c.startswith("section of")]
    wrong += [d for d in expected if d not in sizes or sizes[d][0] != expected[d]]
    wrong += [d for d in held if d in sizes and not set(held[d]) <= set(sizes[d][1])]
    return wrong + [d for d in sizes if d not in expected]


def test_the_profile_gives_every_size_a_tier_an_m0_and_its_documents():
    text = _text(PROFILE)
    assert [t for t, _ in _profile_tiers(text).values()] == ["Standard", "Standard", "Full", "Full", "Full"]
    assert _profile_mismatches(text) == []
    five = " ".join(_section(text, 5).split())
    assert "never lite" in five
    assert "already has the verdict *continue*, M0 is the test harness" in five


def test_the_profile_check_sees_a_wrong_tier_m0_or_size():
    text = _text(PROFILE)
    first = next(ln for ln in text.splitlines() if "first-session.md` |" in ln)
    for old, new, found in (("| `online` | Full |", "| `online` | Standard |", "online"),
                            ("| `mid` | Full | the prototype |", "| `mid` | Full |  |", "mid"),
                            (first, first.replace("`small` up", "`mmo`"), "first-session.md")):
        assert text.count(old) == 1 and old != new
        assert _profile_mismatches(text.replace(old, new)) == [found]


def test_the_profile_contract_allows_the_passes_of_full_planning():
    item = next(ln for ln in _text(PROFILE.parent / "README.md").splitlines() if ln.startswith("2. **Design docs**"))
    assert "size column" in item and "pass one" in item and "pass two" in item


def test_games_go_to_the_game_profile_and_nobody_is_moved():
    readme = _text(SKILL_DIR / "references" / "profiles" / "README.md")
    data = _text(SKILL_DIR / "references" / "profiles" / "data-driven-product.md")
    row = [ln for ln in _section(readme, 1).splitlines() if "`references/profiles/game.md`" in ln]
    assert len(row) == 1 and row[0].startswith("| A game:"), "only a game is sent there"
    flat = " ".join(data.split())
    assert "Anything that is played goes to `references/profiles/game.md`" in flat
    assert "A project already on this profile stays on it" in flat
    assert "eight project profiles" in _text(ROOT / "README.md")


def test_a_game_owns_its_server_and_security_documents():
    readme = _text(SKILL_DIR / "references" / "profiles" / "README.md")
    composing = readme[readme.index("## 3a."):readme.index("## 4.")]
    assert "A `game` project borrows neither" in " ".join(composing.split())
    assert "The `game` profile also takes a size" in " ".join(_section(readme, 4).split())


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
    assert "never over a file the bootstrap already wrote" in four[:four.index("1a.")], "the guard comes before the copying"
    step = four[four.index("1a."):four.index(" 2. Copy")]
    assert step.startswith("1a. For the `game` profile, or full planning on request"), "no other project gets these"
    every, larger = step.split("From `small` up:")
    for held in ("workflow-planning.md", "asset-register.csv", "`prototypes` in `exclude`", "`game (<size>)`"):
        assert held in every and held not in larger, held
    for held in ("system.md", "content-manifest.csv", "Notes line", "the prototype's verdict",
                 "unless the verdict *continue* already exists", "`<project>/docs/OPEN-QUESTIONS.md`"):
        assert held in larger and held not in every, held
    assert "At `prototype` size M0 is the only milestone: write no next one" in three


def test_a_roadmap_with_m0_alone_lints_clean(tmp_path):
    project = tmp_path / "project"
    shutil.copytree(ROOT / "tests" / "fixture" / "valid", project)
    docs = project / "docs"
    before = _lint(project)
    text = _text(docs / "roadmap.md")
    (docs / "roadmap.md").write_text(text[:text.index("### M1 ")] + text[text.index("## Explicitly deferred"):], encoding="utf-8")
    (docs / "milestones" / "M1.md").unlink()
    shutil.rmtree(docs / "plans" / "M1")
    (docs / "plans" / "M0" / "M0-02-old-thing.md").unlink()
    m0 = _text(docs / "milestones" / "M0.md").replace(
        "- ~~M0-02 — Old thing~~ moved to M1-02", "- [ ] M0-02 — The kept toy\n- [ ] M0-03 — The playtest pack")
    m0 = m0.replace("**Status:** done", "**Status:** in progress").replace("[x]", "[ ]")
    (docs / "milestones" / "M0.md").write_text(m0, encoding="utf-8")
    plan = docs / "plans" / "M0" / "M0-01-fold-schema-gaps.md"
    plan.write_text(_text(plan).replace("**Status:** done", "**Status:** grounding"), encoding="utf-8")
    questions = _text(docs / "OPEN-QUESTIONS.md")
    (docs / "OPEN-QUESTIONS.md").write_text(questions[:questions.index("| How many")], encoding="utf-8")
    subprocess.run([sys.executable, str(SKILL_DIR / "scripts" / "check_docs.py"), "--root", str(project), "--fix"],
                   capture_output=True)
    after = _lint(project)
    assert "M1" not in _text(docs / "CURRENT.md") and set(after) <= set(before), after


def test_a_game_with_code_and_a_one_sitting_request_have_one_rule_each():
    planning = _text(GAME_REFS / "planning.md")
    nine, three, seven = (" ".join(_section(planning, n).split()) for n in (9, 3, 7))
    assert "Its only code is a prototype.** It is not brownfield" in nine and "It holds product code." in nine
    assert "keeps the groups, their order, the readers, the contradiction passes and the three gates" in three
    assert "`P1` in the roadmap is the `slice` tier" in seven
    skill = _text(SKILL_DIR / "SKILL.md")
    for start, end, cited in (("## 1. ", "## 1a.", "§9"), ("## 3a.", "## 4.", "§3"), ("## 6. ", "## 6a.", "§9")):
        assert f"`references/profiles/game/planning.md {cited}`" in skill[skill.index(start):skill.index(end)], start


def test_an_existing_game_design_is_read_against_the_coverage_map():
    adoption = _text(SKILL_DIR / "references" / "core" / "adoption.md")
    flat = " ".join(adoption[adoption.index("## 4. Docs-first"):].split())
    for cited in ("planning.md §2", "technology.md §4", "planning.md §9", "planning.md §3"):
        assert f"`references/profiles/game/{cited}`" in flat, cited


# --------------------------------------------------------------------------- how a group is written, checked and handed over

def _part(path, start, end):
    text = _text(path)
    return " ".join(text[text.index(start):text.index(end, text.index(start))].split())


def _passes():
    return (_part(GAME_REFS / "planning.md", "## 4. ", "## 5. "),
            _part(GAME_TEMPLATES / "workflow-planning.md", "### 11.4 ", "### 11.5 "))


def test_the_contradiction_passes_look_for_rules_that_differ_and_have_one_end():
    for text in _passes():
        for phrase in ("two rules give different behaviour", "every number with two values",
                       "every word used with two meanings", "that nobody made", "has no row in",
                       "two builders who each followed one side would build different things",
                       "A number with two values always does", "After the fourth pass they stop",
                       "Nothing left.", "Left to the owner:",
                       "changes the build is fixed too", "how it was fixed and that no pass has read the fix",
                       "one more pass or go on", "One more pass ends by the same rule",
                       "No agent of a pass has made an earlier pass or a fix",
                       "made by four fresh agents, one for each line of the list",
                       "opens both places of every item, drops an item where both sides can hold as written",
                       "reads the set once for each of the four kinds", "the Verification log of"):
            assert phrase in text, phrase
        assert "let it stand" not in text and "let stand" not in text, "no unfixed contradiction stays"
    kit = _passes()[0]
    assert "after the last group, Shape, it is every design document the project has by then" in kit
    assert "From `mid` up every pass is made by four fresh agents" in kit
    assert "In a `small` game one agent makes each pass" in _passes()[1], "the project's own file says which sizes share"
    assert "A session that resumes and finds neither goes on with the next pass" in kit


def test_planning_is_complete_when_the_passes_have_ended():
    for text in (_part(GAME_REFS / "planning.md", "## 6. ", "## 7. "),
                 _part(GAME_TEMPLATES / "workflow-planning.md", "### 11.5 ", "### 11.6 ")):
        assert ("have ended: the last pass found nothing that changes the build and its wording items are fixed, "
                "or every item is fixed and the owner has said to go on") in text


def test_a_build_ends_the_contradiction_passes_by_the_same_rule():
    build = ROOT / "skills" / "project-build"
    ground, sittings = _flat(build / "assets" / "workflows" / "ground.js"), _flat(build / "references" / "sittings.md")
    passes = _flat(build / "assets" / "workflows" / "passes.js")
    assert "its line of counts in the plan's Verification log" in ground.replace("\\'", "'")
    assert "that pass run again" not in ground, "the passes check themselves"
    for phrase in ("Fix every item of the list", "Nothing left.", "Left to the owner:", "add its row to the open-questions file"):
        assert phrase in passes, phrase
    for phrase in ("no pass has read the fixes", "On *go on*", "On *one more pass*", "into the plan's Verification log",
                   "every item is already fixed when you post the need"):
        assert phrase in sittings, phrase
    assert "the contradiction passes of a planning milestone" in _flat(build / "references" / "needs-and-gates.md")


def test_a_reader_or_a_check_that_changes_nothing_leaves_a_record():
    three = _part(GAME_REFS / "planning.md", "## 3. ", "## 4. ")
    assert "`git commit --allow-empty`" in three and "nothing found." in three


def test_the_glossary_of_a_game_is_seeded_by_one_rule():
    assert "Seed the glossary with them too" not in _text(PROFILE)
    assert "`references/profiles/game/documents.md §2.11`" in _section(_text(PROFILE), 3)
    assert "unless pass one of a game wrote it" in _skill()


def test_a_small_games_system_has_the_same_way_out_of_the_core_rules_in_both_texts():
    for path in (GAME_REFS / "documents.md", GAME_TEMPLATES / "workflow-planning.md"):
        text = _flat(path)
        assert "about 60 lines" in text and "docs/design/systems/<system>.md`" in text, path.name


def test_the_buildable_check_of_the_core_rules_has_a_starter_and_a_record():
    three = _part(GAME_REFS / "planning.md", "## 3. ", "## 4. ")
    assert "the lead has a fresh agent run the buildable check (§6) on them" in three
    assert "Buildable check, core rules: passed" in three


def test_the_gate_message_has_a_place_for_everything_the_owner_needs():
    gate = _part(GAME_REFS / "planning.md", "**The gates.**", "**Without agents**")
    places = ["budget mismatch", "left to the owner", "the group's documents by path", "each open question the group raised",
              "documents already past their gate", "self-check counts", "the counts of the contradiction passes", "review line"]
    assert [gate.index(p) for p in places] == sorted(gate.index(p) for p in places)


def test_writers_at_work_together_edit_only_their_own_document():
    three = _part(GAME_REFS / "planning.md", "## 3. ", "## 4. ")
    assert "each agent edits and commits only its own document" in three
    assert "the page that owns the state the rule changes" in three
    assert "the core rules first and alone, read and fixed" in three and "the production plan last" in three
    assert "each wave is written, edited by the lead, read and fixed before the next one starts" in three
    assert "the core rules before the example instance" in _skill()


def test_the_catalogue_covers_the_glossary_and_gives_each_number_one_home():
    text = _text(GAME_REFS / "documents.md")
    assert "### 2.11 `<project>/docs/GLOSSARY.md`" in text
    numbers = " ".join(text[text.index("### 2.9 "):text.index("### 2.10 ")].split())
    settles = numbers[numbers.index("**Settles:**"):numbers.index("**Small:**")]
    assert "`tune in play`" in settles, "at every size, not only the larger ones"
    for place in ("a worked example", "count table", "a decision"):
        assert place in settles, place


def test_the_small_core_rules_have_fixed_headings_with_decisions_last():
    text = _text(GAME_REFS / "documents.md")
    small = " ".join(text[text.index("### 2.2 "):text.index("### 2.3 ")].split())
    assert re.findall(r"(\d)\. \*([^*]+)\*", small) == [
        ("1", "Shared numbers"), ("2", "Rules of the core loop"), ("3", "Data records"), ("4", "Worked examples"),
        ("5", "What the rules engine may depend on"), ("6", "Systems"), ("7", "Decisions")]


def test_the_page_for_a_system_says_which_heading_takes_each_point():
    page = _part(GAME_REFS / "planning.md", "**The page for a system** holds", "**Who writes.**")
    assert re.findall(r"\(heading (\d+)\)", page) == ["1", "2", "3", "4", "5", "6", "9", "10"]
    assert "not how long it is" in page


def test_the_coverage_map_says_what_an_out_row_and_an_unwritten_document_carry():
    head = _part(GAME_TEMPLATES / "coverage.md", "Before the first use", "## 1. ")
    for phrase in ("`–`", "move its `privacy` row", "a row of its own", "when it will be written",
                   "the section that holds its content"):
        assert phrase in head, phrase


def test_the_core_loop_and_the_loops_around_it_are_two_things():
    three = " ".join(_section(_text(PROFILE), 3).split())
    assert "| core loop | what the player does again and again inside one" in three
    assert "the core loop and the loops around it" in _flat(GAME_REFS / "documents.md")


def test_the_technology_check_has_a_score_and_the_missing_capabilities():
    text = _text(GAME_REFS / "technology.md")
    rows = {r[0] for r in _rows(_section(text, 2), "| ")}
    assert {"purchases", "hosting", "CI"} <= rows
    assert "**Purchases, hosting and CI:**" in _section(text, 3), "no candidate was read, and the text says so"
    four = " ".join(_section(text, 4).split())
    assert "its score on the seven points of §1" in four and "never the kit" in four


def test_the_production_plan_names_its_units_and_its_horizon():
    plan = _part(GAME_REFS / "documents.md", "### 2.8 ", "### 2.9 ")
    assert "owner hours, credits and money" in plan and "weeks" in plan
    assert "The horizon ends with" in _part(GAME_REFS / "planning.md", "## 8. ", "## 9. ")
    assert "the public test closes the `slice` tier" in _part(GAME_REFS / "planning.md", "## 7. ", "## 8. ")


def test_a_constructed_example_is_marked_and_the_prototype_replaces_it():
    four = " ".join(_section(_text(PROFILE), 4).split())
    assert "constructed stand-in" in four and "`example-<instance>`" in four
    for text in (_flat(GAME_REFS / "prototype.md"), " ".join(_project_prototype_rules().split())):
        assert "beside the constructed one" in text
    for text in (_flat(GAME_REFS / "planning.md"), _flat(GAME_TEMPLATES / "workflow-planning.md")):
        assert "rewritten on the instance the prototype saved" in text


# --------------------------------------------------------------------------- what an interrupted or repeated check does

def test_a_buildable_check_finds_undecided_rules_and_has_an_end():
    for text in (_part(GAME_REFS / "planning.md", "## 6. ", "## 7. "), _passes()[1]):
        assert "so is any rule the checker sees to be undecided, even if the example does not reach it" in text
        assert "after a third check that fails, stop and put the finding to the owner" in text
        assert ("a system whose scope tier is not open, and a point that an open-question row holds with its assumption "
                "stated.") in text
    kit, project = _part(GAME_REFS / "planning.md", "## 6. ", "## 7. "), _passes()[1]
    assert "Not findings: in pass one, a heading that says it waits for a later group or for pass two; at any time," in kit
    left = ('In a document of the open tier a heading, or a part of one, that still reads "Left to pass two." is a finding, '
            'unless it belongs only to a scope tier that is not open.')
    assert left in project and "waits for a later group" not in project, "the project's file is read in pass two only"


def test_a_resumed_group_finds_the_reader_the_edits_and_the_end_of_the_passes():
    three = _part(GAME_REFS / "planning.md", "## 3. ", "## 4. ")
    assert '"Reader, <group>, <document>: <n> found, fixed."' in three
    assert '"Reader, <group>, <document>: nothing found."' in three
    resume = three[three.index("**A session that resumes**"):]
    assert "names a reader for in this group" in resume, "at small size one document is read in every group"
    assert 'in its commit body under "Needed elsewhere:"' in three
    assert "listed as needed elsewhere that no document holds" in resume
    assert "set the group's rows in the coverage map and commit them, then run the contradiction passes" in three
    assert ("When the fourth pass, or one after it, found an item that changes the build, the commit that fixes them says "
            '"Left to the owner:') in _passes()[0]
    assert "every run of a build that holds several" in _passes()[1]


def test_opening_a_scope_tier_is_asked_and_waited_for():
    project = _part(GAME_TEMPLATES / "workflow-planning.md", "### 11.2 ", "### 11.3 ")
    for text in (project, _part(GAME_REFS / "planning.md", "## 7. ", "## 8. ")):
        assert "asks the owner whether to open the next" in text
        assert "no milestone of that tier is grounded, even one already `planned`" in text


def test_a_tiers_planning_covers_the_second_technology_check():
    for text in (_part(GAME_REFS / "planning.md", "## 5. ", "## 6. "),
                 _part(GAME_TEMPLATES / "workflow-planning.md", "### 11.1 ", "### 11.2 ")):
        assert "for the `slice` tier, the second technology check, before the documents that rest on its result" in text


def test_the_held_gaps_are_answered_with_the_verdict():
    for text in (_flat(GAME_REFS / "prototype.md"), " ".join(_project_prototype_rules().split())):
        assert "With the verdict the owner also answers the gaps held in the milestone's Notes" in text
        assert "corrects what cites" in text, "the deleted instance's README is cited"


def test_the_prototypes_core_rules_can_grow_without_renumbering():
    text = _text(GAME_REFS / "documents.md")
    line = text[text.index("- **Prototype:** the numbered rules"):text.index("- **Small:** also holds the shared numbers")]
    line = " ".join(line.split())
    assert "It uses the numbered headings of the Small line" in line
    assert "It names the example folder" in line


def test_a_game_means_a_project_on_the_game_profile():
    assert 'From here on, "a game" means a project on the `game` profile.' in _skill()
    assert "A project on the `game` profile is the exception" in _text(SKILL_DIR / "references" / "core" / "tiers.md")


def test_full_planning_on_request_takes_the_places_that_say_a_game():
    assert "For a game, or full planning on request, P1 is as" in _skill()
    assert "So is a project with full planning on request: its tier stays" in _flat(SKILL_DIR / "references" / "core" / "tiers.md")
    assert 'say "a game", they mean such a project too' in _flat(SKILL_DIR / "references" / "core" / "long-horizon.md")


def test_a_small_games_workflow_file_asks_no_more_than_its_documents():
    one = _part(GAME_TEMPLATES / "workflow-planning.md", "### 11.1 ", "### 11.2 ")
    assert "in a game larger than `small` also the time each step of progression takes" in one
    assert "in a game larger than `small` also one approved sample for each" in one
