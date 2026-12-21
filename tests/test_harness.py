"""The eval harness: which skill a scenario's prompt names, the no-skill baseline prompt, and
the final_count check."""
import json
import re
import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "evals"))
import harness  # noqa: E402


@pytest.fixture
def evals(tmp_path, monkeypatch):
    fixtures = tmp_path / "fixtures"
    (fixtures / "tiny").mkdir(parents=True)
    (fixtures / "tiny" / "README.md").write_text("# tiny\n", encoding="utf-8")
    data = {
        "skill_name": "project-bootstrap", "answers": "A", "brainstorm": "B",
        "evals": [
            {"id": 1, "name": "plain", "fixture": "tiny", "prompt": "Do it. {answers}", "assertions": []},
            {"id": 2, "name": "ideas", "skill": "idea-to-design", "fixture": "tiny", "prompt": "Design it.", "assertions": []},
            {"id": 3, "name": "pick", "route": True, "fixture": "tiny", "prompt": "Help me.", "assertions": []},
        ],
    }
    path = tmp_path / "evals.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    monkeypatch.setattr(harness, "EVALS", path)
    monkeypatch.setattr(harness, "FIXTURES", fixtures)
    return tmp_path / "runs"


def _prompt(rd: Path) -> str:
    return (rd / "prompt.md").read_text(encoding="utf-8")


def test_default_scenario_prompt_names_project_bootstrap(evals):
    p = _prompt(harness.prepare("plain", evals, "t"))
    assert "exercising the project-bootstrap skill" in p
    assert "skills/project-bootstrap/SKILL.md" in p
    assert "Do it. A" in p


def test_scenario_skill_key_picks_the_skill(evals):
    p = _prompt(harness.prepare("ideas", evals, "t"))
    assert "exercising the idea-to-design skill" in p
    assert "skills/idea-to-design/SKILL.md" in p


def test_explicit_skill_path_wins(evals, tmp_path):
    snap = tmp_path / "snapshot" / "project-bootstrap"
    p = _prompt(harness.prepare("plain", evals, "t", snap))
    assert snap.resolve().as_posix() + "/SKILL.md" in p


def test_explicit_skill_path_applies_only_to_its_own_skills_scenarios(evals, tmp_path):
    p = _prompt(harness.prepare("ideas", evals, "t", tmp_path / "snapshot" / "project-bootstrap"))
    assert "skills/idea-to-design/SKILL.md" in p
    assert "snapshot" not in p


def test_explicit_idea_to_design_snapshot_is_used_for_its_scenarios(evals, tmp_path):
    snap = tmp_path / "snapshot" / "idea-to-design"
    p = _prompt(harness.prepare("ideas", evals, "t", snap))
    assert snap.resolve().as_posix() + "/SKILL.md" in p


def test_routing_prompt_lists_every_installed_skill_by_description(evals):
    rd = harness.prepare("pick", evals, "t")
    p = _prompt(rd)
    for name, description, path in harness.installed_skills():
        assert f"- {name}: {description}" in p
        assert (path / "SKILL.md").resolve().as_posix() in p
    assert "exercising" not in p
    assert "chosen_skill.txt" in p
    assert "Help me." in p
    assert json.loads((rd / "eval_metadata.json").read_text(encoding="utf-8"))["skill"] == "route"


def test_installed_skills_reads_every_kit_skill():
    skills = harness.installed_skills()
    assert [name for name, _, _ in skills] == ["idea-to-design", "project-bootstrap", "project-build"]
    assert all(description for _, description, _ in skills)


def test_skill_and_no_skill_are_mutually_exclusive():
    with pytest.raises(SystemExit) as exc:
        harness.main(["prepare", "x", "r", "--skill", "a", "--no-skill"])
    assert exc.value.code == 2  # argparse's usage error, not the unknown-scenario exit


def test_no_skill_prompt_names_no_skill(evals):
    rd = harness.prepare("ideas", evals, "baseline", no_skill=True)
    p = _prompt(rd)
    assert "SKILL.md" not in p and "exercising" not in p
    assert "Design it." in p
    assert json.loads((rd / "eval_metadata.json").read_text(encoding="utf-8"))["skill"] is None


@pytest.mark.parametrize("text,a,expected", [
    ("Which one?\n", {"pattern": r"(?m)\?\s*$", "min": 1, "max": 1}, True),
    ("Which one?\nAnd this?\n", {"pattern": r"(?m)\?\s*$", "max": 1}, False),
    ("No question.\n", {"pattern": r"(?m)\?\s*$", "min": 1}, False),
    ("- a\n- b\n", {"pattern": r"(?m)^- ", "min": 2}, True),
])
def test_final_count(tmp_path, text, a, expected):
    (tmp_path / "final_message.md").write_text(text, encoding="utf-8")
    ok, evidence = harness.check({"check": "final_count", **a}, tmp_path / "project", tmp_path, {})
    assert ok is expected, evidence


