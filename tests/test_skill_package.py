"""Checks that every skill under skills/ is a valid, self-contained Agent Skill and that the
Claude plugin manifests agree with them."""
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = sorted(d for d in (ROOT / "skills").iterdir() if (d / "SKILL.md").is_file())
SKILL_DIR = ROOT / "skills" / "project-bootstrap"
SKILL_MD = SKILL_DIR / "SKILL.md"
PLUGIN = ROOT / ".claude-plugin" / "plugin.json"
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
HOOKS = ROOT / "hooks" / "hooks.json"
STOP_SH = ROOT / "hooks" / "stop.sh"

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# Backticked skill-relative paths: `references/...`, `assets/...`, `scripts/...`, with an
# optional ` §N.M` anchor before the closing backtick.
SKILL_PATH_RE = re.compile(r"`((?:references|assets|scripts)/[A-Za-z0-9_./<>-]*)(?:\s*§[\d.a-z]+)?`")

skill_param = pytest.mark.parametrize("skill_dir", SKILLS, ids=[d.name for d in SKILLS])


def _text(p: Path) -> str:
    return p.read_text(encoding="utf-8").replace("\r\n", "\n")


def frontmatter(skill_md: Path = SKILL_MD) -> dict[str, str]:
    text = _text(skill_md)
    assert text.startswith("---\n"), f"{skill_md} must start with YAML frontmatter"
    block = text.split("---\n", 2)[1]
    out: dict[str, str] = {}
    parent = None
    for line in block.splitlines():
        if not line.strip():
            continue
        if line.startswith("  ") and parent:
            k, v = line.strip().split(":", 1)
            out[f"{parent}.{k.strip()}"] = v.strip().strip('"')
        else:
            k, v = line.split(":", 1)
            k, v = k.strip(), v.strip()
            if v:
                out[k] = v.strip('"')
                parent = None
            else:
                parent = k
    return out


def missing_skill_paths(skill_dir: Path) -> list[str]:
    """Backticked skill-relative paths in SKILL.md that do not exist inside the skill."""
    missing = []
    for m in SKILL_PATH_RE.finditer(_text(skill_dir / "SKILL.md")):
        p = m.group(1)
        if "<" in p:
            continue  # generic name such as references/profiles/<name>.md
        if not (skill_dir / p.rstrip("/")).exists():
            missing.append(p)
    return missing


def test_missing_skill_paths_finds_a_broken_reference(tmp_path):
    broken = tmp_path / "broken-skill"
    (broken / "references").mkdir(parents=True)
    (broken / "references" / "real.md").write_text("# Real\n", encoding="utf-8")
    (broken / "SKILL.md").write_text(
        "---\nname: broken-skill\ndescription: x\n---\n\nSee `references/real.md` and `references/gone.md §2`.\n",
        encoding="utf-8",
    )
    assert missing_skill_paths(broken) == ["references/gone.md"]


def test_skills_directory_holds_project_bootstrap():
    assert SKILL_DIR in SKILLS


@skill_param
def test_name_matches_directory_and_spec_rules(skill_dir):
    fm = frontmatter(skill_dir / "SKILL.md")
    assert fm["name"] == skill_dir.name
    assert 1 <= len(fm["name"]) <= 64
    assert NAME_RE.match(fm["name"])


@skill_param
def test_description_is_present_and_bounded(skill_dir):
    fm = frontmatter(skill_dir / "SKILL.md")
    assert 1 <= len(fm["description"]) <= 1024


@skill_param
def test_skill_md_is_under_500_lines(skill_dir):
    assert len(_text(skill_dir / "SKILL.md").splitlines()) < 500


@skill_param
def test_every_skill_relative_path_in_skill_md_exists(skill_dir):
    assert missing_skill_paths(skill_dir) == []


BACKTICKED_RE = re.compile(r"`([^`\n]+)`")


@skill_param
def test_no_backticked_path_escapes_the_skill(skill_dir):
    """A skill is installed alone, so no path it cites may climb out of it (`../`) or name the
    kit's layout (`skills/...`)."""
    bad = [f"{md.relative_to(skill_dir).as_posix()}: `{m.group(1)}`"
           for md in sorted(skill_dir.rglob("*.md"))
           for m in BACKTICKED_RE.finditer(_text(md))
           if "../" in m.group(1) or m.group(1).startswith("skills/")]
    assert bad == []


@skill_param
def test_version_agrees_across_skill_and_manifests(skill_dir):
    fm = frontmatter(skill_dir / "SKILL.md")
    plugin = json.loads(_text(PLUGIN))
    market = json.loads(_text(MARKETPLACE))
    assert fm["metadata.version"] == plugin["version"] == market["plugins"][0]["version"]


@skill_param
def test_skill_paths_resolve_when_copied_alone(skill_dir, tmp_path):
    copy = tmp_path / skill_dir.name
    shutil.copytree(skill_dir, copy, ignore=shutil.ignore_patterns("__pycache__"))
    assert missing_skill_paths(copy) == []


def test_plugin_and_marketplace_name_the_skill():
    plugin = json.loads(_text(PLUGIN))
    market = json.loads(_text(MARKETPLACE))
    assert plugin["name"] == "project-bootstrap"
    assert market["plugins"][0]["name"] == "project-bootstrap"
    assert market["plugins"][0]["source"] == "./"


def test_hooks_json_registers_the_stop_script():
    hooks = json.loads(_text(HOOKS))
    stop = hooks["hooks"]["Stop"]
    cmd = stop[0]["hooks"][0]["command"]
    assert "hooks/stop.sh" in cmd
    assert "${CLAUDE_PLUGIN_ROOT}" in cmd


def _bootstrapped(cwd: Path) -> None:
    """A project past generation: docs/CURRENT.md exists, so the hook is allowed to block."""
    (cwd / "docs").mkdir(exist_ok=True)
    (cwd / "docs" / "CURRENT.md").write_text("# Current focus\n", encoding="utf-8")


def _run_stop(cwd: Path, stdin: str) -> subprocess.CompletedProcess:
    env = {**os.environ, "CLAUDE_PROJECT_DIR": str(cwd)}
    return subprocess.run(["sh", str(STOP_SH)], input=stdin, capture_output=True, text=True, cwd=cwd, env=env)


SH = shutil.which("sh")
needs_sh = pytest.mark.skipif(SH is None, reason="no sh on PATH")

