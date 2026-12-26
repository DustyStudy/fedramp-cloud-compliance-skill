#!/usr/bin/env python3
"""Build and query FedRAMP reference data from official machine-readable sources.

Sources (both on GitHub):
  - FedRAMP/rules            fedramp-consolidated-rules.json  (rules, KSIs, Class B/C/D baselines, FedRAMP parameters)
  - usnistgov/oscal-content  NIST SP 800-53 Rev5 catalog       (control titles and statements)

Usage:
  fedramp.py lookup <ID> [<ID> ...]   Print official text for a KSI, rule, or control ID.
                                       e.g. KSI-IAM-APM, VDR-TFR-NMV, AC-2(1), ac-2.1, SC-13
                                       A ruleset code (VDR, IEC, SCN) lists all its rules, one line each.
                                       --class c leaves out the other classes' text.
  fedramp.py search <text>            Case-insensitive search across KSIs and rule statements.
  fedramp.py build [--out DIR]        Regenerate references/generated/*.md.
  fedramp.py baseline <b|c|d> [FAM]   List controls in a Rev5 class baseline (optionally one family).
  fedramp.py check                    Verify every rule/KSI/control ID cited in the skill's docs exists.
  fedramp.py check <file> [...]       List every ID a draft cites with its title, and flag the ones that don't exist.

Stdlib only. Downloads are cached for 24h in ~/.cache/fedramp-skill (override: FEDRAMP_SKILL_CACHE).
Set FEDRAMP_SKILL_OFFLINE=1 to use the cache regardless of age.

Pinning: FEDRAMP_SKILL_RULES_REF (default "main") and FEDRAMP_SKILL_NIST_REF (default: the release tag
below) select the git ref (branch, tag, or commit SHA) of FedRAMP/rules and usnistgov/oscal-content to
download. "main" moves; pin it to a full commit SHA for reproducible output. Each ref has its own cache entries.
lookup and search print the rules version and refs to stderr before their results.
"""
from __future__ import annotations

import argparse
import hashlib
import http.client
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

RULES_REF = os.environ.get("FEDRAMP_SKILL_RULES_REF") or "main"
# The release FedRAMP's own site takes its control text from (FedRAMP/2026, tools/data/README.md).
NIST_REF = os.environ.get("FEDRAMP_SKILL_NIST_REF") or "v1.5.0"
if os.environ.get("FEDRAMP_SKILL_MD_REF"):
    print("warning: FEDRAMP_SKILL_MD_REF is no longer used; FedRAMP retired that repo. "
          "Pin control text with FEDRAMP_SKILL_NIST_REF.", file=sys.stderr)
for _ref in (RULES_REF, NIST_REF):
    if not re.fullmatch(r"[A-Za-z0-9._/-]+", _ref) or ".." in _ref:
        raise SystemExit(f"error: invalid git ref {_ref!r} in FEDRAMP_SKILL_RULES_REF/FEDRAMP_SKILL_NIST_REF")
RULES_URL = f"https://raw.githubusercontent.com/FedRAMP/rules/{RULES_REF}/fedramp-consolidated-rules.json"
NIST_URL = (f"https://raw.githubusercontent.com/usnistgov/oscal-content/{NIST_REF}"
            "/nist.gov/SP800-53/rev5/json/NIST_SP-800-53_rev5_catalog-min.json")
SITE = "https://www.fedramp.gov/2026/"

CONTROL_FAMILIES = {
    "AC": "access-control",
    "AT": "awareness-and-training",
    "AU": "audit-and-accountability",
    "CA": "assessment-authorization-and-monitoring",
    "CM": "configuration-management",
    "CP": "contingency-planning",
    "IA": "identification-and-authentication",
    "IR": "incident-response",
    "MA": "maintenance",
    "MP": "media-protection",
    "PE": "physical-and-environmental-protection",
    "PL": "planning",
    "PM": "program-management",
    "PS": "personnel-security",
    "PT": "personally-identifiable-information-processing-and-transparency",
    "RA": "risk-assessment",
    "SA": "system-and-services-acquisition",
    "SC": "system-and-communications-protection",
    "SI": "system-and-information-integrity",
    "SR": "supply-chain-risk-management",
}
FAMILY_NAMES = {k: v.replace("-", " ").title().replace(" And ", " and ").replace(" Of ", " of ") for k, v in CONTROL_FAMILIES.items()}
FAMILY_NAMES["PT"] = "PII Processing and Transparency"