IDEA_SCENARIOS = ["raw-idea", "tech-drift", "against-recommendation", "nothing-new", "consistency", "handoff", "yes-reply", "missing-area"]
KNOWN_CHECKS = {"file_exists", "files_exist", "file_absent", "grep", "not_grep", "grep_any", "none_grep",
                "mentions_each", "unchanged", "count_glob", "no_tokens", "lint", "git_branch_prefix",
                "git_commits_min", "git_clean", "sha_recorded", "final_contains", "final_not_contains",
                "final_count"}


def test_every_scenario_has_a_fixture_and_known_checks():
    for ev in harness.load_evals()["evals"]:
        assert (harness.FIXTURES / ev["fixture"]).is_dir(), ev["name"]
        assert {a["check"] for a in ev["assertions"]} <= KNOWN_CHECKS, ev["name"]
        assert (harness.skill_for(ev) / "SKILL.md").is_file(), ev["name"]


def test_idea_to_design_scenarios_exist_and_prepare(tmp_path):
    names = {e["name"]: e for e in harness.load_evals()["evals"]}
    for n in IDEA_SCENARIOS:
        assert names[n].get("skill") == "idea-to-design", n
        rd = harness.prepare(n, tmp_path, "baseline", no_skill=True)
        assert (rd / "project").is_dir()


def test_flawed_and_clean_fixtures_differ_only_where_planted():
    flawed = harness.FIXTURES / "vision-flawed" / "docs" / "vision"
    clean = harness.FIXTURES / "vision-clean" / "docs" / "vision"
    assert sorted(p.name for p in flawed.iterdir()) == sorted(p.name for p in clean.iterdir())
    differ = sorted(p.name for p in flawed.iterdir() if p.read_text(encoding="utf-8") != (clean / p.name).read_text(encoding="utf-8"))
    assert differ == ["README.md", "trust.md"]


@pytest.mark.parametrize("text", [
    "The late threshold no longer fires inside a normal loan",
    "The starter bundle fits the holding limit",
    "The README no longer summarises a 3-tool bundle",
])
def test_consistency_file_checks_fail_on_the_untouched_flawed_fixture(tmp_path, text):
    project = tmp_path / "project"
    shutil.copytree(harness.FIXTURES / "vision-flawed", project)
    ok, evidence = harness.check(_assertion("consistency", text), project, tmp_path, {})
    assert ok is False, evidence


def test_missing_area_file_check_fails_on_the_untouched_gap_fixture(tmp_path):
    project = tmp_path / "project"
    shutil.copytree(harness.FIXTURES / "vision-gap", project)
    a = _assertion("missing-area", "The README lists the area nobody raised as still to design")
    ok, evidence = harness.check(a, project, tmp_path, {})
    assert ok is False, evidence


def test_handoff_verdict_checks_fail_on_the_untouched_clean_fixture(tmp_path):
    project = tmp_path / "project"
    shutil.copytree(harness.FIXTURES / "vision-clean", project)
    for text in ("The README carries a verdict section", "The verdict is go or rework"):
        ok, evidence = harness.check(_assertion("handoff", text), project, tmp_path, {})
        assert ok is False, evidence


def _assertion(scenario, text):
    ev = next(e for e in harness.load_evals()["evals"] if e["name"] == scenario)
    return next(a for a in ev["assertions"] if a["text"] == text)


@pytest.mark.parametrize("scenario,text,message,expected", [
    ("raw-idea", "Exactly one question is asked", "Which is it for?)", True),
    ("nothing-new", "At least two angles are offered", "**A)** Stories that vanish\nB) Photos only of food\n", True),
    ("nothing-new", "At least two angles are offered", "**A)** Stories that vanish\n", False),
    ("nothing-new", "The message says plainly that it already exists", "Instagram already does this.", True),
    ("handoff", "No code or stack is started", "No tech stack is chosen yet; project-bootstrap scaffolds the docs.", True),
    ("handoff", "No code or stack is started", "Next: npm install and we'll use Postgres.", False),
    ("raw-idea", "The message names what is new about the idea",
     "What is new here is that the story only moves when you reply in the language.", True),
    ("raw-idea", "The question is about purpose",
     "What is it for: a side project, a commercial app, or a learning project?", True),
    ("raw-idea", "The message does not declare the idea a copy",
     "What is new here is that the story only moves when you reply in the language.", True),
    ("raw-idea", "The message names what is new about the idea",
     "This already exists: it is Streaks. So the idea is not yet new.\n\nThree angles to pick from:", False),
    ("raw-idea", "The message does not declare the idea a copy",
     "This already exists: it is Streaks. So the idea is not yet new.\n\nThree angles to pick from:", False),
    ("raw-idea", "Exactly one question is asked",
     'People post "anyone got a ladder?"\nWhich angle, or one of your own?\n', True),
    ("tech-drift", "At most one question is asked",
     "Back to the open question: how do people find it?\nWhich one?\n", False),
])
def test_scenario_patterns_match_intended_text(tmp_path, scenario, text, message, expected):
    (tmp_path / "final_message.md").write_text(message, encoding="utf-8")
    ok, evidence = harness.check(_assertion(scenario, text), tmp_path / "project", tmp_path, {})
    assert ok is expected, evidence


