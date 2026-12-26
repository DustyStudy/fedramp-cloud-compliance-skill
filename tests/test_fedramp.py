"""Offline unit tests for scripts/fedramp.py. The live data is replaced with a
small fixture, so these run without network access; CI's `fedramp.py check`
step still validates the real docs against FedRAMP's published data."""

import importlib.util
import pathlib

import pytest

SCRIPT = pathlib.Path(__file__).resolve().parent.parent / "skills" / "fedramp-cloud-compliance" / "scripts" / "fedramp.py"
spec = importlib.util.spec_from_file_location("fedramp", SCRIPT)
fedramp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fedramp)

RULES = {
    "info": {"version": "2026.09.22"},
    "FRR": {
        "VDR": {
            "info": {"name": "Vulnerability Detection and Response", "web_name": "vdr"},
            "data": {
                "all": {
                    "TFR": {
                        "VDR-TFR-PVR": {
                            "name": "Persistent vulnerability remediation",
                            "force": "MUST",
                            "statement": "Remediate within the timeframe.",
                            "timeframe_num": 30,
                            "timeframe_type": "days",
                        }
                    }
                }
            },
        }
    },
    "KSI": {
        "IAM": {
            "name": "Identity and Access Management",
            "indicators": {"KSI-IAM-APM": {"name": "Phishing-resistant MFA", "statement": "Use it.", "controls": ["ac-2.1", "IA-2"]}},
        }
    },
    "FRD": {"data": {"all": {}}},
    "CTL": {"AC": {"AC-02-01": {"parameters": [{"parameterId": "ac-2.1_prm_1", "value": "24 hours"}]}}},
}
CONTROLS = {("AC", 2, 1): {"title": "Automated Account Management", "classes": ["C", "D"], "body": ""}, ("IA", 2, None): {"title": "Identification", "classes": ["B", "C", "D"], "body": ""}}


@pytest.mark.parametrize(
    "text, expected",
    [
        ("AC-2", ("AC", 2, None)),
        ("AC-2(1)", ("AC", 2, 1)),
        ("ac-2.1", ("AC", 2, 1)),
        ("SC-013", ("SC", 13, None)),
        (" IA-2 (12) ", ("IA", 2, 12)),
        ("ZZ-1", None),
        ("KSI-IAM-APM", None),
    ],
)
def test_parse_control_id(text, expected):
    assert fedramp.parse_control_id(text) == expected


def test_control_formatting_round_trips():
    assert fedramp.fmt_control("AC", 2, 1) == "AC-2(1)"
    assert fedramp.ctl_key("AC", 6, 1) == "AC-06-01"
    assert fedramp.ctl_key("SC", 13, None) == "SC-13"


def test_timeframe_rendering():
    assert fedramp.timeframe({"timeframe_num": 30, "timeframe_type": "days"}) == " _(timeframe: 30 days)_"
    assert fedramp.timeframe({"timeframe_num_min": 1, "timeframe_num_max": 3, "timeframe_type": "days"}) == " _(timeframe: 1–3 days)_"
    assert fedramp.timeframe({}) == ""


def test_rule_lines_include_force_statement_and_class_variants():
    lines = fedramp.rule_lines(
        "VDR-TFR-X",
        {"name": "Example", "force": "MUST", "statement": "Do it.", "varies_by_class": {"c": {"force": "SHOULD", "statement": "Do less."}}},
    )
    assert lines[0] == "### VDR-TFR-X — Example (MUST)"
    assert "Do it." in lines
    assert "- **Class C (SHOULD):** Do less." in lines