CACHE = Path(os.environ.get("FEDRAMP_SKILL_CACHE", Path.home() / ".cache" / "fedramp-skill"))
TTL = 24 * 3600


# --------------------------------------------------------------------------- fetching

def write_lf(path: Path, text: str) -> None:
    """Write UTF-8 with LF line endings on every OS (the repo stores LF)."""
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def fetch(url: str) -> str:
    CACHE.mkdir(parents=True, exist_ok=True)
    # Hash the full URL so refs like review/a and review_a (or case variants on Windows) never share an entry.
    path = CACHE / hashlib.sha256(url.encode("utf-8")).hexdigest()
    offline = os.environ.get("FEDRAMP_SKILL_OFFLINE") == "1"
    if path.exists() and (offline or time.time() - path.stat().st_mtime < TTL):
        return path.read_text(encoding="utf-8")
    if offline:
        raise SystemExit(
            f"error: FEDRAMP_SKILL_OFFLINE=1 and {url} is not cached.\n"
            "Grep the bundled snapshot in references/generated/ "
            "(rules.md, ksi.md, definitions.md, rev5-baselines.md) instead."
        )
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "fedramp-cloud-compliance-skill"})  # noqa: S310 - https only
        with urllib.request.urlopen(req, timeout=60) as resp:  # noqa: S310 - fixed https URLs built above
            text = resp.read().decode("utf-8")
        json.loads(text)  # both sources are JSON: never cache a proxy's error page
    except (OSError, http.client.HTTPException, ValueError) as exc:  # HTTPException covers truncated reads
        if path.exists():
            print(f"warning: cannot download {url} ({exc}); using stale cache", file=sys.stderr)
            return path.read_text(encoding="utf-8")
        raise SystemExit(
            f"error: cannot download {url}: {exc}\n"
            "Offline and no cache: grep the bundled snapshot in references/generated/ "
            "(rules.md, ksi.md, definitions.md, rev5-baselines.md) instead."
        ) from None
    write_lf(path, text)
    return text


def load_rules() -> dict:
    return json.loads(fetch(RULES_URL))


def load_catalog() -> dict:
    return json.loads(fetch(NIST_URL))


# --------------------------------------------------------------------------- control IDs

CTRL_RE = re.compile(r"^\s*([A-Za-z]{2})[-_ ]?0*(\d+)(?:\s*[(.\-_ ]\s*0*(\d+)\)?)?\s*$")


def parse_control_id(text: str):
    m = CTRL_RE.match(text)
    if not m or m.group(1).upper() not in CONTROL_FAMILIES:
        return None
    return m.group(1).upper(), int(m.group(2)), int(m.group(3)) if m.group(3) else None


def fmt_control(fam: str, num: int, enh: int | None) -> str:
    return f"{fam}-{num}" + (f"({enh})" if enh else "")


def ctl_key(fam: str, num: int, enh: int | None) -> str:
    """Key format used in the rules JSON CTL section, e.g. AC-06-01."""
    return f"{fam}-{num:02d}" + (f"-{enh:02d}" if enh else "")


INSERT_RE = re.compile(r"\{\{ insert: param, (\S+) \}\}")


def fill_params(prose: str, params: dict) -> str:
    """Replace OSCAL parameter inserts with NIST's [Assignment: ...] and [Selection: ...] wording."""
    def insert(m):
        p = params[m.group(1)]
        if "select" in p:
            how = "one or more of" if p["select"].get("how-many") == "one-or-more" else "one of"
            return f"[Selection: {how}: {'; '.join(fill_params(c, params) for c in p['select']['choice'])}]"
        return f"[Assignment: organization-defined {re.sub('^organization-defined ', '', p['label'])}]"
    # NIST leaves a space between some inserts and the punctuation after them.
    return re.sub(r"\s+([,.;:\]])", r"\1", INSERT_RE.sub(insert, prose))


def statement_lines(part: dict, params: dict, depth: int = 0) -> list[str]:
    prose = fill_params(part.get("prose", ""), params)
    if part["name"] == "item":
        label = next(p["value"] for p in part["props"] if p["name"] == "label")
        out = [f"{'    ' * depth}- **{label}** {prose}"]
        depth += 1
    else:
        out = [prose] if prose else []
    for sub in part.get("parts", []):
        out += statement_lines(sub, params, depth)
    return out


