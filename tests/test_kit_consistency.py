"""Agreement between what the kit's documents say and what its code does. Each test here
guards a class of drift that a prose rule alone cannot: a tier the linter cannot see, a token
the table does not explain, a finding code the references cite but the linter never emits."""
import json
import re
from pathlib import Path

import check_docs as cd

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "project-bootstrap"
REFERENCES = SKILL_DIR / "references"
TEMPLATES = SKILL_DIR / "assets" / "templates"
DOC_FILES = [SKILL_DIR / "SKILL.md", ROOT / "BOOTSTRAP.md", ROOT / "README.md",
             SKILL_DIR / "scripts" / "hooks" / "README.md",
             *sorted(REFERENCES.rglob("*.md")), *sorted(TEMPLATES.glob("*.md"))]


def _text(p: Path) -> str:
    return p.read_text(encoding="utf-8").replace("\r\n", "\n")


def _section(text: str, number: int) -> str:
    m = re.search(rf"^## {number}\. .*?$\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    assert m, f"no section {number}"
    return m.group(1)


def test_tier_table_names_exactly_the_tiers_the_linter_returns():
    table = _section(_text(REFERENCES / "core" / "tiers.md"), 1)
    rows = [ln for ln in table.splitlines()
            if ln.startswith("| ") and not ln.startswith("| Tier") and not ln.startswith("|---")]
    named = {ln.split("|")[1].strip().lower() for ln in rows}
    assert named == set(cd.TIERS), named ^ set(cd.TIERS)


def test_every_template_token_is_in_the_token_table():
    table = _text(TEMPLATES / "README.md")
    documented = set(re.findall(r"`(\{\{[^}]+\}\})`", table))
    used = set()
    for p in TEMPLATES.glob("*.md"):
        if p.name == "README.md":
            continue
        used |= set(re.findall(r"\{\{[^}]+\}\}", _text(p)))
    assert used <= documented, used - documented


def test_every_finding_code_cited_in_the_docs_exists_in_the_linter():
    cited = set()
    for p in DOC_FILES:
        cited |= set(re.findall(r"\b([EW]\d{3})\b", _text(p)))
    assert cited <= set(cd.CODES), cited - set(cd.CODES)


def test_the_linters_vague_words_are_the_ones_doc_quality_lists():
    section = _section(_text(REFERENCES / "core" / "doc-quality.md"), 2)
    listed = re.search(r"\*([^*]+)\*", section).group(1)
    words = {w.strip().rstrip(".") for w in listed.replace("\n", " ").split(",")}
    assert words == set(cd.VAGUE_WORDS), words ^ set(cd.VAGUE_WORDS)


def test_the_roadmap_review_asks_for_the_uncited_report_where_a_project_reads_it():
    for p in (REFERENCES / "core" / "long-horizon.md", TEMPLATES / "WORKFLOW.md"):
        assert "check_docs.py --uncited" in _text(p), p.name


def test_milestone_template_feature_line_carries_no_plan_path():
    text = _text(TEMPLATES / "milestone.md")
    feature_lines = [ln for ln in text.splitlines() if ln.startswith("- [ ]")]
    assert feature_lines, "milestone template has no feature line"
    assert not any("docs/plans/" in ln for ln in feature_lines), feature_lines


def test_hooks_readme_snippet_matches_the_shipped_project_hook():
    readme = _text(SKILL_DIR / "scripts" / "hooks" / "README.md")
    snippet = re.search(r"```sh\n(#!/bin/sh\n.*?)```", readme, re.S).group(1)
    assert snippet == _text(SKILL_DIR / "scripts" / "hooks" / "stop.sh")


def test_workflow_template_points_at_the_object_templates_and_carries_no_tokens():
    workflow = _text(TEMPLATES / "WORKFLOW.md")
    assert "tools/templates/plan.md" in workflow
    assert "tools/templates/plan-lite.md" in workflow
    assert "tools/templates/milestone.md" in workflow
    assert "{{" not in workflow, "format hints in WORKFLOW.md are angle-bracketed, never tokens"


def test_token_table_lists_exactly_the_tokens_the_templates_use():
    table = _text(TEMPLATES / "README.md")
    documented = set(re.findall(r"`(\{\{[^}]+\}\})`", table))
    used = set()
    for p in TEMPLATES.glob("*.md"):
        if p.name == "README.md":
            continue
        used |= set(re.findall(r"\{\{[^}]+\}\}", _text(p)))
    assert documented == used, documented ^ used


def test_prose_docs_name_only_tokens_the_table_documents():
    documented = set(re.findall(r"`(\{\{[^}]+\}\})`", _text(TEMPLATES / "README.md")))
    generic = {"{{token}}", "{{placeholder}}"}  # the concept, not a token
    prose = [p for p in DOC_FILES if TEMPLATES not in p.parents]
    named = {(p.name, t) for p in prose for t in re.findall(r"\{\{[^}]+\}\}", _text(p))}
    assert not {(f, t) for f, t in named if t not in documented | generic}


def test_session_stamp_form_agrees_with_the_workflow_template():
    stamp = "`- <date>T<hh>:<mm>Z — <agent> — <branch>`"
    assert stamp in _text(TEMPLATES / "WORKFLOW.md")
    assert stamp in _text(SKILL_DIR / "SKILL.md")
    assert stamp in _text(REFERENCES / "core" / "parallel-agents.md")


def test_config_template_documents_every_linter_key():
    import dataclasses
    import tomllib
    keys = {f.name for f in dataclasses.fields(cd.Config)} - {"root", "config_error", "tracker"}
    text = _text(TEMPLATES / "check_docs.toml")
    mentioned = set(re.findall(r"^#?\s*([a-z_]+)\s*=", text, re.M))
    assert keys <= mentioned, keys - mentioned
    assert re.search(r"(?m)^#\s*\[tracker\]", text), "the [tracker] table is documented"
    sub = {f.name for f in dataclasses.fields(cd.TrackerConfig)}
    assert sub <= mentioned, sub - mentioned
    active = tomllib.loads(text)
    assert set(active) <= keys, set(active) - keys


def test_gitattributes_template_pins_lf():
    text = _text(TEMPLATES / "gitattributes")
    assert "* text=auto eol=lf" in text and "*.sh text eol=lf" in text


def test_every_profile_has_the_seven_sections_and_is_indexed():
    readme = _text(REFERENCES / "profiles" / "README.md")
    for p in sorted((REFERENCES / "profiles").glob("*.md")):
        if p.name == "README.md":
            continue
        heads = re.findall(r"^## (\d+)\. ", _text(p), re.M)
        assert heads == [str(i) for i in range(1, 8)], (p.name, heads)
        assert f"references/profiles/{p.name}" in _section(readme, 1), p.name
        assert f"references/profiles/{p.name}" in _section(readme, 4), p.name


def test_skill_routing_sends_every_path_through_the_setup_questions():
    """The first acceptance run found docs-first routed past §2, whose answers §6a and §3(b)
    depend on. The routing sentence must name §1a and §2 for every path."""
    text = _text(SKILL_DIR / "SKILL.md")
    routing = _section(text, 1)
    assert "Every path runs §1a and §2 first" in routing


def test_no_profile_outline_mentions_open_questions_at_all():
    """doc-kinds §3 mandates the Decisions section and the open-questions pointer at the end of
    every design doc; an outline that lists either invites a second, mispositioned copy."""
    for p in sorted((REFERENCES / "profiles").glob("*.md")):
        if p.name == "README.md":
            continue
        for line in _section(_text(p), 2).splitlines():
            if line.startswith("| `"):
                assert "open questions" not in line.lower(), (p.name, line[:60])
                assert "OPEN-QUESTIONS" not in line, (p.name, line[:60])


def test_curated_directory_writes_its_own_architecture_doc():
    text = _section(_text(REFERENCES / "profiles" / "curated-directory.md"), 2)
    assert "`<project>/docs/design/architecture.md`" in text


def test_docs_map_template_uses_the_adoption_classes():
    """The second real-repository run found the map template and the adoption reference naming
    different classes for pre-bootstrap documents; one vocabulary, in both places."""
    template = _section(_text(TEMPLATES / "DOCS.md"), 1)
    adoption = _section(_text(REFERENCES / "core" / "adoption.md"), 4)
    for cls in ("*contract*", "*history*", "*external reference*"):
        assert cls in template, cls
        assert cls in adoption, cls
    assert "*research*" not in template


def test_plan_templates_carry_the_orchestrator_sections():
    full = (TEMPLATES / "plan.md").read_text(encoding="utf-8")
    lite = (TEMPLATES / "plan-lite.md").read_text(encoding="utf-8")
    for heading in ("## Done when", "## Stop and ask if", "## Tasks", "## Sessions", "## Progress notes"):
        assert heading in full and heading in lite, heading
    assert "### Tests this feature adds" in full
    assert "**Shape:** lite" in lite and "**Shape:**" not in full
    assert "## Approach" not in lite


def test_project_templates_carry_the_economy_rules_without_citing_the_kit():
    workflow = (TEMPLATES / "WORKFLOW.md").read_text(encoding="utf-8")
    agents = (TEMPLATES / "AGENTS.md").read_text(encoding="utf-8")
    assert "tools/templates/plan-lite.md" in workflow
    assert "## 5b. Plan-lite" in workflow and "## 3a. Working for a human" in workflow
    assert "Needs from you" in workflow
    assert "## Stopping rules" in agents and "Stop and ask before" in agents
    assert "`check`" in agents
    for text in (workflow, agents):
        assert "references/" not in text
    assert len(agents.rstrip("\n").split("\n")) < 120


def test_every_architecture_row_names_the_ci_budget():
    for p in sorted((SKILL_DIR / "references" / "profiles").glob("*.md")):
        text = p.read_text(encoding="utf-8")
        row = next((ln for ln in text.splitlines() if ln.startswith("| `<project>/docs/design/architecture.md`")), None)
        if row is None:
            continue  # research-prototype writes no architecture doc
        assert "CI budget (`references/core/economy.md §3`)" in row, p.name


def test_close_reviews_the_diff_before_the_one_full_suite_run():
    lifecycle = (SKILL_DIR / "references" / "core" / "lifecycle.md").read_text(encoding="utf-8")
    close = lifecycle[lifecycle.index("## 5. Close in detail"):]
    assert close.index("review the diff against `main`") < close.index("full suite")
    assert "\n2a." not in close


def test_check_line_is_conditional_until_the_command_exists():
    agents = (TEMPLATES / "AGENTS.md").read_text(encoding="utf-8")
    skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    assert "Once `check` exists" in agents
    assert "the `check` command among them" in skill


def _eval_assertion(scenario: str, text_start: str) -> str:
    evals = json.loads((Path(__file__).resolve().parents[1] / "evals" / "evals.json").read_text(encoding="utf-8"))
    ev = next(e for e in evals["evals"] if e["name"] == scenario)
    return next(a["pattern"] for a in ev["assertions"] if a["text"].startswith(text_start))


def test_generation_check_assertion_needs_a_command_or_its_milestone():
    pattern = _eval_assertion("generation", "AGENTS.md names a check command")
    template_line = "`check` runs exactly what CI's fast job runs; run it before pushing, never push to find out."
    bare = f"## Commands\n- `python tools/check_docs.py --root .` — the docs linter\n{template_line}\n\n## Conventions\n- `check` mentioned later\n"
    assert not re.search(pattern, bare)
    with_cmd = f"## Commands\n- `make check` — what CI's fast job runs\n{template_line}\n\n## Conventions\n"
    assert re.search(pattern, with_cmd)
    with_milestone = f"## Commands\n- the docs linter; M0-02 adds the check command\n{template_line}\n\n## Conventions\n"
    assert re.search(pattern, with_milestone)
    check_first = f"## Commands\n- `check` — not written yet. M0-01 adds it with the skeleton.\n{template_line}\n\n## Conventions\n"
    assert re.search(pattern, check_first)
    fixture = (Path(__file__).resolve().parents[1] / "evals" / "fixtures" / "generated" / "AGENTS.md").read_text(encoding="utf-8")
    assert not re.search(pattern, fixture)


def _skill() -> str:
    """SKILL.md with whitespace collapsed, so a rewrap never breaks a phrase check."""
    return " ".join((SKILL_DIR / "SKILL.md").read_text(encoding="utf-8").split())


def test_skill_covers_the_release_g_gaps():
    skill = _skill()
    assert "A value the bootstrap chooses alone" in skill                 # gap 1: own choices while writing
    adoption = " ".join(_text(SKILL_DIR / "references" / "core" / "adoption.md").split())  # docs-first's detail
    assert "the result is an *owner* decision" in adoption               # gap 2: delegated contradiction
    assert "named in the next gate message" in skill                     # gap 3: edits after a gate
    assert "*to fold*" in skill and "interim behaviour" in skill        # gap 4: held and to-fold gaps
    assert "any work its exit needs" in skill                           # gap 5: work that is not code
    assert "drop any line that names the bootstrap branch" in skill     # gap 6: carried-over branch line
    assert "without a note about the bootstrap branch" not in skill


def test_layers_documents_the_plan_shape_and_tier_gating():
    layers = (SKILL_DIR / "references" / "core" / "layers.md").read_text(encoding="utf-8")
    assert "`**Shape:**`" in layers and "standard and full" in layers


def test_open_questions_template_says_where_a_default_goes():
    oq = (TEMPLATES / "OPEN-QUESTIONS.md").read_text(encoding="utf-8")
    assert "none — default:" in oq


def test_plan_lite_bullet_count_reads_one_way():
    lifecycle = (SKILL_DIR / "references" / "core" / "lifecycle.md").read_text(encoding="utf-8")
    workflow = (TEMPLATES / "WORKFLOW.md").read_text(encoding="utf-8")
    assert "one to three bullets" in lifecycle and "one to three Current state bullets" in workflow
    assert "a lite-tier project" in lifecycle


def test_stopping_rules_allow_pushing_the_projects_own_branch():
    agents = (TEMPLATES / "AGENTS.md").read_text(encoding="utf-8")
    economy = (SKILL_DIR / "references" / "core" / "economy.md").read_text(encoding="utf-8")
    for text in (agents, economy):
        assert "pushing its own branch is fine" in text


def test_tracker_procedure_is_written_where_sessions_read_it():
    workflow = _text(TEMPLATES / "WORKFLOW.md")
    assert "tools/sync_tracker.py claim" in workflow
    assert "Closes #" in workflow
    assert "moved back" in workflow, "WORKFLOW.md says the board never changes the repo"
    assert "tools/sync_tracker.py claim" in _text(TEMPLATES / "AGENTS.md")
    skill = _text(SKILL_DIR / "SKILL.md")
    assert "sync_tracker.py" in skill and "GitHub Project" in skill
    assert "## 7. Tracker mirror" in _text(REFERENCES / "core" / "parallel-agents.md")
    assert "Closes #" in _text(REFERENCES / "core" / "lifecycle.md")
    assert "sync_tracker.py sync" in _text(REFERENCES / "core" / "long-horizon.md")


def test_idea_to_design_carries_no_double_brace_placeholders():
    skill = ROOT / "skills" / "idea-to-design"
    files = sorted(skill.rglob("*.md"))
    assert files, "skills/idea-to-design/ has no Markdown files"
    bad = [p.relative_to(ROOT).as_posix() for p in files if "{{" in p.read_text(encoding="utf-8")]
    assert bad == []


def test_code_earns_its_place_reaches_the_rules_the_templates_and_the_plan_reviewers():
    economy = _text(REFERENCES / "core" / "economy.md")
    assert "## 1a. Code that earns its place" in economy
    section = economy[economy.index("## 1a."):economy.index("## 2.")]
    for rule in ("Every task traces", "Reuse is named", "A new dependency is named in the plan",
                 "No part with one use", "The smallest approach is on the list", "Dead code leaves"):
        assert rule in section, rule
    assert "reason to leave out a failure case" in section
    agents = _text(TEMPLATES / "AGENTS.md")
    workflow = _text(TEMPLATES / "WORKFLOW.md")
    assert "Don't build what no exit criterion and no design-doc sentence calls for" in agents
    assert "with one use, unless a design doc names it" in agents
    assert "with one use, unless a design doc names it" in workflow
    assert "the least that would meet **Done when**" in workflow
    assert "keep it simple" not in (agents + workflow).lower()
    ground = _text(SKILL_DIR.parent / "project-build" / "assets" / "workflows" / "ground.js")
    assert "that serves neither the feature's line in the milestone" in ground
    assert "held to the same test" in section
    assert "is cut from the plan, not put to the owner" in ground
    assert "a new dependency the plan does not name" in ground
    assert "does every task serve a feature's line" in ground


def test_doc_quality_asks_what_each_part_is_needed_for():
    section = _section(_text(REFERENCES / "core" / "doc-quality.md"), 1)
    assert "6. **Needed.**" in section and "where the owner chose it, it stays" in section


# --------------------------------------------------------------------------- release S: the audit's fixes

BUILD = SKILL_DIR.parent / "project-build"


def test_lite_templates_exist_and_the_roadmap_one_parses_as_lite(tmp_path):
    roadmap = _text(TEMPLATES / "roadmap-lite.md")
    assert "- [ ] " in roadmap and "docs/milestones/" not in roadmap
    agents = _text(TEMPLATES / "AGENTS-lite.md")
    for absent in ("docs/CURRENT.md", "docs/WORKFLOW.md", "DOCS.md", "docs/GLOSSARY.md", "sync_tracker"):
        assert absent not in agents, absent
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "roadmap.md").write_text(re.sub(r"\{\{[^}]+\}\}", "x", roadmap), encoding="utf-8")
    cfg = cd.load_config(tmp_path)
    assert cd.detect_tier(cfg) == "lite"
    assert [p.id for p in cd.parse_roadmap(tmp_path / "docs" / "roadmap.md").phases] == ["P1"]