def test_v33_class_variants_render_force_applicability_and_notes():
    lines = fedramp.rule_lines(
        "CDS-X",
        {"name": "Example", "force": "MUST", "statement": "Do it.", "varies_by_class": {
            "a": {"applicable": False}, "b": {"applicable": True}, "c": {"notes": ["N1", "N2"]}}},
    )
    assert "- **Class A:** Not applicable to this class." in lines
    assert "- **Class B:** Applies to this class." in lines
    assert "    - _Note:_ N1" in lines and "    - _Note:_ N2" in lines
    ksi = fedramp.ksi_statement({"statement": "Log changes.", "varies_by_class": {"a": {"force": "MAY"}, "c": {"force": "MUST"}}})
    assert ksi.splitlines() == ["Log changes.", "- **Class A (MAY):**", "- **Class C (MUST):**"]
    assert fedramp.ksi_statement({"statement": "S.", "force": "MUST"}) == "S.\n- **All classes (MUST)**"


def test_ksi_controls_normalizes_ids():
    assert fedramp.ksi_controls({"controls": ["ac-2.1", "IA-2"]}) == "AC-2(1), IA-2"


def test_ctl_extras_reads_fedramp_parameters():
    assert fedramp.ctl_extras(RULES, ("AC", 2, 1)) == ["- FedRAMP parameter `ac-2.1_prm_1`: 24 hours"]


@pytest.fixture
def skill_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(fedramp, "load_rules", lambda: RULES)
    monkeypatch.setattr(fedramp, "load_controls", lambda data: CONTROLS)
    (tmp_path / "references").mkdir()
    (tmp_path / "references" / "aws.md").write_text("ok", encoding="utf-8")
    return tmp_path


def _skill(skill_dir, body):
    (skill_dir / "SKILL.md").write_text(f"---\nname: fedramp-cloud-compliance\ndescription: x\n---\n{body}\n", encoding="utf-8")


def test_check_passes_for_known_ids_and_links(skill_dir):
    _skill(skill_dir, "Use KSI-IAM-APM, VDR-TFR-PVR, AC-2(1) and IA-2. See [AWS](references/aws.md).")

    assert fedramp.check(skill_dir) == 0


@pytest.mark.parametrize(
    "body, problem",
    [
        ("KSI-IAM-XYZ", "unknown KSI KSI-IAM-XYZ"),
        ("VDR-TFR-ZZZ", "unknown rule VDR-TFR-ZZZ"),
        ("AC-2(9)", "unknown control AC-2(9)"),
        ("[gone](references/missing.md)", "broken link references/missing.md"),
    ],
)
def test_check_flags_unknown_ids_and_broken_links(skill_dir, capsys, body, problem):
    _skill(skill_dir, body)

    assert fedramp.check(skill_dir) == 1
    assert problem in capsys.readouterr().out


def test_check_requires_frontmatter(skill_dir, capsys):
    (skill_dir / "SKILL.md").write_text("# no frontmatter\n", encoding="utf-8")

    assert fedramp.check(skill_dir) == 1
    assert "missing or invalid frontmatter" in capsys.readouterr().out


def _load_with_env(monkeypatch, **env):
    for k, v in env.items():
        monkeypatch.setenv(k, v)
    mod = importlib.util.module_from_spec(importlib.util.spec_from_file_location("fedramp_pinned", SCRIPT))
    mod.__spec__.loader.exec_module(mod)
    return mod


def test_refs_pin_download_urls(monkeypatch):
    mod = _load_with_env(monkeypatch, FEDRAMP_SKILL_RULES_REF="abc123", FEDRAMP_SKILL_NIST_REF="v9.9")
    assert "/FedRAMP/rules/abc123/" in mod.RULES_URL
    assert "/usnistgov/oscal-content/v9.9/" in mod.NIST_URL


def test_the_old_markdown_pin_is_reported_as_unused(monkeypatch, capsys):
    _load_with_env(monkeypatch, FEDRAMP_SKILL_MD_REF="v1.2")
    assert "FEDRAMP_SKILL_MD_REF is no longer used" in capsys.readouterr().err


def test_nothing_is_downloaded_from_the_retired_mirror():
    assert "raw.githubusercontent.com/FedRAMP/2026-markdown" not in SCRIPT.read_text(encoding="utf-8")