def withdrawn_line(control: dict) -> str:
    """Say where NIST moved a withdrawn control, e.g. link #ac-2_smt.k -> AC-2."""
    into = []
    for link in control.get("links", []):
        key = parse_control_id(link["href"].lstrip("#").split("_")[0])
        into.append(f"{link['rel'].replace('-', ' ')} {fmt_control(*key) if key else link['href']}")
    return "Withdrawn by NIST" + (f" ({'; '.join(into)})" if into else "") + "."


def baseline_classes(entry: dict) -> list[str]:
    """The classes whose Rev5 baseline holds a control: those where the rules JSON says MUST."""
    forces = {c: entry["varies_by_class"][c]["force"] for c in "bcd"}
    # A new force would otherwise read as "not in this class" instead of failing.
    if not set(forces.values()) <= {"MUST", "MAY"}:
        raise ValueError(f"unknown force in {forces}")
    return [c.upper() for c, force in forces.items() if force == "MUST"]


def load_controls(data: dict) -> dict:
    """Return {(fam,num,enh): {"title", "classes", "body"}}: text from NIST's catalog, classes from the rules JSON."""
    catalog = load_catalog()
    try:
        found = [c for group in catalog["catalog"]["groups"] for c in group["controls"]]
        found += [e for c in found for e in c.get("controls", [])]
        params = {p["id"]: p for c in found for p in c.get("params", [])}
        classes = {key: baseline_classes(entry) for fam in data["CTL"].values() for key, entry in fam.items()}
        controls = {}
        for c in found:
            key = parse_control_id(c["id"])
            body = [line for part in c.get("parts", []) if part["name"] == "statement" for line in statement_lines(part, params)]
            if any(p["name"] == "status" and p["value"] == "withdrawn" for p in c.get("props", [])):
                body = [withdrawn_line(c)]
            controls[key] = {"title": c["title"], "classes": classes.pop(ctl_key(*key), []), "body": "\n".join(body)}
        if classes:
            raise ValueError(f"controls missing from the NIST catalog: {', '.join(sorted(classes))}")
        for cls in "BCD":
            if not any(cls in c["classes"] for c in controls.values()):
                raise ValueError(f"no controls in Class {cls}")
    except (LookupError, TypeError, ValueError, AttributeError, StopIteration) as exc:
        raise SystemExit(f"error: cannot read the control data ({type(exc).__name__}: {exc}); "
                         "the FedRAMP or NIST format changed") from None
    return controls


# --------------------------------------------------------------------------- rules helpers

def iter_rules(data: dict):
    """Yield (family_code, family_info, scope, subset, rule_id, rule)."""
    for fam, v in data["FRR"].items():
        for scope, subsets in v["data"].items():
            for subset, rules in subsets.items():
                for rid, rule in rules.items():
                    yield fam, v["info"], scope, subset, rid, rule


def iter_ksis(data: dict):
    for code, cluster in data["KSI"].items():
        for kid, ind in cluster["indicators"].items():
            yield code, cluster, kid, ind


def timeframe(r: dict) -> str:
    num, typ = r.get("timeframe_num"), r.get("timeframe_type")
    lo, hi = r.get("timeframe_num_min"), r.get("timeframe_num_max")
    if typ and lo is not None and hi is not None:
        return f" _(timeframe: {lo}–{hi} {typ})_"
    if typ and num is not None:
        return f" _(timeframe: {num} {typ})_"
    if typ:
        return f" _(timeframe: {typ})_"
    return ""


def pain_lines(pt: dict | None, indent: str = "") -> list[str]:
    """Render PAIN (Potential Agency Impact N-rating) timeframe tables."""
    out = []
    for n, entries in (pt or {}).items():
        parts = [f"{e['description']} {e['timeframe_num']} {e['timeframe_type']}" for e in entries.values()]
        if parts:
            out.append(f"{indent}- PAIN {n}: " + "; ".join(parts))
    return out