def test_the_lite_procedure_is_written_down_and_the_build_is_not_offered_there():
    skill = _text(SKILL_DIR / "SKILL.md")
    tiers = _text(REFERENCES / "core" / "tiers.md")
    assert "## 5a. Lite tier" in skill and "references/core/tiers.md §6" in skill
    assert "## 6. Bootstrapping at lite" in tiers
    section = tiers[tiers.index("## 6. Bootstrapping at lite"):]
    for name in ("assets/templates/AGENTS-lite.md", "assets/templates/roadmap-lite.md", "docs/decisions/README.md"):
        assert name in section, name
    assert "at the standard and full tiers; it needs milestone files" in skill


def test_both_stop_hooks_and_the_linter_agree_on_when_a_bootstrap_is_over():
    for hook in (ROOT / "hooks" / "stop.sh", SKILL_DIR / "scripts" / "hooks" / "stop.sh"):
        text = _text(hook)
        assert "docs/CURRENT.md" in text and "docs/decisions/README.md" in text, hook
    assert "def bootstrap_in_progress" in _text(SKILL_DIR / "scripts" / "check_docs.py")


def test_a_bootstrap_can_be_resumed_from_the_repository():
    skill = _text(SKILL_DIR / "SKILL.md")
    assert "## 1b. Where the bootstrap stands" in skill
    section = skill[skill.index("## 1b."):skill.index("## 2. C0")]
    assert "Commit bodies carry what no file holds yet" in section
    assert "git log --format=%B" in section