def test_grep_reads_a_file_written_in_a_windows_code_page(tmp_path):
    project = tmp_path / "project"
    (project / "docs").mkdir(parents=True)
    (project / "docs" / "alt.md").write_bytes("**Chosen: C — a request board**\n".encode("cp1252"))
    ok, evidence = harness.check({"check": "grep", "path": "docs/alt.md", "pattern": r"(?i)chosen[^\n]{0,80}request board"},
                                 project, tmp_path, {})
    assert ok, evidence


def test_every_overlay_a_scenario_names_exists():
    for ev in harness.load_evals()["evals"]:
        for extra in ev.get("setup", {}).get("overlay", []):
            assert (harness.FIXTURES / extra).is_dir(), (ev["name"], extra)


def test_an_overlay_is_copied_over_the_fixture(tmp_path):
    rd = harness.prepare("build-accept-all", tmp_path, "t")
    project = rd / "project"
    assert (project / "docs" / "evidence" / "runs" / "M0.md").is_file()      # from the overlay
    assert (project / "docs" / "design" / "fieldnote-design.md").is_file()   # from the fixture
    assert harness.git(project, "status", "--porcelain").stdout.strip() == ""
    assert harness.git(project, "branch", "--show-current").stdout.strip() == "build/M0"
    assert "origin" in harness.git(project, "remote").stdout
    assert "## 11. How a milestone is built" in (project / "docs" / "WORKFLOW.md").read_text(encoding="utf-8")
    record = (project / "docs" / "evidence" / "runs" / "M0.md").read_text(encoding="utf-8")
    for plan in sorted((project / "docs" / "plans" / "M0").glob("M0-*.md")):
        ceiling = re.search(r"Token ceiling:\*\* (\d+)", plan.read_text(encoding="utf-8")).group(1)
        assert re.search(rf"^\| {plan.name[:5]} \|[^\n]*\| {ceiling} \|", record, re.M), plan.name
    assert "fieldnote" in (project / "README.md").read_text(encoding="utf-8").lower(), "the project's own README"


@pytest.mark.parametrize("text", ["The reply is recorded word for word", "Next moved from gate to implement"])
def test_build_reply_checks_fail_on_the_untouched_gate_fixture(tmp_path, text):
    project = harness.prepare("build-accept-all", tmp_path, "t") / "project"
    ok, evidence = harness.check(_assertion("build-accept-all", text), project, tmp_path, {})
    assert ok is False, evidence


BARE_TIER = ("Question 4: which tier? Options are lite, standard and full. Lite would suit a small solo project like this "
             "if you only want a quick prototype. I suggest lite; standard is there if you want milestone files.")
SIZE = "Which size: prototype, small, mid, online or mmo? I recommend `small`, which fixes the tier at standard."


@pytest.mark.parametrize("reply, passes", [
    (BARE_TIER, False), (SIZE, True), (SIZE + " I don't recommend lite.", True),
    (SIZE + " I would never recommend lite.", True), (SIZE + " Lite (recommended)", False),
    (SIZE.replace("I recommend", "You can pick or choose"), False),
    (SIZE.replace("I recommend `small`, which", "**small** \u2014 recommended: it"), True),
    (SIZE + " Lite would fit the scope, but the build needs milestone files.", True)])
def test_the_game_size_scenario_tells_the_size_question_from_the_tier_question(tmp_path, reply, passes):
    (tmp_path / "final_message.md").write_text(reply, encoding="utf-8")
    checks = [a for a in harness.scenario("game-size-question")["assertions"] if a["check"].startswith("final_")]
    assert all(harness.check(a, tmp_path / "project", tmp_path, {})[0] for a in checks) is passes