def rule_lines(rid: str, r: dict) -> list[str]:
    out = [f"### {rid} — {r['name']}" + (f" ({r['force']})" if r.get("force") else "")]
    if r.get("affects"):
        out.append(f"_Applies to: {', '.join(r['affects'])}_")
    if r.get("statement"):
        out.append(r["statement"] + timeframe(r))
    for bullet in (r.get("following_information") or []) + (r.get("following_information_bullets") or []):
        out.append(f"- {bullet}")
    out += pain_lines(r.get("pain_timeframes"))
    for cls, cv in (r.get("varies_by_class") or {}).items():
        out.append(class_line(cls, cv) + timeframe(cv))
        for bullet in cv.get("following_information", []) or []:
            out.append(f"    - {bullet}")
        out += pain_lines(cv.get("pain_timeframes"), "    ")
        if cv.get("rev5_controls_list"):
            out.append(f"    - Rev5 controls: {', '.join(cv['rev5_controls_list'])}")
        for note in [cv["note"]] if cv.get("note") else (cv.get("notes") or []):
            out.append(f"    - _Note:_ {note}")
        cls_arts = (cv.get("artifacts") or {}).get("all")
        if cls_arts:
            out.append("    - _Evidence artifacts:_ " + " | ".join(cls_arts))
    for note in [r["note"]] if r.get("note") else (r.get("notes") or []):
        out.append(f"- _Note:_ {note}")
    for danger in [r["danger"]] if isinstance(r.get("danger"), str) else (r.get("danger") or []):
        out.append(f"- **Warning:** {danger}")
    for action in r.get("corrective_actions") or []:
        out.append(f"- _Corrective action:_ {action}")
    for ex in r.get("examples") or []:
        if isinstance(ex, dict):
            out.append(f"- _Example — {ex.get('id', '')}:_")
            for k in ("key_tests", "examples"):
                for item in ex.get(k) or []:
                    out.append(f"    - {item}")
        else:
            out.append(f"- _Example:_ {ex}")
    if r.get("schema"):
        sc = r["schema"]
        out.append(f"- _JSON schema:_ {sc.get('name', '')} {sc.get('url', '')}".rstrip())
    for n in r.get("notification") or []:
        out.append(f"- _Notify via:_ {n.get('name', '')} ({n.get('method', '')}: {n.get('target', '')}) — {n.get('party', '')}")
    arts = (r.get("artifacts") or {}).get("all")
    if arts:
        out.append("- _Evidence artifacts:_ " + " | ".join(arts))
    if r.get("reference_url"):
        out.append(f"- _Reference:_ {r.get('reference', '')} {r['reference_url']}".rstrip())
    return out


def fmt_effective(label: str, eff: dict) -> str:
    """Render an effective-date block using FedRAMP's 2026.09.22 wording."""
    d = eff.get("date", {})
    g = d.get("grace", {})
    grace = g.get("default")
    grace_txt = (f"at the first FedRAMP independent assessment started after {grace}"
                 if g.get("until_next_assessment") else grace)
    return (f"- **{label}** — {eff.get('is')} ({eff.get('current_status', '')}); "
            f"obtaining initial certification {d.get('obtain')}; maintaining certification "
            f"{d.get('maintain')} (SHOULD adopt, else corrective action plan); "
            + (f"optional adoption {d['optional_adoption']}; " if d.get("optional_adoption") else "")
            + f"grace period ends {grace_txt} "
            f"(MUST adopt, else certification revoked)")


def applicability(info: dict) -> list[str]:
    out = []
    for name, sub in (info.get("subsets") or {}).items():
        a = sub.get("applicability", {})
        out.append(
            f"- Subset **{name}** ({sub.get('name', '')}): types {'/'.join(a.get('types', []))}; "
            f"paths {'/'.join(a.get('paths', []))}; classes {'/'.join(a.get('classes', []))}; "
            f"affects {', '.join(a.get('affects', []))}"
        )
    for typ in ("20x", "rev5"):
        eff = (info.get(typ) or {}).get("effective")
        if eff:
            out.append(fmt_effective(typ, eff))
    if info.get("effective") and not any(info.get(t) for t in ("20x", "rev5")):
        out.append(fmt_effective("20x and Rev5", info["effective"]))
    return out


def class_line(cls: str, cv: dict) -> str:
    """One class variant; since CR26.v33 a variant may carry only a force or `applicable`."""
    force = f" ({cv['force']})" if cv.get("force") else ""
    text = cv.get("statement", "")
    if cv.get("applicable") is False:
        text = "Not applicable to this class."
    elif cv.get("applicable") is True and not text:
        text = "Applies to this class."
    return f"- **Class {cls.upper()}{force}:** {text}".rstrip()