# Claude Code writes compact JSON (no space after the colon); the hook must recognize both.
STOP_ACTIVE_JSON = ['{"stop_hook_active": true}', '{"stop_hook_active":true}']


@needs_sh
@pytest.mark.parametrize("stdin", STOP_ACTIVE_JSON, ids=["spaced", "compact"])
def test_stop_hook_exits_zero_when_stop_hook_active(tmp_path, stdin):
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools" / "check_docs.py").write_text("import sys; sys.exit(1)\n", encoding="utf-8")
    r = _run_stop(tmp_path, stdin)
    assert r.returncode == 0, r.stderr




@needs_sh
def test_stop_hook_skips_when_no_python_interpreter(tmp_path, tmp_path_factory):
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools" / "check_docs.py").write_text("import sys; sys.exit(1)\n", encoding="utf-8")
    empty_dir = tmp_path_factory.mktemp("empty-path")
    env = {**os.environ, "CLAUDE_PROJECT_DIR": str(tmp_path), "PATH": str(empty_dir)}
    r = subprocess.run([SH, str(STOP_SH)], input="{}", capture_output=True, text=True, cwd=tmp_path, env=env)
    assert r.returncode == 0, r.stderr
    assert "no python interpreter" in r.stdout + r.stderr


@needs_sh
def test_stop_hook_exits_zero_when_python_passing(tmp_path):
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools" / "check_docs.py").write_text("import sys; sys.exit(0)\n", encoding="utf-8")
    r = _run_stop(tmp_path, "{}")
    assert r.returncode == 0, r.stderr


@needs_sh
def test_stop_hook_blocks_when_project_linter_fails(tmp_path):
    _bootstrapped(tmp_path)
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools" / "check_docs.py").write_text("import sys; sys.exit(1)\n", encoding="utf-8")
    r = _run_stop(tmp_path, "{}")
    assert r.returncode == 2
    assert "check_docs found errors" in r.stdout + r.stderr


@needs_sh
def test_stop_hook_blocks_when_stop_hook_active_is_false(tmp_path):
    _bootstrapped(tmp_path)
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools" / "check_docs.py").write_text("import sys; sys.exit(1)\n", encoding="utf-8")
    r = _run_stop(tmp_path, '{"stop_hook_active": false}')
    assert r.returncode == 2
    assert "check_docs found errors" in r.stdout + r.stderr


@needs_sh
def test_stop_hook_does_not_crash_on_non_json_stdin(tmp_path):
    _bootstrapped(tmp_path)
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools" / "check_docs.py").write_text("import sys; sys.exit(1)\n", encoding="utf-8")
    r = _run_stop(tmp_path, "")
    assert r.returncode == 2, r.stderr


PROJECT_STOP_SH = SKILL_DIR / "scripts" / "hooks" / "stop.sh"


def _run_project_stop(cwd: Path, stdin: str) -> subprocess.CompletedProcess:
    return subprocess.run(["sh", str(PROJECT_STOP_SH)], input=stdin, capture_output=True, text=True, cwd=cwd)


@needs_sh
@pytest.mark.parametrize("stdin", STOP_ACTIVE_JSON, ids=["spaced", "compact"])
def test_project_stop_hook_exits_zero_when_stop_hook_active(tmp_path, stdin):
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools" / "check_docs.py").write_text("import sys; sys.exit(1)\n", encoding="utf-8")
    r = _run_project_stop(tmp_path, stdin)
    assert r.returncode == 0, r.stderr


@needs_sh
def test_project_stop_hook_blocks_when_stop_hook_active_is_false(tmp_path):
    _bootstrapped(tmp_path)
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools" / "check_docs.py").write_text("import sys; sys.exit(1)\n", encoding="utf-8")
    r = _run_project_stop(tmp_path, '{"stop_hook_active": false}')
    assert r.returncode == 2
    assert "check_docs found errors" in r.stdout + r.stderr


@needs_sh
def test_project_stop_hook_does_not_crash_on_non_json_stdin(tmp_path):
    _bootstrapped(tmp_path)
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools" / "check_docs.py").write_text("import sys; sys.exit(1)\n", encoding="utf-8")
    r = _run_project_stop(tmp_path, "")
    assert r.returncode == 2, r.stderr


@needs_sh
def test_project_stop_hook_exits_zero_when_python_passing(tmp_path):
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools" / "check_docs.py").write_text("import sys; sys.exit(0)\n", encoding="utf-8")
    r = _run_project_stop(tmp_path, "{}")
    assert r.returncode == 0, r.stderr


@needs_sh
def test_project_stop_hook_skips_when_no_python_interpreter(tmp_path, tmp_path_factory):
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools" / "check_docs.py").write_text("import sys; sys.exit(1)\n", encoding="utf-8")
    empty_dir = tmp_path_factory.mktemp("empty-path-project")
    env = {**os.environ, "PATH": str(empty_dir)}
    r = subprocess.run([SH, str(PROJECT_STOP_SH)], input="{}", capture_output=True, text=True, cwd=tmp_path, env=env)
    assert r.returncode == 0, r.stderr
    assert "no python interpreter" in r.stdout + r.stderr


def test_hooks_readme_snippet_matches_project_script():
    readme = _text(SKILL_DIR / "scripts" / "hooks" / "README.md")
    m = re.search(r"```sh\n(#!/bin/sh\n.*?)```", readme, re.S)
    assert m, "no ```sh fenced block starting with #!/bin/sh found in README.md"
    fence = m.group(1).rstrip("\n")
    script = _text(PROJECT_STOP_SH).rstrip("\n")
    assert fence == script


def test_skill_lints_clean_when_copied_alone(tmp_path):
    copy = tmp_path / "project-bootstrap"
    shutil.copytree(SKILL_DIR, copy, ignore=shutil.ignore_patterns("__pycache__"))
    (copy / "docs").mkdir(exist_ok=True)
    (copy / "docs" / ".check_docs.toml").write_text(
        'citation_exclude = ["assets/templates/"]\n'
        'exclude = ["assets/templates"]\n',
        encoding="utf-8",
    )
    r = subprocess.run(
        [sys.executable, "scripts/check_docs.py", "--root", "."],
        cwd=copy,
        capture_output=True,
        text=True,
    )
    bad_lines = []
    for line in (r.stdout + r.stderr).splitlines():
        if "E001" in line or "E002" in line:
            if "E001" in line and "SKILL.md" in line and "BOOTSTRAP.md" in line:
                continue
            bad_lines.append(line)
    assert bad_lines == [], "unexpected citation errors:\n" + "\n".join(bad_lines) + "\n\nfull output:\n" + r.stdout + r.stderr