def test_bootstrap_reads_each_part_of_an_idea_to_design_vision():
    skill = _text(SKILL_DIR / "SKILL.md")
    stub = skill[skill.index("## 6a."):skill.index("## 7.")]
    assert "idea-to-design" in stub and "rework the hook" in stub, "the two parts that act before the reference's turn"
    adoption = _text(SKILL_DIR / "references" / "core" / "adoption.md")
    section = adoption[adoption.index("## 4. Docs-first"):]
    vision = _text(SKILL_DIR.parent / "idea-to-design" / "assets" / "templates" / "vision-readme.md")
    for heading, word in (("## Pillars", "Pillars"), ("## Verdict", "The verdict"),
                          ("## Parked for later", "Parked for later"), ("## Still to design", "Still-to-design"),
                          ("## Decided", "The decided table")):
        assert heading in vision, heading
        assert word in section, word


def test_build_figures_agree_between_the_skill_and_its_budget_reference():
    skill = _text(BUILD / "SKILL.md")
    budget = _text(BUILD / "references" / "budget.md")
    assert "four features, 21 tasks" in skill and "four features, 21 tasks" in budget
    assert "3 h 23 min of machine time" in budget and "about three and a half hours of machine time" in skill
    assert "5 h 45 min" in budget and "nearly six" in skill