@pytest.mark.parametrize("ref", ["a b", "../main", "main?x=1"])
def test_invalid_refs_are_rejected(monkeypatch, ref):
    with pytest.raises(SystemExit):
        _load_with_env(monkeypatch, FEDRAMP_SKILL_RULES_REF=ref)


def test_data_banner_goes_to_stderr(capsys):
    fedramp.data_banner(RULES)
    out, err = capsys.readouterr()
    assert out == "" and "2026.09.22" in err


class _Resp:
    def __init__(self, body=None, exc=None):
        self.body, self.exc = body, exc

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def read(self):
        if self.exc:
            raise self.exc
        return self.body.encode()


def test_cache_keeps_similar_refs_apart(tmp_path, monkeypatch):
    monkeypatch.setattr(fedramp, "CACHE", tmp_path)
    bodies = iter(['"branch-A"', '"branch-B"'])
    monkeypatch.setattr(fedramp.urllib.request, "urlopen", lambda req, timeout: _Resp(next(bodies)))
    base = "https://raw.githubusercontent.com/FedRAMP/rules/"
    assert fedramp.fetch(base + "review/a/x.json") == '"branch-A"'
    assert fedramp.fetch(base + "review_a/x.json") == '"branch-B"'


def test_truncated_download_falls_back_to_stale_cache(tmp_path, monkeypatch):
    monkeypatch.setattr(fedramp, "CACHE", tmp_path)
    monkeypatch.setattr(fedramp, "TTL", -1)  # every cache entry is stale
    url = "https://raw.githubusercontent.com/FedRAMP/rules/main/x.json"
    monkeypatch.setattr(fedramp.urllib.request, "urlopen", lambda req, timeout: _Resp('"cached"'))
    fedramp.fetch(url)
    truncated = fedramp.http.client.IncompleteRead(b"partial", 100)
    monkeypatch.setattr(fedramp.urllib.request, "urlopen", lambda req, timeout: _Resp(exc=truncated))
    assert fedramp.fetch(url) == '"cached"'
    with pytest.raises(SystemExit):
        fedramp.fetch(url + "?uncached")


def test_an_error_page_is_never_cached(tmp_path, monkeypatch):
    monkeypatch.setattr(fedramp, "CACHE", tmp_path)
    monkeypatch.setattr(fedramp.urllib.request, "urlopen", lambda req, timeout: _Resp("<html>blocked</html>"))
    with pytest.raises(SystemExit, match="cannot download"):
        fedramp.load_catalog()
    assert not list(tmp_path.iterdir())


def _item(label, prose, *parts):
    return {"name": "item", "props": [{"name": "label", "value": label}], "prose": prose, "parts": list(parts)}


def _catalog():
    withdrawn = {"id": "ac-2.10", "title": "Shared Credentials", "props": [{"name": "status", "value": "withdrawn"}],
                 "links": [{"href": "#ac-2_smt.k", "rel": "incorporated-into"}]}
    enhancement = {"id": "ac-2.1", "title": "Automated Management", "parts": [
        {"name": "statement", "prose": "Use {{ insert: param, ac-02.01_odp }} ."}],
        "params": [{"id": "ac-02.01_odp", "label": "organization-defined automated mechanisms"}]}
    ac2 = {"id": "ac-2", "title": "Account Management", "controls": [enhancement, withdrawn], "params": [
        {"id": "ac-02_odp.01", "select": {"how-many": "one-or-more", "choice": ["at once", "within {{ insert: param, ac-02_odp.02 }} "]}},
        {"id": "ac-02_odp.02", "label": "time period"}],
        "parts": [{"name": "statement", "parts": [
            _item("a.", "Assign managers;"),
            _item("b.", "Notify them:", _item("1.", "{{ insert: param, ac-02_odp.01 }} on transfer."))]},
            {"name": "guidance", "prose": "Not part of the statement."}]}
    return {"catalog": {"groups": [{"id": "ac", "controls": [ac2]}]}}


def _ctl(b, c, d):
    return {"varies_by_class": {"b": {"force": b}, "c": {"force": c}, "d": {"force": d}}}