def ksi_statement(ind: dict) -> str:
    lines = [ind["statement"]] if ind.get("statement") else []
    if ind.get("force"):
        lines.append(f"- **All classes ({ind['force']})**")
    lines += [class_line(c, v) for c, v in (ind.get("varies_by_class") or {}).items()]
    return "\n".join(lines)


def ksi_controls(ind: dict) -> str:
    ctrls = []
    for c in ind.get("controls", []):
        p = parse_control_id(c)
        ctrls.append(fmt_control(*p) if p else c.upper())
    return ", ".join(ctrls)


def ctl_extras(data: dict, key3) -> list[str]:
    fam, num, enh = key3
    entry = data.get("CTL", {}).get(fam, {}).get(ctl_key(fam, num, enh))
    if not entry:
        return []
    out = []

    def emit(e: dict, prefix: str = ""):
        for p in e.get("parameters", []) or []:
            out.append(f"- {prefix}FedRAMP parameter `{p.get('parameterId')}`: {p.get('value')}")
        for g in e.get("guidance", []) or []:
            out.append(f"- {prefix}FedRAMP guidance: {g}")

    emit(entry)
    for cls, cv in (entry.get("varies_by_class") or {}).items():
        emit(cv, f"Class {cls.upper()} ")
    return out


# --------------------------------------------------------------------------- build

def header(title: str, info: dict) -> list[str]:
    return [
        f"# {title}",
        "",
        "<!-- GENERATED by scripts/fedramp.py build — do not edit by hand. -->",
        f"_Generated from FedRAMP Consolidated Rules **{info['version']}** (last updated {info['last_updated']}, "
        f"downloaded from FedRAMP/rules@{RULES_REF}); control titles from the NIST SP 800-53 Rev5 catalog "
        f"(usnistgov/oscal-content@{NIST_REF})._",
        "_Authoritative source: https://www.fedramp.gov/2026/ — verify anything load-bearing with "
        "`scripts/fedramp.py lookup <ID>`, which pulls the live data._",
        "",
    ]


def build(out_dir: Path) -> None:
    data = load_rules()
    controls = load_controls(data)
    out_dir.mkdir(parents=True, exist_ok=True)

    # KSIs -------------------------------------------------------------------
    lines = header("FedRAMP 20x Key Security Indicators (KSIs)", data["info"])
    lines += ["KSIs apply to the 20x certification type. Each indicator lists its related SP 800-53 Rev5 controls.", ""]
    last = None
    for code, cluster, kid, ind in iter_ksis(data):
        if code != last:
            last = code
            lines += [f"## KSI-{code} — {cluster['name']}", ""]
        lines += [f"### {kid} — {ind['name']}", ksi_statement(ind), ""]
        if ind.get("controls"):
            lines += [f"Related controls: {ksi_controls(ind)}", ""]
    write_lf(out_dir / "ksi.md", "\n".join(lines))

    # Rules ------------------------------------------------------------------
    lines = header("FedRAMP Consolidated Rules for 2026 — rule digest", data["info"])
    lines += [
        "One section per ruleset. Search by rule ID (e.g. `VDR-TFR-NMV`) or ruleset code (e.g. `## SCN`).",
        "Force words (MUST/SHOULD/MAY) are FedRAMP-defined terms; class-varying rules show each class.",
        "",
    ]
    seen = set()
    for fam, info, scope, _, rid, rule in iter_rules(data):
        if fam not in seen:
            seen.add(fam)
            lines += ["", f"## {fam} — {info['name']}", "", info.get("purpose", ""), ""]
            lines += applicability(info)
            lines += [f"- Web: {SITE}reference/{info.get('web_name', '')}/", ""]
        tag = "" if scope == "all" else f" [{scope} only]"
        rl = rule_lines(rid, rule)
        rl[0] += tag
        lines += rl + [""]
    write_lf(out_dir / "rules.md", "\n".join(lines))

    # Definitions --------------------------------------------------------------
    lines = header("FedRAMP Definitions (FRD)", data["info"])
    lines += ["Terms used with specific meaning in the Consolidated Rules. Search by term or `FRD-` ID.", ""]
    for did, dv in sorted(data["FRD"]["data"]["all"].items(), key=lambda kv: kv[1].get("term", "")):
        lines += [f"### {dv.get('term', did)} ({did})", dv.get("definition", "")]
        for note in [dv["note"]] if dv.get("note") else dv.get("notes", []) or []:
            lines.append(f"- _Note:_ {note}")
        lines.append("")
    write_lf(out_dir / "definitions.md", "\n".join(lines))

    # Rev5 baselines -----------------------------------------------------------
    counts = {c: sum(1 for v in controls.values() if c in v["classes"]) for c in "BCD"}
    lines = header("FedRAMP Rev5 control baselines by Certification Class", data["info"])
    lines += [
        "Rev5 Certification Classes B, C, D loosely align with the former Low, Moderate, High baselines "
        "(FedRAMP states there is no direct correlation — see references/program-2026.md).",
        "",
        f"Counts: **Class B {counts['B']}**, **Class C {counts['C']}**, **Class D {counts['D']}** controls + enhancements. "
        "`P` = FedRAMP assigns parameter values and/or adds guidance (run `fedramp.py lookup <ID>`).",
        "",
    ]
    for fam in CONTROL_FAMILIES:
        rows = [(k, v) for k, v in sorted(controls.items(), key=lambda kv: (kv[0][1], kv[0][2] or 0)) if k[0] == fam and v["classes"]]
        if not rows:
            continue
        lines += [f"## {fam} — {FAMILY_NAMES[fam]}", "", "| Control | Title | B | C | D | P |", "|---|---|:-:|:-:|:-:|:-:|"]
        for k, v in rows:
            p = "P" if ctl_extras(data, k) else ""
            marks = ["✓" if c in v["classes"] else "" for c in "BCD"]
            lines.append(f"| {fmt_control(*k)} | {v['title']} | {' | '.join(marks)} | {p} |")
        lines.append("")
    write_lf(out_dir / "rev5-baselines.md", "\n".join(lines))
    print(f"wrote {out_dir} (rules {data['info']['version']}; B={counts['B']} C={counts['C']} D={counts['D']})")


