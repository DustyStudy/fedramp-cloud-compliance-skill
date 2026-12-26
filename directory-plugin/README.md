# FedRAMP Cloud Compliance

FedRAMP answers with the rule ID attached. This plugin gives Claude the FedRAMP Consolidated Rules for 2026 (20x and Rev5) and
implementation guides for AWS, Azure and Google Cloud. It is for engineers and GRC teams who design, build, review and document
systems for FedRAMP.

## What you can ask

- "How long do we have to send an initial incident report for a PAIN 4 incident at Class D?"
- "Review this Terraform for FedRAMP Class C issues."
- "Which Azure services and settings support KSI-IAM-APM and IA-2(1)?"
- "Help me build a Class D landing zone in AWS GovCloud with Terraform and GitHub Actions."
- "Draft Security Decision Record entries for the VDR ruleset for our GKE-based service."

## What is included

- FedRAMP's 2026 rules, Key Security Indicators, definitions, and the Class B, C and D control baselines, as a dated snapshot.
- Guides that map NIST SP 800-53 Rev5 controls and KSIs to AWS, Azure and Google Cloud services.
- A Terraform and deployment pipeline review checklist, and a build order for AWS GovCloud.
- Outlines for FedRAMP documents. Unknowns are marked for you to verify instead of invented.

## What is not included

This edition contains only text, with no scripts. It leaves out NIST's control statement text and the parameter values FedRAMP
assigns to controls. The snapshot updates only when the plugin does, so confirm anything you rely on at
[fedramp.gov/2026](https://www.fedramp.gov/2026/).

The [full skill on GitHub](https://github.com/DustyStudy/fedramp-cloud-compliance-skill) adds a script that looks these up in
FedRAMP's and NIST's current data.

## Privacy

The plugin runs no code, makes no network requests, and collects or stores no data. Its author receives nothing from it. Claude
processes your prompts and files under your own agreement with Anthropic.

## Help

- **An answer looks wrong or out of date:** check the version in the snapshot's header, then
  [open an issue](https://github.com/DustyStudy/fedramp-cloud-compliance-skill/issues).
- **Security problem:** [report it privately](https://github.com/DustyStudy/fedramp-cloud-compliance-skill/security/advisories/new).

## Disclaimer

This plugin supports the implementation and documentation of security requirements. It is not a FedRAMP certification and does
not replace FedRAMP review, an agency sponsor, or an independent assessment. Have a qualified person review its output. Not
affiliated with or endorsed by GSA, FedRAMP, AWS, Microsoft, or Google.

MIT licensed. The FedRAMP rule text is US Government work reproduced from FedRAMP's public repositories.
