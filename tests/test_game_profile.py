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
