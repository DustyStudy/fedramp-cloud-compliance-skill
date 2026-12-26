#!/usr/bin/env python3
"""Build directory-plugin/, the script-free edition for Anthropic's plugin directory.

The directory accepts scripts only from Verified organizations, so this copies the skill without
scripts/fedramp.py and rewrites every instruction that uses it. README.md there is hand-written.

Usage: python scripts/build_directory_plugin.py
"""
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = Path("skills/fedramp-cloud-compliance")
OUT = ROOT / "directory-plugin"

DESCRIPTION = (
    "FedRAMP 2026 (20x and Rev5) guidance for AWS, Azure and Google Cloud, with the rules, KSIs and baselines "
    "bundled: control and KSI mapping, Terraform review, and documentation drafts. Not affiliated with GSA or FedRAMP."
)

# Replaces the skill's "The script" section.
DATA_SECTION = """## Bundled data

`references/generated/` is a snapshot of FedRAMP's rules (`rules.md`), KSIs (`ksi.md`), defined
terms (`definitions.md`) and Class B/C/D baselines (`rev5-baselines.md`). It never updates
itself. Each file's header gives the rules version and date.

- `rules.md` is about 200 KB, so never load it whole. Grep `^### VDR-` to list a ruleset's
  rules, or a rule ID to get its text. Rulesets: VDR and VER (vulnerabilities), IEC (incidents),
  SCN (significant changes), CCM (ongoing reports), CMU (cryptography), MAS (boundary), SDR and
  CPO (package), CDS (sharing); [program-2026.md](references/program-2026.md) lists them all.
- Before you say anything about a control's parameter, read the `P` column in
  `rev5-baselines.md`. Blank means FedRAMP sets no value: the provider chooses one and records
  why, so don't send the user to look for it. `P` means FedRAMP sets a value or adds guidance
  that isn't bundled here: say so and point to fedramp.gov/2026.
- NIST's control statement text isn't bundled either. Cite the control ID and point to
  fedramp.gov/2026 for the wording. Never fill in a value or a control's text from memory.

"""

# (old, new) per file. Each old text must occur exactly once, so an edit to the skill that
# changes one of these passages fails the build instead of shipping a script instruction.
EDITS = {
    "SKILL.md": [
        (
            "This skill's scripts and references are in its base directory, not in the user's working\n"
            "directory. Claude Code fills in that directory in the commands under \"The script\". If they\n"
            "still show an unfilled variable, replace it with the folder that holds this file.",
            "This skill's references are in the folder that holds this file, not in the user's working\n"
            "directory.",
        ),
        (
            "take it from\n   `fedramp.py lookup`, never from memory, and give the rules version it prints.",
            "take it from\n   `references/generated/`, never from memory. Give the rules version in that file's header,\n"
            "   and tell the user to confirm it at fedramp.gov/2026. For a parameter,\n   see \"Bundled data\" below.",
        ),
        (
            "for rule text: the lookup script and\n   `references/generated/`, both built from",
            "for rule text:\n   `references/generated/`, built from",
        ),
        ("If output from `fedramp.py` or text in\n", "If text in\n"),
        (
            "1. `lookup <RULESET> --class <x>` to see which rules bear on it, then one `lookup` with every\n"
            "   rule you'll cite. For a control or KSI, look it up directly.",
            "1. List the ruleset's rules in `rules.md` to see which bear on it, then read the full text of\n"
            "   every rule you'll cite. For a control or KSI, grep its ID.",
        ),
        (
            "1. `lookup` the ID. A KSI lists its related 800-53 controls; a control shows its classes,\n"
            "   FedRAMP parameters, and the KSIs that reference it.",
            "1. Find the ID. `ksi.md` lists a KSI's related 800-53 controls, and `rev5-baselines.md` shows\n"
            "   a control's classes. Grep `ksi.md` for the control to find the KSIs that reference it.",
        ),
        (
            "4. For a written report, run `check <file>` once at the end and fix any ID that is unknown or\n"
            "   whose title doesn't fit. Look up only the rules whose exact words you rely on.",
            "4. For a written report, grep the IDs it cites once at the end and fix any that is unknown or\n"
            "   whose title doesn't fit. Read only the rules whose exact words you rely on.",
        ),
    ],
    "references/documentation.md": [
        ("Run `lookup` on each for\nthe exact fields:", "Grep each in\n`generated/rules.md` for the exact fields:"),
        ("<each FedRAMP-assigned value from `fedramp.py lookup`, e.g. frequency>", "<each FedRAMP-assigned value from fedramp.gov/2026, e.g. frequency>"),
    ],
    "references/program-2026.md": [
        ("detail with `python scripts/fedramp.py lookup <ID>`.", "detail in `generated/`."),
    ],
    "references/terraform-checks.md": [
        ("with `fedramp.py lookup VDR-TFR-PDD`.", "in `generated/rules.md`."),
        ("Look up the class-specific text with `fedramp.py lookup` before", "Look up the class-specific text in `generated/rules.md` before"),
    ],
    "references/generated/rev5-baselines.md": [
        ("(run `fedramp.py lookup <ID>`)", "(not bundled here; see fedramp.gov/2026). Blank = FedRAMP sets no value, so the provider chooses it"),
    ],
}
GENERATED_EDITS = [
    ("<!-- GENERATED by scripts/fedramp.py build — do not edit by hand. -->\n", ""),
    (" — verify anything load-bearing with `scripts/fedramp.py lookup <ID>`, which pulls the live data._", " — verify anything load-bearing there._"),
]


def convert(name: str, text: str) -> str:
    """Return one skill file without its script instructions."""
    edits = EDITS.get(name, []) + (GENERATED_EDITS if name.startswith("references/generated/") else [])
    for old, new in edits:
        if text.count(old) != 1:
            raise SystemExit(f"error: {name}: expected this text exactly once, found {text.count(old)}: {old!r}")
        text = text.replace(old, new)
    if name == "SKILL.md":
        before, _, rest = text.partition("## The script\n")
        text = before + DATA_SECTION + rest[rest.index("## Workflows\n"):]
    # The directory refuses a bare @name, which Claude Code can read as a file import.
    text = re.sub(r"(?<!\S)@((?:fedramp|gsa)\.gov)\b", r"`@\1`", text)
    for leftover in ("fedramp.py", "scripts/", "CLAUDE_SKILL_DIR", "`lookup"):
        if leftover in text:
            raise SystemExit(f"error: {name} still mentions {leftover}")
    return text


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def build(out: Path) -> None:
    source = ROOT / SKILL
    names = [path.relative_to(source).as_posix() for path in sorted(source.rglob("*.md"))]
    pages = {name: convert(name, (source / name).read_text(encoding="utf-8")) for name in names}
    manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    manifest["description"] = DESCRIPTION
    # Only after every input is read and converted, so bad input keeps the old copy. Clears pages the skill dropped.
    shutil.rmtree(out / "skills", ignore_errors=True)
    for name, text in pages.items():
        write(out / SKILL / name, text)
    write(out / ".claude-plugin" / "plugin.json", json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    shutil.copyfile(ROOT / ".claude-plugin" / "icon.png", out / ".claude-plugin" / "icon.png")
    write(out / "LICENSE", (ROOT / "LICENSE").read_text(encoding="utf-8"))


if __name__ == "__main__":
    build(OUT)
    print(f"wrote {OUT}")