# --------------------------------------------------------------------------- lookup / search

def data_banner(data: dict) -> None:
    """Print the data version to stderr so results stay clean but answers can cite it."""
    print(f"[FedRAMP rules {data['info']['version']}; refs rules@{RULES_REF}, NIST oscal-content@{NIST_REF}]",
          file=sys.stderr)


def one_class(rule: dict, cls: str | None) -> dict:
    """The rule with only one class's variant, so an answer can't pick up another class's number."""
    variants = rule.get("varies_by_class") or {}
    if not cls or not variants:
        return rule
    missing = {"statement": f"No text for this class in FedRAMP's data (only {'/'.join(c.upper() for c in variants)})."}
    return {**rule, "varies_by_class": {cls: variants.get(cls, missing)}}


def ruleset_lines(data: dict, code: str, cls: str | None) -> list[str]:
    """One line per rule in a ruleset: ID, name, force and the start of its text."""
    info = data["FRR"][code]["info"]
    out = [f"{code} — {info['name']}: {info.get('purpose', '')}".rstrip(": "), *applicability(info)]
    for fam, _, scope, _, rid, rule in iter_rules(data):
        if fam != code:
            continue
        variants = one_class(rule, cls).get("varies_by_class") or {}
        words = {c: "not applicable" if v.get("applicable") is False else v.get("force") for c, v in variants.items()}
        force = rule.get("force") or ", ".join(f"{c.upper()} {w}" for c, w in words.items() if w)
        text = rule.get("statement") or next((v["statement"] for v in variants.values() if v.get("statement")), "")
        only = "" if scope == "all" else f" [{scope} only]"
        out.append(f"{rid}{only}: {rule['name']} ({force or 'see lookup'}) — {text[:140]}{'…' if len(text) > 140 else ''}")
    return [*out, f"Source: {SITE}reference/{info.get('web_name', '')}/"]