def _load(monkeypatch, ctl):
    monkeypatch.setattr(fedramp, "load_catalog", _catalog)
    return fedramp.load_controls({"CTL": {"AC": ctl}})


def test_load_controls_takes_classes_from_the_rules_and_text_from_nist(monkeypatch):
    controls = _load(monkeypatch, {"AC-02": _ctl("MUST", "MUST", "MUST"), "AC-02-01": _ctl("MAY", "MUST", "MUST")})
    assert controls["AC", 2, None] == {
        "title": "Account Management", "classes": ["B", "C", "D"],
        "body": "- **a.** Assign managers;\n- **b.** Notify them:\n    - **1.** [Selection: one or more of: at once; "
                "within [Assignment: organization-defined time period]] on transfer."}
    assert controls["AC", 2, 1]["classes"] == ["C", "D"]  # MAY: not in the Class B baseline
    assert controls["AC", 2, 1]["body"] == "Use [Assignment: organization-defined automated mechanisms]."


def test_load_controls_marks_withdrawn_controls(monkeypatch):
    control = _load(monkeypatch, {"AC-02": _ctl("MUST", "MUST", "MUST")})["AC", 2, 10]
    assert control["classes"] == []
    assert control["body"] == "Withdrawn by NIST (incorporated into AC-2)."


@pytest.mark.parametrize("ctl", [
    {"AC-02": _ctl("MUST", "MUST", "REQUIRED")},  # a new force must not read as "not in this class"
    {"AC-02": {"varies_by_class": {"b": {"force": "MUST"}}}},
    {"AC-02": {}},
    {},  # empty baselines
    {"AC-02": _ctl("MAY", "MUST", "MUST")},  # nothing in Class B
    {"AC-99": _ctl("MUST", "MUST", "MUST")},  # not in the NIST catalog
])
def test_load_controls_fails_on_unrecognized_data(monkeypatch, ctl):
    with pytest.raises(SystemExit, match="format changed"):
        _load(monkeypatch, ctl)


def test_load_controls_fails_without_a_catalog(monkeypatch):
    monkeypatch.setattr(fedramp, "load_catalog", dict)
    with pytest.raises(SystemExit, match="format changed"):
        fedramp.load_controls({"CTL": {}})


def test_lookup_prints_ruleset_applicability_and_dates(monkeypatch, capsys):
    rules = {
        **RULES,
        "FRR": {
            "VDR": {
                **RULES["FRR"]["VDR"],
                "info": {
                    **RULES["FRR"]["VDR"]["info"],
                    "subsets": {
                        "TFR": {"name": "Timeframes", "applicability": {"types": ["20x"], "classes": ["B", "C"]}},
                        "OTH": {"name": "Other", "applicability": {"types": ["rev5"]}},
                    },
                    "effective": {"obtaining": "2026-12-07"},
                },
            }
        },
    }
    monkeypatch.setattr(fedramp, "load_rules", lambda: rules)
    monkeypatch.setattr(fedramp, "fmt_effective", lambda typ, eff: f"- {typ}: {eff['obtaining']}")
    fedramp.lookup(["VDR-TFR-PVR"])
    out = capsys.readouterr().out
    assert "**TFR**" in out and "**OTH**" not in out
    assert "2026-12-07" in out


def _varying_rules():
    pvr = {"name": "Expectations", "varies_by_class": {
        "b": {"force": "SHOULD", "statement": "Class B text.", "timeframe_num": 8, "timeframe_type": "days"},
        "c": {"force": "MUST", "statement": "Class C text.", "timeframe_num": 4, "timeframe_type": "days"}}}
    kev = {"name": "Known exploited", "force": "SHOULD", "statement": "x" * 200}
    info = {"name": "Vulnerability Detection and Response", "web_name": "vdr", "purpose": "Why."}
    return {**RULES, "FRR": {"VDR": {"info": info, "data": {"all": {"TFR": {"VDR-TFR-PVR": pvr}}, "rev5": {"TFR": {"VDR-TFR-KEV": kev}}}}}}


