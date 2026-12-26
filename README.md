# FedRAMP Cloud Compliance Skill

**FedRAMP answers with the rule ID attached, inside the coding agent you already use.**

FedRAMP's rules changed in 2026, so what a model remembers about FedRAMP before then is out of date. This
[Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) gives Claude Code and other
skill-aware agents the **FedRAMP Consolidated Rules for 2026** (20x and Rev5), plus implementation guides for **AWS, Azure
and Google Cloud**. It is for engineers and GRC teams who design, build, review and document systems for FedRAMP.

[Quick start](#quick-start) · [What you get](#what-you-get) · [How it works](#how-it-works) · [Good to know](#good-to-know) · [Documentation](#documentation)

[![CI](https://github.com/DustyStudy/fedramp-cloud-compliance-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/DustyStudy/fedramp-cloud-compliance-skill/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/DustyStudy/fedramp-cloud-compliance-skill/badge)](https://scorecard.dev/viewer/?uri=github.com/DustyStudy/fedramp-cloud-compliance-skill)

## Quick start

<a name="install"></a>

Install it for Claude Code (into `~/.claude/skills/`):

```bash
npx -y skills add DustyStudy/fedramp-cloud-compliance-skill --skill fedramp-cloud-compliance --agent claude-code --global
```

Or as a Claude Code plugin (2.1.275 or later), from the
[cloud-security-skills](https://github.com/DustyStudy/cloud-security-skills) marketplace:

```
/plugin install fedramp-cloud-compliance --marketplace DustyStudy/cloud-security-skills
```

Then ask your agent a real question:

- "How long do we have to send an initial incident report for a PAIN 4 incident at Class D?"
- "Review this Terraform for FedRAMP Class C issues."
- "Which Azure services and settings support KSI-IAM-APM and IA-2(1)?"
- "Help me build a Class D landing zone in AWS GovCloud with Terraform and GitHub Actions."
- "Draft SDR entries for the VDR ruleset for our GKE-based service."

**See the source for yourself.** The skill looks up official text with a small script that you can run too. It needs Python 3.9+
and network access, and nothing else:

```bash
git clone https://github.com/DustyStudy/fedramp-cloud-compliance-skill.git
cd fedramp-cloud-compliance-skill
python skills/fedramp-cloud-compliance/scripts/fedramp.py lookup KSI-IAM-SNU
```

```text
[FedRAMP rules 33; refs rules@main, NIST oscal-content@v1.5.0]
==============================================================================
KSI-IAM-SNU — Securing Non-User Authentication  [KSI cluster: Identity and Access Management]
Appropriately secure authentication methods are used and persistently reviewed for non-user accounts and services.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**
Related controls: AC-2, AC-2(2), AC-2(9), AC-4, AC-6(5), AU-10, IA-2(5), IA-3, IA-5(2), RA-5(5)
Source: https://www.fedramp.gov/2026/reference/key-security-indicators/
```

Run `lookup IEC-CSO-IIR` to answer the first question above: at PAIN 4, the initial incident report is due in 0.25 hours at
Class D, 1 hour at Class C and 6 hours at Class B (rules version 33).

<details>
<summary>Install without <code>npx</code>, or for one project</summary>

```bash
git clone https://github.com/DustyStudy/fedramp-cloud-compliance-skill.git
mkdir -p ~/.claude/skills
cp -r fedramp-cloud-compliance-skill/skills/fedramp-cloud-compliance ~/.claude/skills/
# or keep it updatable with a symlink (on Windows, use a directory junction: mklink /J):
# ln -s "$PWD/fedramp-cloud-compliance-skill/skills/fedramp-cloud-compliance" ~/.claude/skills/
```

For a single project, use `.claude/skills/` in that project instead of `~/.claude/skills/`.

</details>

## What you get

- **Answers you can check.** The skill tells the agent to cite rule, KSI and control IDs, and to confirm timeframes and
  MUST/SHOULD/MAY against FedRAMP's own data.
- **Controls mapped to real services.** NIST SP 800-53 Rev5 controls and 20x Key Security Indicators mapped to
  [AWS](skills/fedramp-cloud-compliance/references/aws.md), [Azure](skills/fedramp-cloud-compliance/references/azure.md) and
  [Google Cloud](skills/fedramp-cloud-compliance/references/gcp.md) services: what the provider covers, and what you still have to do.
- **Terraform and pipeline reviews.** A 91-item checklist covers the
  [code](skills/fedramp-cloud-compliance/references/terraform-checks.md) and the
  [GitHub Actions workflows](skills/fedramp-cloud-compliance/references/pipeline-checks.md) that deploy it. Findings carry a fix
  and the IDs they map to.
- **A GovCloud build order.** A [staged guide](skills/fedramp-cloud-compliance/references/govcloud-build.md) from accounts and
  landing zone to guardrails, network and evidence, with the GovCloud feature gaps that affect the design.
- **First drafts of the paperwork.** [Security Decision Record entries](skills/fedramp-cloud-compliance/references/documentation.md),
  the Certification Package Overview, legacy Rev5 SSP narratives, customer responsibility matrices, and vulnerability, incident
  and significant-change reports. Unknowns are marked `[VERIFY: …]` instead of invented.
- **A map of the process.** [20x vs Rev5, Class A to D, Program vs Agency paths](skills/fedramp-cloud-compliance/references/program-2026.md),
  timelines, continuous monitoring and significant change notification.

**Example.** Ask "What evidence should we collect for account management on AWS?" For **AC-2 (Account Management)**, an IAM
Identity Center assignment export can show current access. Pair it with approval and deprovisioning records to show how that
access was managed.

## How it works

```mermaid
flowchart LR
  F["FedRAMP/rules<br/>and NIST SP 800-53 Rev5"] -->|weekly check, refresh PR| R["Bundled rules, KSIs<br/>and baselines"]
  G["Hand-written guides<br/>AWS, Azure, GCP, GovCloud, Terraform"] --> A
  R --> A["Your agent"]
  F -->|live lookup| A
  A --> O["Answer, review or draft<br/>with rule, KSI and control IDs"]
```

The agent loads only the reference a task needs. Rule text comes from a bundled snapshot that works offline, or from
FedRAMP's live data through `scripts/fedramp.py`. A weekly workflow rebuilds the snapshot and opens a pull request when FedRAMP
changes something. An installed copy does not update itself: reinstall to get a newer snapshot.

## Tested

- **What is bundled:** [243 rules in 17 rulesets](skills/fedramp-cloud-compliance/references/generated/rules.md),
  [46 KSIs](skills/fedramp-cloud-compliance/references/generated/ksi.md), and the
  [Class B, C and D baselines](skills/fedramp-cloud-compliance/references/generated/rev5-baselines.md) (155, 322 and 409 controls
  and enhancements), generated from FedRAMP Consolidated Rules version 33.
- **Checked against live data:** [CI](.github/workflows/ci.yml) fails if a rule, KSI or control ID cited in the skill no longer
  exists in FedRAMP's data.
- **Dated facts:** [docs/sources.md](docs/sources.md) says where each file's content comes from and when it was last checked.

New in [v0.7.0](CHANGELOG.md#070---2026-12-26): a shorter skill that needs fewer steps to answer, lookups for a whole ruleset or a
single class, a check of the IDs in your own drafts, and a [script-free edition](docs/sources.md#the-plugin-directory-edition) for
Anthropic's plugin directory.

## Good to know

- **It never says you are compliant.** The skill tells the agent to say a setting "supports" a control, not that it meets it.
- **The CI check covers IDs, not advice.** It proves that a cited ID exists, not that the guidance is right. Review the output.
- **Terraform cannot show everything.** Training, incident response procedures and recovery testing need other evidence.
- **Drafts are yours to protect.** The skill tells the agent to keep them on your machine. Your prompts still go to whichever
  model your agent uses.
- **Cost:** free, MIT-licensed.

## Privacy and network use

The skill has no telemetry, accounts or credentials, and its author receives no data from it.

- **What runs:** `scripts/fedramp.py`, when your agent looks up a rule or control or you ask for a refresh. Installing it adds
  no hooks or MCP servers.
- **What it downloads:** two public JSON files from raw.githubusercontent.com, FedRAMP's rules (`FedRAMP/rules`) and NIST's
  control catalog (`usnistgov/oscal-content`). The request carries no prompt, code or file content. GitHub sees your IP address,
  as with any download.
- **What it stores:** those two files, in `~/.cache/fedramp-skill`. They are downloaded again after 24 hours and stay on disk
  until you delete the folder. A refresh (`build`) also rewrites the skill's own `references/generated/` files.
- **Turn it off:** set `FEDRAMP_SKILL_OFFLINE=1` to stop all downloads. The bundled snapshot still works, but it leaves out the
  text of NIST controls and FedRAMP's parameter values.

If a lookup fails, see [troubleshooting](docs/sources.md#troubleshooting).

## Disclaimer

This skill supports the *implementation and documentation* of security requirements. It is **not** a FedRAMP certification and
does not replace FedRAMP review, an agency sponsor, or an independent assessment by a FedRAMP Recognized assessor.
Cloud-provider service authorizations change often, so always confirm against each provider's live FedRAMP services-in-scope
list and the rules at https://www.fedramp.gov/2026/. Not affiliated with or endorsed by GSA, FedRAMP, AWS, Microsoft, or Google.

## Documentation

- [SKILL.md](skills/fedramp-cloud-compliance/SKILL.md): the ground rules and workflows your agent follows, and the script reference.
- [docs/sources.md](docs/sources.md): sources, how each stays current, script commands, tests.
- [CHANGELOG.md](CHANGELOG.md): every release.
- [fedramp-terraform-library](https://github.com/DustyStudy/fedramp-terraform-library): AWS modules implementing many of the
  patterns described here.

**Security:** report wrong or unsafe guidance through [SECURITY.md](SECURITY.md).
**License:** [MIT](LICENSE). Releases up to and including 0.3.1 were published under Apache 2.0. FedRAMP rule text in
`references/generated/` is US Government work reproduced from FedRAMP's public repositories.
