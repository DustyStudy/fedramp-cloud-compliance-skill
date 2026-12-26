"""Checks that Anthropic's plugin directory makes and that a release can silently break."""

import importlib.util
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "fedramp-cloud-compliance"


def test_plugin_version_matches_latest_release():
    version = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
    latest = re.search(r"^## \[(\d[^\]]*)\]", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M).group(1)
    assert version == latest


def test_skill_description_fits_the_agent_skills_limit():
    description = re.search(r"^description: (.+)$", (SKILL / "SKILL.md").read_text(encoding="utf-8"), re.M).group(1)
    assert description[0] not in ">|"  # a YAML block would hide its length from this one-line match
    assert len(description) <= 1024


def test_skill_files_stay_under_the_directory_size_limit():
    # The weekly refresh grows references/generated/rules.md.
    assert [p.name for p in SKILL.rglob("*") if p.is_file() and p.stat().st_size >= 256 * 1024] == []


def test_directory_edition_is_current_and_has_only_allowed_files(tmp_path):
    spec = importlib.util.spec_from_file_location("build_directory_plugin", ROOT / "scripts" / "build_directory_plugin.py")
    builder = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(builder)
    builder.build(tmp_path)

    def files(folder):
        return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*") if p.is_file()}

    committed = files(ROOT / "directory-plugin")
    readme = committed.pop("README.md")
    assert committed == files(tmp_path), "run: python scripts/build_directory_plugin.py"
    # Without Verified status the directory takes no scripts and at most 500 KiB of files other than images.
    assert {name for name in committed if not name.endswith(".md")} == {
        ".claude-plugin/plugin.json", ".claude-plugin/icon.png", "LICENSE"}
    assert len(readme) + sum(len(data) for name, data in committed.items() if not name.endswith(".png")) <= 500 * 1024