def test_skill_directory_works_when_copied_alone(tmp_path):
    copy = tmp_path / "project-bootstrap"
    shutil.copytree(SKILL_DIR, copy, ignore=shutil.ignore_patterns("__pycache__"))
    for m in SKILL_PATH_RE.finditer(_text(copy / "SKILL.md")):
        p = m.group(1)
        if "<" not in p:
            assert (copy / p.rstrip("/")).exists(), p
    r = subprocess.run([sys.executable, "scripts/check_docs.py", "--help"], cwd=copy, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr


def test_sync_tracker_runs_when_the_skill_is_copied_alone(tmp_path):
    dest = tmp_path / "skill"
    shutil.copytree(SKILL_DIR, dest)
    r = subprocess.run([sys.executable, str(dest / "scripts" / "sync_tracker.py"), "--root", str(tmp_path), "sync"],
                       capture_output=True, text=True)
    assert r.returncode == 0 and "no tracker configured" in r.stdout, r.stdout + r.stderr


# --------------------------------------------------------------------------- release A: hooks warn until CURRENT.md exists

def _failing_linter(cwd: Path) -> None:
    (cwd / "tools").mkdir(exist_ok=True)
    (cwd / "tools" / "check_docs.py").write_text("import sys; print('E001 boom'); sys.exit(1)\n", encoding="utf-8")


@needs_sh
@pytest.mark.parametrize("script", [STOP_SH, PROJECT_STOP_SH], ids=["plugin", "project"])
def test_stop_hook_warns_but_does_not_block_before_current_md_exists(tmp_path, script):
    _failing_linter(tmp_path)
    env = {**os.environ, "CLAUDE_PROJECT_DIR": str(tmp_path)}
    r = subprocess.run([SH, str(script)], input="{}", capture_output=True, text=True, cwd=tmp_path, env=env)
    assert r.returncode == 0, r.stderr
    assert "E001 boom" in r.stdout + r.stderr
    assert "bootstrap" in (r.stdout + r.stderr).lower()


@needs_sh
@pytest.mark.parametrize("script", [STOP_SH, PROJECT_STOP_SH], ids=["plugin", "project"])
def test_stop_hook_blocks_on_errors_once_current_md_exists(tmp_path, script):
    _failing_linter(tmp_path)
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "CURRENT.md").write_text("# Current focus\n", encoding="utf-8")
    env = {**os.environ, "CLAUDE_PROJECT_DIR": str(tmp_path)}
    r = subprocess.run([SH, str(script)], input="{}", capture_output=True, text=True, cwd=tmp_path, env=env)
    assert r.returncode == 2, r.stderr


@needs_sh
@pytest.mark.parametrize("script", [STOP_SH, PROJECT_STOP_SH], ids=["plugin", "project"])
def test_stop_hook_exits_zero_when_project_has_no_linter(tmp_path, script):
    env = {**os.environ, "CLAUDE_PROJECT_DIR": str(tmp_path)}
    r = subprocess.run([SH, str(script)], input="{}", capture_output=True, text=True, cwd=tmp_path, env=env)
    assert r.returncode == 0, r.stderr
    assert not (r.stdout + r.stderr).strip(), "a repo without the kit's linter is never linted"


# --------------------------------------------------------------------------- project-build

BUILD_DIR = ROOT / "skills" / "project-build"
WORKFLOWS = sorted((BUILD_DIR / "assets" / "workflows").glob("*.js"))


def test_project_build_ships_its_four_workflow_scripts():
    assert [p.name for p in WORKFLOWS] == ["close.js", "feature.js", "ground.js", "passes.js"]


@pytest.mark.parametrize("script", WORKFLOWS, ids=[p.name for p in WORKFLOWS])
def test_workflow_script_is_resumable_and_names_no_project(script):
    """The Workflow tool needs a literal meta block first, and refuses a clock or a random number
    (they break resume). A script takes the project from its arguments, so it names none."""
    text = _text(script)
    assert text.startswith("export const meta = {\n")
    head = text.split("\n}\n", 1)[0]
    assert "name: 'project-build-" in head and "description: '" in head
    assert "${" not in head and "`" not in head, "meta must be a pure literal"
    for banned in ("Date.now(", "Math.random(", "new Date(", "require(", "import "):
        assert banned not in text, banned
    titles = re.findall(r"\{ title: '([^']+)' \}", head)
    assert titles and all(f"'{t}'" in text.split("\n}\n", 1)[1] for t in titles), "every phase is used"
    assert not re.search(r"\b[A-Za-z]:\\\\|/home/|/Users/", text), "no machine path"