def test_lookup_of_a_ruleset_lists_each_rule_once(monkeypatch, capsys):
    monkeypatch.setattr(fedramp, "load_rules", _varying_rules)
    fedramp.lookup(["vdr"])
    lines = capsys.readouterr().out.splitlines()
    assert "VDR-TFR-PVR: Expectations (B SHOULD, C MUST) — Class B text." in lines
    assert "VDR-TFR-KEV [rev5 only]: Known exploited (SHOULD) — " + "x" * 140 + "…" in lines


def test_lookup_for_one_class_leaves_out_the_others(monkeypatch, capsys):
    monkeypatch.setattr(fedramp, "load_rules", _varying_rules)
    fedramp.lookup(["VDR", "VDR-TFR-PVR"], "c")
    out = capsys.readouterr().out
    assert "Class C text." in out and "4 days" in out
    assert "Class B" not in out and "8 days" not in out


def test_lookup_says_so_when_the_class_has_no_text(monkeypatch, capsys):
    monkeypatch.setattr(fedramp, "load_rules", _varying_rules)
    fedramp.lookup(["VDR", "VDR-TFR-PVR"], "a")
    out = capsys.readouterr().out
    assert out.count("No text for this class in FedRAMP's data (only B/C).") == 2
    assert "Class B text." not in out and "Class C text." not in out


def test_ruleset_lists_a_rule_that_does_not_apply_to_the_class(monkeypatch, capsys):
    data = _varying_rules()
    data["FRR"]["VDR"]["data"]["all"]["TFR"]["VDR-TFR-PVR"]["varies_by_class"]["a"] = {"applicable": False}
    monkeypatch.setattr(fedramp, "load_rules", lambda: data)
    fedramp.lookup(["VDR"], "a")
    assert "VDR-TFR-PVR: Expectations (A not applicable)" in capsys.readouterr().out


def test_check_drafts_names_cited_ids_and_flags_unknown_ones(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(fedramp, "load_rules", lambda: RULES)
    monkeypatch.setattr(fedramp, "load_controls", lambda data: CONTROLS)
    draft = tmp_path / "review.md"
    draft.write_text("AC-2(1), `VDR-TFR-PVR` and KSI-IAM-APM, not SHA-256 or US-EAST-1.", encoding="utf-8")
    assert fedramp.check_drafts([draft]) == 0
    assert "AC-2(1): Automated Account Management [Class C/D]" in capsys.readouterr().out
    draft.write_text("VDR-TFR-ZZZ and AC-99", encoding="utf-8")
    assert fedramp.check_drafts([draft]) == 1
    assert "AC-99: UNKNOWN ID" in capsys.readouterr().out


@pytest.mark.parametrize("text, line, code", [
    ("AC-2 (1)", "AC-2(1): Automated", 0),
    ("ac-2.1", "AC-2(1): Automated", 0),
    ("AC-02(01)", "AC-2(1): Automated", 0),
    ("IA-2(a)", "IA-2: Identification", 0),  # part a of the control, not an enhancement
    ("IA-2 (see below)", "IA-2: Identification", 0),
    ("IA-2(0)", "IA-2(0): UNKNOWN ID", 1),
    ("IA-2(100)", "IA-2(100): UNKNOWN ID", 1),
    ("IA-2(garbage)", "IA-2(garbage): UNKNOWN ID", 1),
    ("IA-2(1, 2)", "IA-2(1, 2): UNKNOWN ID", 1),
])
def test_check_drafts_reads_every_way_to_write_a_control(tmp_path, monkeypatch, capsys, text, line, code):
    monkeypatch.setattr(fedramp, "load_rules", lambda: RULES)
    monkeypatch.setattr(fedramp, "load_controls", lambda data: CONTROLS)
    draft = tmp_path / "review.md"
    draft.write_text(f"See {text}, then stop.", encoding="utf-8")
    assert fedramp.check_drafts([draft]) == code
    assert line in capsys.readouterr().out