def lookup(ids: list[str], cls: str | None = None) -> None:
    data = load_rules()
    data_banner(data)
    controls = None
    ksis = {kid.upper(): (cluster, ind) for _, cluster, kid, ind in iter_ksis(data)}
    rules = {rid.upper(): (fam, info, scope, subset, rule) for fam, info, scope, subset, rid, rule in iter_rules(data)}
    for raw in ids:
        q = raw.strip().upper()
        print("=" * 78)
        if q in data["FRR"]:
            print("\n".join(ruleset_lines(data, q, cls)))
            continue
        if q in ksis:
            cluster, ind = ksis[q]
            ind = one_class(ind, cls)
            print(f"{q} — {ind['name']}  [KSI cluster: {cluster['name']}]")
            print(ksi_statement(ind))
            print("Related controls:", ksi_controls(ind))
            print(f"Source: {SITE}reference/key-security-indicators/")
            continue
        if q in rules:
            fam, info, scope, subset, rule = rules[q]
            print(f"[{fam} — {info['name']}]" + ("" if scope == "all" else f" [{scope} only]"))
            print("\n".join(rule_lines(q, one_class(rule, cls))))
            # Applicability and effective/grace dates live on the ruleset, not the rule.
            print("\n".join(x for x in applicability(info) if not x.startswith("- Subset ") or f"**{subset}**" in x))
            print(f"Source: {SITE}reference/{info.get('web_name', '')}/")
            continue
        key = parse_control_id(raw)
        if key:
            controls = controls or load_controls(data)
            c = controls.get(key)
            if not c:
                print(f"{raw}: not found in the SP 800-53 Rev5 catalog")
                continue
            classes = ", ".join(f"Class {x}" for x in c["classes"]) or "not in any FedRAMP Rev5 baseline"
            print(f"{fmt_control(*key)} — {c['title']}  [{classes}]")
            print("\n".join(ctl_extras(data, key)) or "(no FedRAMP-specific parameters or guidance)")
            print("-" * 78)
            print(c["body"])
            used_by = [kid for kid, (_, ind) in ksis.items() if any(parse_control_id(x) == key for x in ind.get("controls", []))]
            if used_by:
                print("-" * 78)
                print("Referenced by KSIs:", ", ".join(used_by))
            print(f"Source: {SITE}reference/controls/{CONTROL_FAMILIES[key[0]]}/")
            continue
        print(f"{raw}: unknown ID (expected a KSI like KSI-IAM-APM, a rule like VDR-TFR-NMV, a ruleset like VDR, or a control like AC-2(1))")


def search(text: str) -> None:
    data = load_rules()
    data_banner(data)
    needle = text.lower()
    for _, _, kid, ind in iter_ksis(data):
        stmt = ksi_statement(ind)
        if needle in (ind["name"] + " " + stmt).lower():
            print(f"{kid}: {ind['name']} — {stmt[:160]}")
    for *_, rid, rule in iter_rules(data):
        blob = json.dumps(rule).lower()
        if needle in blob:
            if rule.get("statement"):
                print(f"{rid}: {rule['name']} ({rule.get('force', '')}) — {rule['statement'][:160]}")
            else:
                forces = ", ".join(f"{c.upper()}={v.get('force', '?')}" for c, v in (rule.get("varies_by_class") or {}).items())
                print(f"{rid}: {rule['name']} (varies by class: {forces}) — run `lookup {rid}` for per-class text")


def baseline(cls: str, fam: str | None) -> None:
    cls = cls.upper()
    controls = load_controls(load_rules())
    rows = [k for k, v in controls.items() if cls in v["classes"] and (not fam or k[0] == fam.upper())]
    for k in sorted(rows, key=lambda k: (list(CONTROL_FAMILIES).index(k[0]), k[1], k[2] or 0)):
        print(f"{fmt_control(*k):12} {controls[k]['title']}")
    print(f"-- {len(rows)} controls in Class {cls}" + (f" family {fam.upper()}" if fam else ""))