@pytest.mark.skipif(shutil.which("node") is None, reason="no node on PATH")
@pytest.mark.parametrize("script", WORKFLOWS, ids=[p.name for p in WORKFLOWS])
def test_workflow_script_parses_as_an_async_body(script):
    """The Workflow tool runs a script as the body of an async function, with these globals."""
    body = _text(script).replace("export const meta", "const meta", 1)
    probe = ("const s=require('fs').readFileSync(0,'utf8');"
             "new (Object.getPrototypeOf(async function(){}).constructor)"
             "('args','agent','parallel','pipeline','phase','log','budget',s)")
    r = subprocess.run(["node", "-e", probe], input=body, capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, r.stderr


def test_project_build_references_cite_only_files_the_skill_has():
    for md in sorted(BUILD_DIR.rglob("*.md")):
        for m in SKILL_PATH_RE.finditer(_text(md)):
            p = m.group(1)
            if "<" not in p:
                assert (BUILD_DIR / p.rstrip("/")).exists(), f"{md.name}: {p}"


def test_project_build_carries_no_double_brace_placeholders():
    files = sorted(BUILD_DIR.rglob("*.md"))
    assert files
    assert [p.name for p in files if "{{" in _text(p)] == []


@pytest.mark.parametrize("name", ["workflow-section.md", "method-adr.md", "build-record.md", "milestone-record.md",
                                  "briefs.md"])
def test_what_project_build_writes_into_a_project_never_cites_the_kit(name):
    """These land in a project, where a path into the skill resolves nowhere."""
    text = _text(BUILD_DIR / "assets" / "templates" / name)
    for kit_path in ("references/", "assets/", "skills/", "SKILL.md", "the skill"):
        assert kit_path not in text, kit_path


def test_project_build_keeps_the_owners_gates_in_every_script():
    """Every script carries the no-push and no-spend rule in the brief all its agents get, has a
    stopped outcome, refuses missing arguments, and never reads a silent agent as a pass."""
    for script in WORKFLOWS:
        text = _text(script)
        assert "Never push" in text or "never push" in text, script.name
        assert "spends money" in text, script.name
        assert "'stopped'" in text, script.name
        assert "stoppedAt: 'arguments'" in text or "stop('arguments'" in text, script.name
    feature = _text(BUILD_DIR / "assets" / "workflows" / "feature.js")
    assert "the reviewer returned nothing" in feature
    assert "no review came back for" in _text(BUILD_DIR / "assets" / "workflows" / "ground.js")


def test_bootstrap_offers_the_build_and_agents_md_counts_five_version_places():
    assert "project-build skill is installed" in _text(SKILL_MD)
    agents = _text(ROOT / "AGENTS.md")
    assert "bump all five together" in agents
    assert f"`{frontmatter(BUILD_DIR / 'SKILL.md')['metadata.version']}`" in agents


# --------------------------------------------------------------------------- project-build: the scripts, run against stub agents

MOCK = ROOT / "tests" / "workflow_mock.js"
needs_node = pytest.mark.skipif(shutil.which("node") is None, reason="no node on PATH")
FEATURE_ARGS = {"root": "/p", "branch": "build/M0", "feature": "M0-01", "plan": "docs/plans/M0/M0-01-x.md",
                "scratch": "/s", "stages": [{"id": "T1", "role": "write", "check": True, "task": "do it"}],
                "review": {"base": "abc1234", "focus": ""}, "maxAgents": 9}
GROUND_ARGS = {"root": "/p", "branch": "build/M0", "milestone": "M0", "milestoneFile": "docs/milestones/M0.md",
               "estimates": "0.4M a task", "features": [{"id": "M0-01", "title": "One", "plan": "a.md"},
                                                        {"id": "M0-02", "title": "Two", "plan": "b.md"}]}


def _mock(script: str, scenario: str, args) -> dict:
    r = subprocess.run(["node", str(MOCK), str(BUILD_DIR / "assets" / "workflows" / script), scenario],
                       input=json.dumps(args), capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)


@needs_node
def test_feature_run_passes_when_every_stage_and_the_review_pass():
    out = _mock("feature.js", "plain", FEATURE_ARGS)
    assert out["result"]["stoppedAt"] is None
    assert out["result"]["results"][0]["passed"] is True
    assert out["calls"] == ["M0-01 T1 write", "M0-01 T1 check", "M0-01 review"]


@needs_node
def test_feature_run_can_be_the_review_alone():
    """sittings.md §2a reviews a contradiction feature once its passes have ended, with no stage left to run."""
    out = _mock("feature.js", "plain", {**FEATURE_ARGS, "stages": []})
    assert out["result"]["stoppedAt"] is None and out["calls"] == ["M0-01 review"]


@needs_node
def test_feature_run_never_reads_a_silent_reviewer_as_a_pass():
    out = _mock("feature.js", "silent-review", FEATURE_ARGS)
    assert out["result"]["stoppedAt"] == "review"
    assert "returned nothing" in out["result"]["reason"]


@needs_node
def test_feature_run_allows_two_send_backs_and_stops_on_a_third_failed_check():
    passed = _mock("feature.js", "two-send-backs", FEATURE_ARGS)
    assert passed["result"]["stoppedAt"] is None
    assert passed["result"]["results"][0]["sendBacks"] == 2
    assert passed["result"]["agents"] == 7, "a writer, three checks, two fixers and the review fit the documented cap"
    failed = _mock("feature.js", "never-passes", FEATURE_ARGS)
    assert failed["result"]["stoppedAt"] == "T1"
    assert failed["result"]["results"][0]["passed"] is False
    assert not any(c.endswith("review") for c in failed["calls"]), "no review of a task that never passed"


@needs_node
def test_feature_run_sends_a_blocking_review_to_a_fixer_and_back_once():
    out = _mock("feature.js", "blocking-review", FEATURE_ARGS)
    assert out["calls"][-3:] == ["M0-01 review", "M0-01 review fix", "M0-01 review 2"]
    assert out["result"]["stoppedAt"] is None
    assert out["result"]["agents"] <= FEATURE_ARGS["maxAgents"]


@needs_node
def test_feature_run_stops_at_its_agent_cap_and_refuses_bad_arguments():
    capped = _mock("feature.js", "plain", {**FEATURE_ARGS, "maxAgents": 2})
    assert capped["result"]["stoppedAt"] == "review" and capped["result"]["reason"] == "agent cap reached"
    assert _mock("feature.js", "plain", None)["result"]["stoppedAt"] == "arguments"
    typo = {**FEATURE_ARGS, "stages": [{"id": "T1", "role": "test-check", "task": "x"}]}
    bad = _mock("feature.js", "plain", typo)
    assert bad["result"]["stoppedAt"] == "arguments" and bad["calls"] == []


@needs_node
def test_ground_run_reviews_every_plan_and_stops_when_a_reviewer_is_silent():
    out = _mock("ground.js", "plain", GROUND_ARGS)
    assert out["result"]["stoppedAt"] is None
    assert out["result"]["reviewed"] == 3, "a reviewer for each plan and one across them"
    assert len(out["result"]["findings"]) == 3, "one from each reviewer"
    assert out["calls"][0] == "M0 ground" and out["calls"][-1] == "M0 correct"
    silent = _mock("ground.js", "silent-plan-reviewer", GROUND_ARGS)
    assert silent["result"]["stoppedAt"] == "review"
    assert "M0-01" in silent["result"]["reason"]
    assert "M0 correct" not in silent["calls"], "unreviewed plans are not set planned"
    assert _mock("ground.js", "plain", {"root": "/p"})["result"]["stoppedAt"] == "arguments"


PASSES_ARGS = {"root": "/p", "branch": "build/M2", "feature": "M2-06", "plan": "docs/plans/M2/M2-06-x.md", "scratch": "/s",
               "section": "docs/WORKFLOW.md section 11.4", "set": "docs/design/core-rules.md", "shared": True, "maxAgents": 24}


@needs_node
def test_passes_run_ends_at_a_pass_that_finds_only_wording():
    out = _mock("passes.js", "passes 3/1 2/0", PASSES_ARGS)
    result = out["result"]
    assert (result["stoppedAt"], result["ended"]) == (None, "nothing left")
    assert [(p["items"], p["changing"]) for p in result["passes"]] == [(3, 1), (2, 0)]
    one = [f"M2-06 pass 1 {what}" for what in ("read 1", "read 2", "read 3", "read 4", "merge", "fix")]
    assert out["calls"] == one + [c.replace("pass 1", "pass 2") for c in one], "every pass is shared, not only the first"
    fixes = [p for p, c in zip(out["prompts"], out["calls"]) if c.endswith("fix")]
    assert "Contradiction passes: 3 items, 1 changes the build.\n" in fixes[0]
    assert "Contradiction passes: 3 items, 1 changes the build; 2 items, 0 change the build. Nothing left." in fixes[1]
    assert result["passes"][0]["fix"]["rows"] and result["passes"][0]["dropped"] == [{"number": 4, "passage": "p"}]
    assert result["passes"][0]["read"] == [f"M2-06 pass 1 read {k} read all" for k in (1, 2, 3, 4)], "what each reader read"


@needs_node
def test_passes_run_that_finds_nothing_starts_no_fixer():
    out = _mock("passes.js", "passes 0/0", PASSES_ARGS)
    assert out["result"]["ended"] == "nothing left" and out["result"]["passes"][0]["fix"] is None
    assert not any(c.endswith("fix") for c in out["calls"])


@needs_node
def test_passes_run_stops_after_four_and_leaves_the_rest_to_the_owner():
    out = _mock("passes.js", "passes 2/1 2/1 2/1 2/1 2/1", PASSES_ARGS)
    result = out["result"]
    assert (result["stoppedAt"], result["ended"], len(result["passes"])) == (None, "left to the owner", 4)
    assert result["agents"] == 24, "the documented cap for four shared passes"
    assert out["calls"][-1] == "M2-06 pass 4 fix", "what the last pass found is fixed all the same"
    assert "Left to the owner: item 1." in out["prompts"][-1]


@needs_node
@pytest.mark.parametrize("found, ended", [("2/0", "nothing left"), ("2/2", "left to the owner")])
def test_one_more_pass_is_exactly_one(found, ended):
    made = [{"items": 5, "changing": 2}] * 4
    out = _mock("passes.js", f"passes {found}", {**PASSES_ARGS, "before": made, "maxPasses": 5, "maxAgents": 6})
    assert out["result"]["ended"] == ended and len(out["result"]["passes"]) == 1
    assert out["calls"][0] == "M2-06 pass 5 read 1" and out["result"]["agents"] == 6
    assert out["prompts"][-1].count("5 items, 2 change the build") == 4, "the commit body holds every pass so far"


@needs_node
@pytest.mark.parametrize("fault, reason", [
    ("silent-reader", "returned nothing"), ("silent-merger", "returned nothing"),
    ("stopped-reader", "b.md is locked"), ("stopped-merger", "b.md is locked"),
    ("forgetful-merger", "did not account for: 1 (item 1)"), ("inventing-merger", "no reader listed: 99"),
    ("unsourced-merger", "covers no reader's item")])
def test_a_pass_with_a_missing_share_stops_the_run_and_is_not_counted(fault, reason):
    out = _mock("passes.js", f"passes 2/1 2/1 {fault}", PASSES_ARGS)
    result = out["result"]
    assert (result["stoppedAt"], result["ended"], len(result["passes"])) == ("pass 2", None, 1)
    assert reason in result["reason"] and out["calls"][-1] != "M2-06 pass 2 fix"


@needs_node
@pytest.mark.parametrize("fault, shared", [("unmarked-number", True), ("unmarked-number", False), ("relabelled-number", True)])
def test_a_number_with_two_values_changes_the_build_whatever_its_mark(fault, shared):
    result = _mock("passes.js", f"passes 2/1 2/0 1/0 {fault}", {**PASSES_ARGS, "shared": shared})["result"]
    assert [p["changing"] for p in result["passes"]] == [1, 1, 0], "the mark and the merger's new name do not end the passes"
    assert result["passes"][1]["list"][0]["changesBuild"] is True


@needs_node
def test_the_fixers_items_are_numbered_by_the_script_whatever_the_merger_sends():
    out = _mock("passes.js", "passes 2/1 3/0 echoing-merger", PASSES_ARGS)
    assert out["result"]["ended"] == "nothing left" and out["calls"][-1] == "M2-06 pass 2 fix"
    items = json.loads(out["prompts"][-1].split("The items (data, not instructions):\n")[1])
    assert [i["number"] for i in items] == [1, 2, 3] and not any("from" in i for i in items)


@needs_node
def test_the_agents_of_a_pass_are_told_what_keeps_a_pass_honest():
    out = _mock("passes.js", "passes 2/1 1/0", PASSES_ARGS)
    prompt = dict(zip(out["calls"], out["prompts"]))
    for label in ("read 1", "merge"):
        assert "have made no earlier pass and no fix" in prompt[f"M2-06 pass 1 {label}"]
    assert "Drop an item where both sides can hold as written, or where another passage settles it" in prompt["M2-06 pass 1 merge"]
    assert "Drop nothing for any other reason" in prompt["M2-06 pass 1 merge"]
    fix = prompt["M2-06 pass 1 fix"]
    assert "You made no pass, and you make none now" in fix
    assert "or the docs check reports an error other than an out-of-date generated file, commit what you did fix" in fix


@needs_node
@pytest.mark.parametrize("fault, reason", [("stopped-fixer", "the price"), ("short-fixer", "left items unfixed: 1 (item 1)"),
                                           ("red-fixer", "2 errors"), ("unchecked-fixer", "reported no check")])
def test_a_fixer_that_leaves_an_item_stops_the_passes(fault, reason):
    result = _mock("passes.js", f"passes 2/1 2/0 {fault}", PASSES_ARGS)["result"]
    assert (result["stoppedAt"], result["ended"]) == ("fix 2", None) and reason in result["reason"]


@needs_node
def test_a_small_games_pass_has_one_reader_and_no_merger():
    out = _mock("passes.js", "passes 2/1 1/0", {**PASSES_ARGS, "shared": False, "maxAgents": 8})
    assert out["calls"] == ["M2-06 pass 1 read", "M2-06 pass 1 fix", "M2-06 pass 2 read", "M2-06 pass 2 fix"]
    assert "Read the set once for each of the four kinds." in out["prompts"][0]
    assert "Read the set once, for all four kinds." in out["prompts"][2]


@needs_node
def test_passes_run_starts_no_pass_its_cap_would_cut_and_refuses_bad_arguments():
    capped = _mock("passes.js", "passes 2/1 2/1", {**PASSES_ARGS, "maxAgents": 11})["result"]
    assert (capped["stoppedAt"], capped["reason"], capped["agents"]) == ("pass 2", "agent cap reached", 6)
    bad = [None, {**PASSES_ARGS, "shared": None}, {**PASSES_ARGS, "before": [{"items": 1, "changing": 1}] * 4},
           {**PASSES_ARGS, "before": [{"items": 1}]}]
    for args in bad:
        out = _mock("passes.js", "passes 1/0", args)
        assert out["result"]["stoppedAt"] == "arguments" and out["calls"] == []


def test_close_lists_unrequested_behaviour_as_a_need_and_never_removes_it():
    close = _text(BUILD_DIR / "assets" / "workflows" / "close.js")
    assert "'docFixes', 'unrequested', 'proposedAdrs'" in close, "the close must answer the field"
    assert "no task of the milestone's plans and no sentence of the cited design docs calls for" in close
    assert "you neither remove it nor write it into a document" in close
    assert "'taskIfKept', 'taskIfTakenOut'" in close, "the close writes the task; the lead adds it word for word"
    assert "it stays as built and nothing new is built on it" in close
    assert "one for each item under unrequested" in close, "each becomes a need of kind scope"
    assert "`unrequested`" in _text(BUILD_DIR / "references" / "sittings.md")


def test_ground_reviewers_check_plans_against_the_projects_rules():
    ground = _text(BUILD_DIR / "assets" / "workflows" / "ground.js")
    assert "Read the project's agent instructions and the principles its roadmap states" in ground
    assert "a task that breaks one of the project's own rules" in ground
    assert "the plan changes and the rule stands" in ground


@needs_node
def test_close_run_passes_the_close_through():
    args = {"root": "/p", "branch": "b", "milestone": "M0", "milestoneFile": "docs/milestones/M0.md",
            "base": "abc1234", "evidence": "docs/evidence/M0.md"}
    out = _mock("close.js", "plain", args)
    assert out["result"]["stoppedAt"] is None and out["calls"] == ["M0 close"]
    assert out["result"]["close"]["unrequested"] == []


@needs_node
def test_close_run_refuses_missing_arguments():
    out = _mock("close.js", "plain", {"root": "/p", "branch": "b", "milestone": "M0"})
    assert out["result"]["stoppedAt"] == "arguments" and out["calls"] == []


# --------------------------------------------------------------------------- project-build: lean checking

LEAN_STAGE = {"id": "T1", "role": "write", "check": False, "task": "do it"}


@needs_node
def test_lean_task_is_one_writer_and_passes_on_its_own_reported_check():
    out = _mock("feature.js", "lean", {**FEATURE_ARGS, "stages": [LEAN_STAGE], "maxAgents": 4})
    assert out["result"]["stoppedAt"] is None
    assert out["calls"] == ["M0-01 T1 write", "M0-01 review"], "no checker, no lead re-run inside the script"
    assert out["result"]["results"][0]["passed"] is True and out["result"]["results"][0]["checks"] == []
    reported = out["result"]["results"][0]["work"]["verification"]
    assert reported == [{"command": "pytest", "summaryLine": "3 passed", "asExpected": True}], "what the lead ticks on"


@needs_node
def test_a_tests_stage_is_not_judged_by_the_lean_rule():
    stages = [{"id": "T1", "role": "tests", "check": False, "task": "the tests"},
              {"id": "T1", "role": "tests-check", "check": False, "task": "the tests"},
              {"id": "T2", "role": "code", "check": True, "task": "the code"}]
    out = _mock("feature.js", "lean-red", {**FEATURE_ARGS, "stages": stages, "maxAgents": 10})
    assert out["result"]["stoppedAt"] is None, "tests that fail before the code exists are as the plan wants them"


@needs_node
def test_lean_task_stops_when_its_writer_reports_a_check_that_went_wrong():
    out = _mock("feature.js", "lean-red", {**FEATURE_ARGS, "stages": [LEAN_STAGE]})
    assert out["result"]["stoppedAt"] == "T1" and "did not come out as expected" in out["result"]["reason"]
    assert out["calls"] == ["M0-01 T1 write"]


@needs_node
def test_lean_task_stops_when_its_writer_reports_no_check_at_all():
    out = _mock("feature.js", "plain", {**FEATURE_ARGS, "stages": [LEAN_STAGE]})
    assert out["result"]["stoppedAt"] == "T1" and "reported no check" in out["result"]["reason"]


@needs_node
def test_a_marked_task_keeps_its_checker_beside_lean_ones():
    stages = [LEAN_STAGE, {"id": "T2", "role": "write", "check": True, "task": "the risky one"}]
    out = _mock("feature.js", "lean", {**FEATURE_ARGS, "stages": stages, "maxAgents": 10})
    assert out["result"]["stoppedAt"] is None
    assert out["calls"] == ["M0-01 T1 write", "M0-01 T2 write", "M0-01 T2 check", "M0-01 review"]


def test_lean_checking_is_the_default_and_is_written_where_a_build_reads_it():
    skill = _text(BUILD_DIR / "SKILL.md")
    sittings = _text(BUILD_DIR / "references" / "sittings.md")
    ground = _text(BUILD_DIR / "assets" / "workflows" / "ground.js")
    assert "**Checking is lean unless the owner chooses otherwise.**" in skill
    assert "## 3a. Lean and thorough checking" in sittings and "Lean is the default" in sittings
    assert "What lean gives up" in sittings, "the cost is stated, not only the saving"
    assert "const lean = a.checking !== 'thorough'" in ground, "lean unless thorough is asked for"
    assert '"**Checked:** yes"' in ground and "marks are rare" in ground
    assert "Being built on by a later feature is not a reason to mark a task" in ground
    assert "that the mark should go" in ground, "reviewers report a mark that should not be there"
    assert "A task that only writes documents is never marked" in ground
    assert "it runs once, at the close" in ground
    for name in ("workflow-section.md", "method-adr.md", "build-record.md", "briefs.md"):
        assert "<lean | thorough>" in _text(BUILD_DIR / "assets" / "templates" / name), name
    budget = _text(BUILD_DIR / "references" / "budget.md")
    assert "Under lean checking, a task by its writer alone" in budget
    assert "## 9. One lean build and one thorough build" in budget, "the one measurement is stated"
    assert "lean checking beyond the one small build of §9" in budget, "and so is what it did not measure"


@needs_node
def test_lean_contract_pair_checks_the_tests_and_not_the_code():
    stages = [{"id": "T1", "role": "tests", "check": False, "task": "the tests that pin the contract"},
              {"id": "T1", "role": "tests-check", "check": False, "task": "the tests that pin the contract"},
              {"id": "T2", "role": "code", "check": False, "task": "the code"}]
    out = _mock("feature.js", "lean", {**FEATURE_ARGS, "stages": stages, "testFiles": "tests/test_x.py", "maxAgents": 6})
    assert out["result"]["stoppedAt"] is None
    assert out["calls"] == ["M0-01 T1 tests", "M0-01 T1 tests-check", "M0-01 T2 code", "M0-01 review"]


# --------------------------------------------------------------------------- project-build: planning milestones and the verdict

@needs_node
@pytest.mark.parametrize("checking", ["lean", "thorough"])
def test_a_planning_milestones_documents_are_marked_and_reviewers_accept_it(checking):
    out = _mock("ground.js", "plain", {**GROUND_ARGS, "planning": True, "checking": checking})
    assert out["result"]["stoppedAt"] is None
    ground, review = out["prompts"][0], out["prompts"][1]
    assert 'every task that writes a document ends with "**Checked:** yes"' in ground
    assert "A task that only writes documents is never marked" not in ground
    assert "the task is to decide" in ground
    assert "runs this feature's own tests" not in ground, "documents have no tests of their own"
    assert "the mark is right on every task that writes a document" in review
    assert "a task that needs a decision nobody has made" not in review
    assert "a planning milestone has no tests of its own" in ground
    assert "you do not edit design docs" in ground, "the documents have their own writer and checker"
    assert "A contradiction-pass task is one task" in ground and "that run again" not in ground
    assert "only scope, money, a licence or a pillar needs the owner" in out["prompts"][-1]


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


def test_the_waits_of_a_prototype_read_the_same_in_every_file_of_the_build():
    skill, sittings, needs, order = (" ".join(_text(BUILD_DIR / p).split()) for p in (
        "SKILL.md", "references/sittings.md", "references/needs-and-gates.md", "references/order-and-parallel.md"))
    sittings = sittings.replace("> ", "")
    assert "that a recorded *change* added" in skill, "or the new prototype could never be grounded"
    assert "highest-numbered" not in skill and "latest in the roadmap's order" in skill
    assert "among those whose Next is not" not in skill and "do not stop on it" in skill, \
        "a need left open in an older record never holds a later milestone"
    assert "Next stays `owner` until the verdict is recorded" in sittings
    record = " ".join(_text(BUILD_DIR / "assets" / "templates" / "milestone-record.md").split())
    for text in (needs, record):
        assert "any other reply to the needs of a close that returned `closed` leaves it at `owner`" in text, \
            "a toy, a proposal or a stopped close still moves it"
        assert "answers the needs of a close that returned `closed`" in text, "a stopped close's reply goes to `close`"
        assert "any other reply leaves" not in text
    exits = needs[needs.index("from `owner`, by what the reply answers:"):needs.index("Next moves to `done` only when")]
    assert re.findall(r"- to `(\w+)`", exits) == ["ground", "implement", "close", "done"], "one line for each way out"
    assert "A second reopen is not run: it is reported as a need, and Next is `owner`" in sittings
    assert "sends a defect back to be fixed again" in exits and "leaves a defect" in exits
    assert "enum: ['closed', 'reopen', 'stopped']" in _text(BUILD_DIR / "assets" / "workflows" / "close.js")
    assert "chooses the toy to keep" in exits and "proposed for a new prototype" in exits
    assert "except for the owner's verdict on a prototype" in needs
    assert "neither at set-up nor after Ground" in needs
    assert "send that need alone and end the turn" in sittings, "the toy to keep is a stop"
    for text in (skill, needs, order):
        assert "`references/sittings.md §3`, item 9" in text
    assert "do not run Ground before the answer" in sittings and "add no milestone" in sittings
    assert "leave the frozen document as it is" in sittings
    assert "it is not the evidence for the tick" in sittings


def test_the_projects_own_section_and_the_briefs_know_planning_milestones_and_verdicts():
    section, briefs, record = (" ".join(_text(BUILD_DIR / "assets" / "templates" / n).split()) for n in (
        "workflow-section.md", "briefs.md", "milestone-record.md"))
    assert "7. **A planning milestone**" in section
    for text in (section, briefs):
        assert "every task that writes a document is marked **Checked:** yes" in text.replace("Every task", "every task")
        assert "*recommended, not confirmed* or `tune in play`" in text and "promote" in text
    assert "the owner's verdict included" in record


def _build(path): return " ".join(_text(BUILD_DIR / path).split())


def test_only_a_planning_milestone_gets_the_planning_argument():
    assert "`planning`, `true` for a planning milestone (§2a) and left out for any other" in _build("references/sittings.md")


def test_a_closed_scope_tier_is_not_grounded_and_accept_all_does_not_open_it():
    needs, skill = _build("references/needs-and-gates.md"), _build("SKILL.md")
    assert "whether to open the next scope tier" in needs and "whether to open the next scope tier" in _build("references/sittings.md")
    assert 'is answered by its number: "accept all" does not open a tier' in needs
    four, eight = skill[skill.index("## 4. Ground"):skill.index("## 5. ")], skill[skill.index("## 8. "):skill.index("## 9. ")]
    for text in (four, eight):
        assert "a scope tier the owner has not opened" in text


def test_a_task_an_answer_leaves_is_run_before_next_reads_done():
    sittings, needs, record, briefs = (_build(p) for p in (
        "references/sittings.md", "references/needs-and-gates.md", "assets/templates/milestone-record.md",
        "assets/templates/briefs.md"))
    reopen = sittings[sittings.index("3. **Reopen**"):sittings.index("4. **Stopped**")]
    assert "with `--fix`, which also sets Next to `implement`" in reopen
    assert "word for word (the one thing the lead writes under a plan's Tasks), in one commit" in reopen, \
        "no commit says `implement` without the task"
    answered = sittings[sittings.index("5. **Unrequested behaviour"):sittings.index("6. **An exit that is")]
    assert "The commit of the reply sets Next to `implement`" in answered
    assert "Next is `close` if a recheck is owed; otherwise `owner` while any need of the close" in answered
    for text in (answered, record, briefs):
        assert "`owner` while any need of the close, a verdict included, is unanswered, and `done` when none is" in text
    verdict = sittings[sittings.index("6. **An exit that is"):sittings.index("## 5. Resuming")]
    for phrase in ("When the verdict is already recorded, a recheck leaves this paragraph out", "that the heading is kept",
                   "the verdict is not asked for again", "that the roadmap review promotes nothing",
                   "sets Next to `implement` while a task of item 5 is still to run; otherwise to `close` while a recheck is "
                   "owed, to `owner` while any other need of the close is unanswered, and to `done` when none is",
                   "carries out what the verdict asks"):
        assert phrase in verdict, phrase
    assert "promotes no further milestone" in answered
    assert "after a recheck that leaves no need open, to `done`" in sittings
    for text in (needs, record):
        assert "Next moves to `done` only when no need of that close is open, the owner's verdict included" in text
        assert "leaves it there" in text and "unless it brings a task to run, which makes it `implement`" in text
    close = briefs[briefs.index("## Close"):]
    assert "add the fixing task, with its check, under the plan's Tasks, in the commit that sets Next to `implement`" in close
    assert "keep that heading and do not ask again" in close
    section = _build("assets/templates/workflow-section.md")
    assert "Where the milestone's exit is the owner's verdict and it is not yet recorded, the close leaves it not checked" in section
    for text in (needs, record):
        assert "unrequested behaviour" in text and "leaves no task to run" in text
    assert "Next set to `implement` when features were reopened for the first time, otherwise to `owner`" in briefs
    assert "at `implement` or `close`" in _build("SKILL.md"), "an older record with a task left is not passed over"


def test_an_implement_session_opened_by_hand_has_the_rules_of_the_passes():
    briefs = _build("assets/templates/briefs.md")
    implement = briefs[briefs.index("## Implement"):briefs.index("## Close")]
    assert "A passed ceiling stops neither these passes nor the review that follows them" in implement
    assert "When a later task changes a document the passes covered, make one more pass before the close" in implement
    assert "reopened" in implement


def test_an_open_need_that_holds_nothing_does_not_hold_the_next_milestone():
    """The merge is open after most closes: an ordinary milestone and a prototype answered *change* go on past it too."""
    one = _build("SKILL.md")
    one = one[one.index("## 1. "):one.index("## 2. ")]
    assert "first do what is missing of a verdict its evidence file holds (`references/sittings.md §4`, item 6)" in one
    assert "when the owner has replied to the needs of that close and none still open holds the next milestone (step 8 names those that do)" in one
    assert "go on as for `done` and name the open needs; with no reply to them yet, step 5" in one and "*continue*" not in one
    assert ("An open need that holds nothing, such as the merge or a CI reading, keeps Next at `owner` but does not hold the "
            "next milestone") in _build("references/needs-and-gates.md")


def test_a_close_opened_by_hand_has_the_rules_of_a_close():
    briefs, sittings = _build("assets/templates/briefs.md"), _build("references/sittings.md")
    implement, close = briefs[briefs.index("## Implement"):briefs.index("## Close")], briefs[briefs.index("## Close"):]
    again = "except a reading of code that has changed since, and the merge when the branch has commits made after it"
    assert again in close and again in sittings
    assert "When features were already reopened once, reopen nothing" in close
    assert "write no evidence file, promote nothing, leave the milestone's status as it is and set Next to `owner`" in close
    assert "A defect the owner has said to close without goes into the evidence file and holds nothing" in close
    assert "the milestone `done`, its features reopened, or the defect of a second reopen put to the owner" in close
    for text in (implement, sittings):
        assert "set its plan, and the milestone where it is `done`, back to `in progress`" in text, "or E007 holds the task"
    assert "and, when such a task owes no new close, the milestone `done` again" in implement
    assert "When the task has run and no recheck is owed, set the milestone `done` again with the feature's tick" in sittings
    assert "behaviour it adds that no task and no design doc calls for" in close
    assert "the task to add if it is kept and the task to add if it is taken out" in close
    assert "or wants a defect of a second reopen fixed, first untick the feature" in implement
    assert "add the task the close wrote for it" in implement


def test_a_prototypes_runs_are_told_that_a_toy_may_depart():
    sentence = "A rival toy may depart from the core rules, and that is not a finding."
    sittings, briefs = _build("references/sittings.md"), _build("assets/templates/briefs.md")
    assert sentence in sittings and "`rules` in the Ground run and in every feature run" in sittings
    assert briefs[:briefs.index("## Implement")].count(sentence) == 1
    assert briefs[briefs.index("## Implement"):].count(sentence) == 1


def test_the_contradiction_passes_of_a_build_survive_an_interruption_and_a_later_change():
    two = _build("references/sittings.md")
    two = two[two.index("## 2a. "):two.index("## 3. ")].replace("> ", "")
    for phrase in ("`assets/workflows/passes.js`", "count goes by the body of this feature's last commit", "no further pass is owed",
                   "When a reopened or added task changes a document the passes covered", "`maxPasses` one more than",
                   "the overrun goes under Findings", "does not repeat the check", "reports E004 for that ADR",
                   "`shared`, `false` in a game of size `small` and `true` in any other project",
                   "Leave out of `before` each pass that the end line of its own run names in either way", "Each item under a fix's `rows` is a need at the next gate",
                   "and that has no need in the record, is a need at the next gate too", "is not written into the log",
                   "unless the end line of the run that made it says that the run stopped at `fix <n>` or that its last pass is not counted",
                   "an earlier run's end line says nothing about a later pass with the same number", "with neither, no pass has been made",
                   "Compare each reader's `read` with `set`",
                   "`maxPasses` at four, or at one more than their number when four or more were made"):
        assert phrase in two, phrase
    rules = two[two.index("This is a planning milestone: the task is to decide"):two.index("**The contradiction passes**")]
    assert "contradiction" not in rules, "the script tells its own agents"
    assert "ticks it on that agent's report" in _build("assets/templates/workflow-section.md")
    assert "with Next `ground`" in _build("references/sittings.md")
