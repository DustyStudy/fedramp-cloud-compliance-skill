"""Checks that Anthropic's plugin directory makes and that a release can silently break."""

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