def test_build_names_the_three_cases_the_audit_found_unhandled():
    sittings = _text(BUILD / "references" / "sittings.md")
    gates = _text(BUILD / "references" / "needs-and-gates.md")
    close = _text(BUILD / "assets" / "workflows" / "close.js")
    assert "the milestone pays\n   for Ground twice" in sittings
    assert "gets no second one" in sittings and "already has an open pull request" in gates
    assert "or 'close' when the agent returned nothing" in close and "`stoppedAt: 'close'`" in sittings
    assert "stoppedAt: 'close'" in close


def test_docs_first_detail_lives_in_the_reference_and_the_skill_orders_it_read():
    skill = _text(SKILL_DIR / "SKILL.md")
    stub = skill[skill.index("## 6a."):skill.index("## 7.")]
    assert len(stub.splitlines()) < 30, "the outline stays an outline"
    assert "Read it in full as soon as the repository is" in stub
    assert "Docs-first reads `references/core/adoption.md §4` at once" in skill, "the routing line sends it early"
    for n, title in enumerate(("Inventory and classify", "Fix names and inbound links first",
                               "Reconcile instead of brainstorming from blank", "Derive, and say what supersedes what",
                               "Keep the linter off frozen prose"), 1):
        assert f"{n}. **{title}" in stub, "the step numbers this file cites still exist"
    adoption = _text(SKILL_DIR / "references" / "core" / "adoption.md")
    section = adoption[adoption.index("## 4. Docs-first"):]
    for n, title in enumerate(("Inventory and classify", "Fix names and inbound links first",
                               "Reconcile instead of brainstorming from blank", "Derive, and say what supersedes what",
                               "Keep the linter off frozen prose"), 1):
        assert f"{n}. **{title}" in section
    # Inside the reference a bare section number would mean the reference's own section.
    bare = re.findall(r"(?<!`SKILL\.md )(?<!DOCS\.md )(?<!planning\.md )(?<!technology\.md )(?<!\(`)§\w+", section)
    assert bare == [], bare