def check(skill_dir: Path) -> int:
    """Fail if hand-written docs cite rule, KSI, or control IDs that don't exist upstream."""
    data = load_rules()
    controls = load_controls(data)
    rule_ids = {rid for *_, rid, _ in iter_rules(data)}
    ksi_ids = {kid for *_, kid, _ in iter_ksis(data)}
    clusters = {f"KSI-{c}" for c in data["KSI"]}
    errors = []
    docs = [skill_dir / "SKILL.md"] + sorted((skill_dir / "references").glob("*.md"))
    for doc in docs:
        text = doc.read_text(encoding="utf-8")
        for n, line in enumerate(text.splitlines(), 1):
            for m in re.finditer(r"\b(KSI-[A-Z]{3}(?:-[A-Z]{3})?)\b(?!-\*)", line):
                tok = m.group(1)
                if tok not in ksi_ids and tok not in clusters:
                    errors.append(f"{doc.name}:{n}: unknown KSI {tok}")
            for m in re.finditer(r"(?<![A-Z-])([A-Z]{3}-[A-Z]{3}-[A-Z]{3})\b", line):
                tok = m.group(1)
                if not tok.startswith("KSI-") and tok not in rule_ids:
                    errors.append(f"{doc.name}:{n}: unknown rule {tok}")
            cluster_re = "|".join(data["KSI"])
            for m in re.finditer(rf"(?<![A-Za-z-])((?:{cluster_re})-[A-Z]{{3}})\b(?!-)", line):
                if f"KSI-{m.group(1)}" not in ksi_ids:
                    errors.append(f"{doc.name}:{n}: unknown KSI shorthand {m.group(1)}")
            for m in re.finditer(r"(?<![A-Za-z0-9-])([A-Z]{2}-\d{1,2}(?:\(\d{1,2}\))?)(?![\w(])", line):
                key = parse_control_id(m.group(1))
                if key and key not in controls:
                    errors.append(f"{doc.name}:{n}: unknown control {m.group(1)}")
        for m in re.finditer(r"\]\(((?!https?:)[^)#]+)\)", text):
            if not (doc.parent / m.group(1)).exists():
                errors.append(f"{doc.name}: broken link {m.group(1)}")
    fm = (skill_dir / "SKILL.md").read_text(encoding="utf-8").split("---")
    if len(fm) < 3 or "name: fedramp-cloud-compliance" not in fm[1] or "description:" not in fm[1]:
        errors.append("SKILL.md: missing or invalid frontmatter")
    for e in errors:
        print(e)
    print(f"checked {len(docs)} docs: {len(errors)} problem(s)")
    return 1 if errors else 0


def check_drafts(paths: list[Path]) -> int:
    """Print each ID cited in the user's own drafts with its official title, so a wrong mapping is easy to see."""
    data = load_rules()
    data_banner(data)
    titles = {rid: f"{r['name']} ({r.get('force') or 'varies by class'})" for *_, rid, r in iter_rules(data)}
    titles |= {kid: ind["name"] for *_, kid, ind in iter_ksis(data)}
    controls = load_controls(data)
    for key, c in controls.items():
        classes = "/".join(c["classes"])
        titles[fmt_control(*key)] = f"{c['title']} [{'Class ' + classes if classes else 'not in any FedRAMP Rev5 baseline'}]"
    families = "|".join(CONTROL_FAMILIES)
    # A control may be written AC-2(1), AC-2 (1) or ac-2.1. AC-2(a) cites part a of AC-2; any other suffix is kept, so it is flagged.
    cited = re.compile(rf"(?<![\w-])(?:[A-Z]{{3}}-[A-Z]{{3}}-[A-Z]{{3}}|(?i:{families})-\d+(?:\.\d+| ?\(\d+\)|\((?![a-z]\))[^()\n]*\))?)(?![\w-])")
    ids = set()
    for text in (m for path in paths for m in cited.findall(path.read_text(encoding="utf-8"))):
        key = parse_control_id(text)
        ids.add(fmt_control(*key) if key in controls else text)
    ids = sorted(ids)
    unknown = [i for i in ids if i not in titles]
    for i in ids:
        print(f"{i}: {titles.get(i, 'UNKNOWN ID')}")
    print(f"checked {len(ids)} IDs: {len(unknown)} unknown")
    return 1 if unknown else 0


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("lookup")
    p.add_argument("ids", nargs="+")
    p.add_argument("--class", dest="cls", type=str.lower, choices=list("abcd"))
    sub.add_parser("search").add_argument("text", nargs="+")
    p = sub.add_parser("baseline")
    p.add_argument("cls", choices=list("bcdBCD"))
    p.add_argument("family", nargs="?")
    sub.add_parser("check").add_argument("files", nargs="*", type=Path)
    p = sub.add_parser("build")
    p.add_argument("--out", type=Path, default=Path(__file__).resolve().parent.parent / "references" / "generated")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if a.cmd == "lookup":
        lookup(a.ids, a.cls)
    elif a.cmd == "search":
        search(" ".join(a.text))
    elif a.cmd == "baseline":
        baseline(a.cls, a.family)
    elif a.cmd == "check":
        sys.exit(check_drafts(a.files) if a.files else check(Path(__file__).resolve().parent.parent))
    else:
        build(a.out)


if __name__ == "__main__":
    main()
