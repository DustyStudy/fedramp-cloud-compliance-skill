# Changelog

All notable changes to this repo are documented here. Format loosely
follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Releases are tagged
`vX.Y.Z`.

## [Unreleased]

## [0.7.1] - 2027-01-01

Monthly re-verification against primary sources.

### Changed
- `program-2026.md`: the Lost Sponsor / Ready Conversion pipeline text and its 2026-08-10 and
  2027-02-19 dates are replaced by FedRAMP's Rev5 Program Closeout: four initiatives, each with
  its own classes and deadline. Source: https://www.fedramp.gov/20x/phase4/rev5/ and its
  initiative pages.
- `program-2026.md`, `documentation.md`: the full `SDR-CSO-FRR` list applies to Classes B-D;
  Class A has a shorter one.
  Source: https://raw.githubusercontent.com/FedRAMP/rules/main/fedramp-consolidated-rules.json
- `aws.md`: AWS's FedRAMP scope page now lists the new AWS Security Hub as well as Security Hub
  CSPM. Source: https://aws.amazon.com/compliance/services-in-scope/FedRAMP/
- `aws.md`: who can get the AWS Certification Package and the Partner Package, and where.
  Source: https://aws.amazon.com/compliance/fedramp/
- `aws.md`, `govcloud-build.md`: two AWS guides disagree on Security Hub CSPM policies in
  GovCloud. Source:
  https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub_cspm.html
  and https://docs.aws.amazon.com/govcloud-us/latest/UserGuide/govcloud-organizations.html
- `aws.md`, `govcloud-build.md`: SSM documents for AWS Config remediation aren't available in
  GovCloud. Source: https://docs.aws.amazon.com/govcloud-us/latest/UserGuide/govcloud-config.html
- `govcloud-build.md`: `CreateGovCloudAccount` needs a management account that is already paired.
  Source: https://docs.aws.amazon.com/organizations/latest/APIReference/API_CreateGovCloudAccount.html
- `terraform-checks.md`, `govcloud-build.md`: the SSE-S3 limit covers direct S3 and ALB legacy log
  delivery; both logs can also go to CloudWatch Logs.
  Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html and
  https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-cloudwatch-logs.html
- `terraform-checks.md`: IMDSv2 can be enforced per Region at the account level. Source:
  https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-IMDS-new-instances.html
- `azure.md`: AKS KMS data encryption, its Azure Government gap, and the legacy KMS etcd path.
  Source: https://learn.microsoft.com/en-us/azure/aks/kms-data-encryption
- `azure.md`: DevOps security in Defender for Cloud is commercial Azure only. Source:
  https://learn.microsoft.com/en-us/azure/defender-for-cloud/support-matrix-defender-for-cloud
- `gcp.md`: Policy Controller is deprecated. Source:
  https://docs.cloud.google.com/kubernetes-engine/policy-controller/docs/overview
- `gcp.md`: Cloud HSM is described as FIPS 140-3 Level 3 or 140-2 Level 3.
  Source: https://docs.cloud.google.com/kms/docs/hsm
- `gcp.md`: the FedRAMP/DoD scope list link follows Google's redirect.
  Source: https://docs.cloud.google.com/docs/security/compliance/fedramp-dod-compliance-scope
- `aws.md`, `program-2026.md`, `govcloud-build.md`: check dates for CMVP #4884, rules version 33
  and the GovCloud gap table.
  Source: https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/4884

### Fixed
- `terraform-checks.md`: `VDR-TFR-PDD` is no longer called ambiguous for Class A, and
  `documentation.md`: `MAS-CSO-IIR` no longer asks for the code used.
  Source: https://raw.githubusercontent.com/FedRAMP/rules/main/fedramp-consolidated-rules.json
- `terraform-checks.md`, `gcp.md`: `storage.secureHttpTransport` is what blocks plain HTTP on
  Cloud Storage. `gcp.md`: what `compute.requireOsLogin` and the CMEK constraints do, and
  `cloudkms.allowedProtectionLevels` for protection levels.
  Source: https://docs.cloud.google.com/organization-policy/reference/org-policy-constraints
- `gcp.md`: how `sql.restrictPublicIp` treats existing instances.
  Source: https://docs.cloud.google.com/sql/docs/mysql/org-policy/org-policy
- `azure.md`: `enable_rbac_authorization` was deprecated in azurerm v4.42.0. Source:
  https://raw.githubusercontent.com/hashicorp/terraform-provider-azurerm/v4.42.0/internal/services/keyvault/key_vault_resource.go
- `govcloud-build.md`: when AWS falls back to `thumbprint_list`. Source:
  https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_oidc.html
- `govcloud-build.md`: the AWS provider lacks *Organizations* invitation resources; it has them
  for other services. Source: https://registry.terraform.io/v1/providers/hashicorp/aws

## [0.7.0] - 2026-12-26

### Added
- `directory-plugin/`: a script-free edition for Anthropic's plugin directory, which accepts
  scripts only from Verified organizations. `scripts/build_directory_plugin.py` generates it, a
  test fails when it is out of date, and the weekly refresh rebuilds it.
- `fedramp.py lookup VDR` lists every rule in a ruleset, one line each. `--class c` leaves out
  the other classes' text.
- `fedramp.py check <file>` names every ID a draft cites and flags the ones that don't exist.
- `pipeline-checks.md` says that a workflow is live once it is on the default branch and its
  role exists, even when the infrastructure it deploys is not.

### Changed
- `SKILL.md` is shorter, and each workflow says which lookups to run.
- The pipeline checklist moved from `terraform-checks.md` to `pipeline-checks.md`, so a review
  without a pipeline doesn't load it.
- The details on caching, pinning and offline use moved from `SKILL.md` to `docs/sources.md`.

## [0.6.0] - 2026-12-26

### Added
- `.claude-plugin/plugin.json` and an icon, so the repo installs as a Claude Code plugin and
  passes `claude plugin validate --profile directory --strict`.
- A README section on privacy and network use, and troubleshooting notes in `docs/sources.md`.
- Tests for the plugin version, the skill description length and the file size limit.

### Changed
- `SKILL.md` gives script paths with `${CLAUDE_SKILL_DIR}`, which Claude Code fills in.
- README rewritten as a product page. The source table, script commands and test notes moved to
  `docs/sources.md`.

## [0.5.1] - 2026-12-25

### Added
- An OpenSSF Scorecard workflow and a README badge.
- `terraform-checks.md`: a warning that a read-only plan role still runs PR-author code and
  can read state secrets.
- `scripts/check.sh`, the checks that define done; CI's `Validate skill` job now runs it.
- shellcheck on every tracked shell script, in CI's `Validate skill` job.
- A Claude Code Stop hook that runs `scripts/check.sh` in cloud sessions, and deny rules
  that stop Claude from editing the hook, its settings or `check.sh`.
- `.github/CODEOWNERS` for the risky paths and `REVIEW.md` for Claude Code Review.

### Changed
- `refresh.yml` runs harden-runner in block mode and checks out without persisted
  credentials.
- CI Python tools install from a hash-pinned `requirements-ci.txt`.
- `SECURITY.md` links the private vulnerability report form.
- `FEDRAMP_SKILL_NIST_REF` replaces `FEDRAMP_SKILL_MD_REF`, which now only prints a warning.

### Fixed
- Control lookups, `baseline`, `check` and `build` work again. FedRAMP retired and emptied
  `FedRAMP/2026-markdown` on 2026-12-24, so they failed without a cached copy. Baselines now
  come from `FedRAMP/rules`, and control text from NIST's SP 800-53 Rev5 catalog
  (`usnistgov/oscal-content` v1.5.0, the release FedRAMP's own site uses). The bundled
  baselines did not change.
- The Stop hook reads a `/tmp/check.tries` value with a leading zero (`08`, `09`) as
  decimal instead of failing with a bash octal error.
- The Stop hook blocks with `{"decision":"block"}` JSON and exit 0 instead of exit 2, so a
  failing check whose output says "No such file" no longer reads as a missing hook script
  and lets Claude stop.

## [0.5.0] - 2026-12-05

Versions 0.4.1 through 0.4.4 were not tagged; v0.5.0 is the first tag after v0.4.0 and
includes their changes.

### Added
- CI lints `fedramp.py` and the tests with ruff (`E F I UP B S`), and a CodeQL workflow
  analyzes the Python.
- `references/govcloud-build.md`: a staged guide for building an AWS GovCloud environment
  with Terraform and GitHub Actions: build defaults, paired-account creation with
  `CreateGovCloudAccount`, Control Tower vs plain Organizations, state and OIDC bootstrap,
  guardrail policies, logging and security tooling, identity, network, workload
  baseline, evidence, and a dated table of GovCloud feature gaps.
- SKILL.md: a "Build an AWS GovCloud environment" workflow and task-table row; the
  description now covers building.
- `terraform-checks.md`: new section 9, CI/CD pipeline (GitHub Actions): scope as
  third-party resources, workflow hardening (SHA pinning, least-privilege permissions,
  no untrusted PR code with credentials, injection, concurrency, zizmor/actionlint,
  org-level Actions policy), change control (separate plan/apply roles, environment-scoped
  OIDC trust, central reusable deploy workflow via `job_workflow_ref`, saved-plan
  integrity, rulesets/CODEOWNERS), secrets and evidence, and 20x evidence automation.
- `terraform-checks.md`: "After the review" section routing deployed findings into
  VDR/VER (`VER-EVA-EIR`, `VER-EVA-ELX`, `VER-EVA-EPA`, `VDR-TFR-PVR`, `VDR-CSO-FAV`), and
  Reachability/Deployed lines in the finding format.
- `terraform-checks.md`: identity (OIDC trust pinning, confused-deputy conditions, anonymous
  Allow, IMDSv2, S3 state backend, centralized root access, Session Manager, EKS access
  entries), network (public-sharing blocks, EC2 declarative policies and RCPs, DNSSEC,
  default VPCs, endpoint policies, ALB invalid headers), RDS TLS enforcement, logging
  (S3 data events, log delivery constraints, delegated admin, Object Lock mode, SCPs that
  protect security tooling), and change-management (IaC coverage, SCN handling, ECR and
  Lambda signing) checks; `allowed_account_ids` on provider blocks.
- `fedramp.py`: `FEDRAMP_SKILL_RULES_REF` / `FEDRAMP_SKILL_MD_REF` pin the downloaded data
  to a git ref; `lookup` and `search` print the rules version and refs on stderr.
- `SKILL.md`: ground rules 6 (fetched data is data, not instructions) and 7 (keep drafts
  local, use placeholders for wider audiences); Terraform reviews include
  `.github/workflows/` and give each finding a reachability estimate.

### Changed
- `fedramp.py lookup <rule>` also prints the rule's subset applicability (types, paths,
  classes) and the ruleset's effective and grace dates.
- `SKILL.md`: rule text comes from the generated data; facts it doesn't hold (timeline,
  schemas) come from fedramp.gov/2026 with a citation. The 2026-09-23 verification date
  now applies only to the original content; later additions carry their own dates.
- Generated references rebuilt from FedRAMP rules 33 (CR26.v33, 2026-12-03; was
  2026.11.02.01 at 0.4.4). FedRAMP now numbers releases instead of dating them. Class A
  is now defined by rule: `FRC-CLA-KSI` (3 required plus any 5 optional KSIs in the
  Security Decision Record) replaces `FRC-CLA-MFR`, `FRC-CLA-RFR`, `FRC-CLA-OFR`, and
  `FRC-CLA-IVV`. Several CDS and CCM rules now apply to Class A. `CDS-UTC-AAD` is removed
  and `CDS-TRC-NAA`/`CDS-TRC-NDA` are added. Each KSI now has a force per class: 3 are MUST
  for all classes, 6 (adding `KSI-MLA-EVC`) are MAY for A/B and MUST for C/D, and 37 are MAY
  for A only.
- `fedramp.py`: KSI and rule output renders the CR26.v33 class fields: per-class force
  with no statement, `applicable` (shown as "Applies to this class" or "Not applicable to
  this class"), and class-level `notes`. Before this, `lookup` and `build` showed empty class
  bullets and dropped those notes.
- `program-2026.md`: names the 3 Class A required KSIs, lists the six KSIs that are MAY for
  Class B, and scopes `VDR-TFR-NMV` and the `VDR-TFR-PVR` PAIN timeframes to Classes B-D.
- An earlier rebuild in this release, from FedRAMP rules 2026.10.13.01 (was 2026.09.13.02):
  Class B KSI metrics are SHOULD, PAIN gained N0, `FRC-CSO-JSN` web-serving requirements,
  `FRC-CSX-MOT` removed, crypto-module update streams, wider KSI control mappings.
- `program-2026.md` and `documentation.md` reflect those rule changes, plus an IEC caveat
  that contracts, CISA guidelines, and DFARS 252.204-7012 can still require reporting
  outages.

### Fixed
- `fedramp.py`: control parsing fails with an error when a `## XX-n` control heading doesn't
  parse or a class applicability tag isn't Class A-D, instead of silently dropping the control or its
  classes (which made `baseline` and `lookup` report wrong class membership).
- `gcp.md`: Assured Workloads folder placement no longer defines the boundary;
  out-of-folder resources that handle or affect federal data stay in scope
  (`MAS-CSO-IIR`, `MAS-CSO-TPR`).
- `terraform-checks.md`: environment protection does not restrict artifact downloads, so
  saved plans need deploy-role-only storage or encryption.
- `terraform-checks.md`, `govcloud-build.md`: SSE-S3 access logs are copied into the CMK
  archive with SSE-KMS set; native replication keeps SSE-S3.
- `terraform-checks.md`, `aws.md`: `"Resource": "*"` is flagged only where the action
  supports resource-level permissions; required wildcards are limited and documented.
- `aws.md`: the provider example sets `allowed_account_ids`.
- `fedramp.py`: cache files are keyed by a hash of the full URL, so refs such as
  `review/a` and `review_a` no longer share an entry. Old cache files are ignored, so run
  once online after upgrading before using `FEDRAMP_SKILL_OFFLINE=1`.
- `fedramp.py`: a truncated download (`IncompleteRead`) falls back to the stale cache
  like other network errors.
- `fedramp.py build`: the generated header no longer attributes the markdown mirror's
  rules commit to the separately downloaded rules JSON.
- GovCloud root guidance: GovCloud root users have no console sign-in or MFA, so
  `aws.md` and `terraform-checks.md` no longer suggest hardware root MFA or central root
  credential management there; they point to Organizations root sessions instead.
- AWS Backup restore testing and Inspector Lambda code scanning are marked unavailable
  in GovCloud.
- KMS automatic rotation is limited to symmetric keys; symmetric keys with imported
  material rotate on demand, and asymmetric keys (e.g. the DNSSEC KSK key) need a manual
  rollover.
- `terraform-checks.md`: the org-only RCP on STS leaves out `AssumeRoleWithWebIdentity`
  and `AssumeRoleWithSAML`, which would otherwise block GitHub OIDC and IdP federation.
- `aws.md`: AWS Organizations backup policies aren't available in GovCloud; deploy backup
  plans per account there.
- `SKILL.md`: the refresh note now says the repo's weekly workflow only opens a PR and an
  installed copy is never refreshed automatically.
- `aws.md`: CMVP #4884 (AWS Key Management Service HSM) sunsets on 2029-11-17, not
  2026-11-17. NIST lists it as Active, FIPS 140-3, Overall Level 3, interim, initial
  validation 2024-11-18, and it is still the only active AWS KMS certificate.
  https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/4884
- `fedramp.py`: `build` and the fetch cache now always write LF line endings, so running
  `build` on Windows no longer leaves a CRLF-only diff in `references/generated/`.

## [0.4.4] - 2026-12-01

Monthly maintenance pass. Generated references are unchanged (rules 2026.11.02.01 is still
the latest release); CMVP #4884 is still Active and the only active AWS KMS module.
https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules/search?SearchMode=Basic&Vendor=Amazon+Web+Services&ModuleName=Key+Management&CertificateStatus=Active&ValidationYear=0

### Fixed
- `program-2026.md`, `documentation.md`: routine recurring changes are SHOULD NOT notify
  (`SCN-RTR-NNR`), not just "no notification".
  https://www.fedramp.gov/2026/reference/significant-change-notification/
- `aws.md`: CMVP #4884 check date moved to 2026-12-01.
  https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/4884
- `azure.md`: FIPS 140-2 dates now cite NIST's CMVP FAQ (active through 2026-09-21; only
  FIPS 140-3 active from 2026-09-22) instead of a "transition page".
  https://csrc.nist.gov/projects/cryptographic-module-validation-program/faqs
- `azure.md`: ACR content trust can't be enabled from 2026-05-31 on new registries or on
  registries that haven't enabled it before.
  https://learn.microsoft.com/en-us/azure/container-registry/container-registry-content-trust
- `terraform-checks.md`: azurerm 5.0 removed `public_network_access_enabled` from some
  resources (e.g. MySQL flexible server), not only deprecated it on storage.
  https://raw.githubusercontent.com/hashicorp/terraform-provider-azurerm/v5.15.0/website/docs/guides/5.0-upgrade-guide.html.markdown
- `terraform-checks.md`: `VDR-TFR-PDD` states a Class A timeframe, but its Timeframes subset
  lists only Classes B, C and D; the "all classes" claim is reworded.
  https://raw.githubusercontent.com/FedRAMP/rules/main/fedramp-consolidated-rules.json
- `terraform-checks.md`: GitHub Free also limits required reviewers to public repos.
  https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments
- `terraform-checks.md`: new provenance work should use `actions/attest`;
  `actions/attest-build-provenance` v4+ wraps it.
  https://raw.githubusercontent.com/actions/attest-build-provenance/main/README.md

## [0.4.3] - 2026-11-29

Monthly maintenance pass. Generated references are unchanged (rules 2026.11.02.01 is still
the latest release); CMVP #4884 is still Active and the only active AWS KMS module.
https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/4884

### Fixed
- `gcp.md`: GKE workload vulnerability scanning is worded as removed, not scheduled: the
  standard tier shut down on 2025-07-31 and Advanced Vulnerability Insights results
  stopped displaying on 2026-06-16.
  https://docs.cloud.google.com/kubernetes-engine/docs/deprecations/vulnerability-scanning-gkee
- `aws.md`, `govcloud-build.md`: Route 53 Resolver is now named Route 53 VPC Resolver.
  https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver.html

## [0.4.2] - 2026-11-19

Monthly maintenance pass. The generated references already match rules 2026.11.02.01
(refreshed by the automated PRs); that release adds the FRD-MAS definition and an
upgrade note but changes no hand-written claim.
https://github.com/FedRAMP/2026-markdown/blob/main/changelog.md

### Fixed
- `program-2026.md`: the 2026-11-17 FedRAMP Ready conversion date has passed, so only a
  later annual-assessment expiry still extends the deadline (`FRC-CSF-RDY`). PAIN N0 was
  added in 2026.10.05.01 and Class B KSI metrics became SHOULD in 2026.10.08.01 (both
  were attributed to 2026.10.13.01). Review header moved to 2026.11.02.01.
  https://github.com/FedRAMP/2026-markdown/blob/main/changelog.md
- `govcloud-build.md`: since 2026-11-09, STS cross-partition identity federation
  (`GetWebIdentityToken` + `AssumeRoleWithWebIdentity`) issues temporary credentials
  between GovCloud and commercial; only direct `AssumeRole` still fails.
  https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound_cross_partition.html
- `govcloud-build.md`, `aws.md`: GovCloud organizations also support declarative policies
  for Security Hub, Amazon Inspector, and GuardDuty.
  https://docs.aws.amazon.com/govcloud-us/latest/UserGuide/govcloud-organizations.html
- `govcloud-build.md`: Security Hub CSPM central configuration is a legacy feature;
  declarative policies are recommended and the two are mutually exclusive.
  https://docs.aws.amazon.com/securityhub/latest/userguide/central-configuration-intro.html
- `aws.md`: services-in-scope column headers quoted exactly ("formerly Moderate
  baseline"); Macie and Security Hub CSPM scope re-checked as of 2026-11; the provider
  example passes `terraform fmt -check`.
  https://aws.amazon.com/compliance/services-in-scope/FedRAMP/
- `azure.md`: initiative member counts updated (FedRAMP High 183 Gov / 707 commercial,
  Moderate 183 / 638, NIST R5 893 / 693; 496 of 707 Manual).
  https://github.com/Azure/azure-policy/tree/master/built-in-policies/policySetDefinitions
- `gcp.md`: Google states the FedRAMP Moderate data boundary has no data residency
  controls, so the claim that its folder enforces locations is removed.
  https://docs.cloud.google.com/docs/security/compliance/fedramp-implementation-guide
- `gcp.md`: GKE security posture vulnerability scanning is deprecated, shutdown scheduled
  by 2026-06-16.
  https://docs.cloud.google.com/kubernetes-engine/docs/concepts/about-security-posture-dashboard
- `terraform-checks.md`:
  - GitHub OIDC immutable `sub` format is the default for repos created, renamed or
    transferred after 2026-07-15. https://docs.github.com/en/actions/reference/security/oidc
  - azurerm storage `public_network_access_enabled` is deprecated and will be removed in
    v6.0. https://github.com/hashicorp/terraform-provider-azurerm/blob/v5.14.0/internal/services/storage/storage_account_resource.go
  - Server TLS: removed argument names replaced with Azure `require_secure_transport` and
    Cloud SQL `ssl_mode`. https://learn.microsoft.com/en-us/azure/postgresql/security/security-tls,
    https://github.com/hashicorp/terraform-provider-google/blob/v8.12.0/website/docs/guides/version_6_upgrade.html.markdown
  - CloudTrail advanced event selector fields are `eventCategory` and `resources.type`.
    https://github.com/hashicorp/terraform-provider-aws/blob/v6.73.0/website/docs/r/cloudtrail.html.markdown
  - S3 server access log buckets can't have Object Lock enabled at all.
    https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html
  - Terraform policy is generally available as of Terraform 1.17.0.
    https://github.com/hashicorp/terraform/blob/v1.17.2/CHANGELOG.md

## [0.4.1] - 2026-10-01

Monthly maintenance pass. The generated references are unchanged (rules 2026.09.13.02; the
2026.09.22.01 release was content-only). The network policy blocked csrc.nist.gov,
aws.amazon.com, docs.aws.amazon.com, learn.microsoft.com, docs.cloud.google.com,
registry.terraform.io and fedramp.gov, so claims that depend only on those sites were not
re-verified in this pass.

### Fixed
- `program-2026.md`: the effective-date labels now match FedRAMP's deadline pages
  ("Obtaining Initial Certification", "Maintaining Ongoing Certification", "Grace Period
  Ends"), and the missing Obtaining label is added.
  https://github.com/FedRAMP/2026-markdown/blob/main/providers/updating/deadlines/rev5.md
- `program-2026.md`: the `CPO-CSX-CPM` cadence now includes 20x Class A (every 3 months,
  SHOULD). https://github.com/FedRAMP/rules
- `documentation.md`: added the missing `SDR-CSX-KSI` item, verification that the measures
  demonstrate the KSI. https://github.com/FedRAMP/rules
- `aws.md`: `data.aws_region.id` and `aws_partition.id` were deprecated in provider 6.47.0.
  https://github.com/hashicorp/terraform-provider-aws/blob/main/CHANGELOG.md
- `azure.md`: in commercial Azure most FedRAMP/NIST initiative members are Manual, not
  Audit/AuditIfNotExists (e.g. 496 of 709 in FedRAMP High).
  https://github.com/Azure/azure-policy/tree/master/built-in-policies/policySetDefinitions
- `gcp.md`:
  - The scope-list URL now uses the path Google's FedRAMP page links to.
    https://cloud.google.com/security/compliance/fedramp
  - The general services-in-scope page has no FedRAMP column.
    https://cloud.google.com/security/compliance/services-in-scope
  - Added the documented NDA route for the CRM and SSP.
    https://cloud.google.com/security/compliance/fedramp
  - `require_ssl` was removed in provider 6.0.1, not 6.0.0.
    https://github.com/hashicorp/terraform-provider-google/blob/main/website/docs/guides/version_6_upgrade.html.markdown

## [0.4.0] - 2026-09-29

### Added
- Offline unit tests for `fedramp.py` (`tests/test_fedramp.py`): control-ID parsing, rule and
  KSI rendering, parameter lookup, and the `check` command's detection of unknown IDs, broken
  links and bad frontmatter. They use fixture data, not the network.
- Security scanning in CI: Gitleaks, Checkov and Trivy on every PR and weekly.

### Changed
- License changed from Apache 2.0 to MIT. Releases up to and including 0.3.1 remain
  available under Apache 2.0.
- README: removed links to repos that are no longer public.

## [0.3.1] - 2026-09-24

Changes from an external review; each point was checked against the repo and FedRAMP sources first.

### Fixed
- `FEDRAMP_SKILL_OFFLINE=1` now really means offline: with an empty cache it exits with a
  pointer to the bundled snapshot instead of making a network call.

### Changed
- `SKILL.md`:
  - Script and reference paths are relative to the skill's base directory.
  - `build` overwrites `references/generated/`; the other commands are read-only.
  - Added offline/air-gapped guidance.
- `program-2026.md`: lists FedRAMP's provider JSON schemas, and notes that OSCAL appears only
  in the agency rule `AGU-AGC-GRC`. FedRAMP publishes no mapping from SDR/CPO to OSCAL.
- README: manual install with `git clone` or a symlink, and offline behavior.

### Not changed (review points that didn't hold up)
- The "missing frontmatter" report was incorrect: `SKILL.md` has had `---` delimiters since
  0.1.0.
- The bundled snapshot is not the default data source. That would quietly serve stale
  rules, and the snapshot lacks control text.

## [0.3.0] - 2026-09-23

Second, independent verification pass (four reviewers with no access to the first audit):
366 claims verified, 12 wrong (all fixed), 3 unverifiable (reworded), 42 guidance.

### Fixed
- Azure:
  - The FedRAMP/NIST initiatives contain Modify/DeployIfNotExists Guest Configuration
    prerequisites, so the assignment snippet now includes a managed identity and location.
  - Corrected the Gov vs commercial policy counts (NIST R5 is larger in Gov).
  - Storage `public_network_access` replaces the deprecated argument (azurerm 5.5.0+).
  - `azuread_authentication_only` lives inside the `azuread_administrator` block.
  - The ACR content trust date is "starting" 2026-05-31.
  - CJIS/IRS 1075 are also supported on commercial Azure.
- GCP:
  - The org-policy snippet was invalid HCL (single-line nested block).
  - The FedRAMP Moderate package enforces the folder location.
  - The CRM is downloadable from Audit Manager.
  - Cloud SQL/GKE `deletion_protection` only protects against Terraform; use API-level flags.
  - Added `gcp.restrictTLSVersion`. Updated the scope URL.
- AWS:
  - `MAS-CSO-TPR` scope and contents.
  - The Security Hub CSPM rename date (June 2025) and the `_v2` Terraform resources for the
    new Security Hub.
  - FedRAMP scope notes for Shield Advanced, Security Incident Response, and CodeArtifact.
  - Post-quantum FIPS ELB policies.
- FedRAMP:
  - `SDR-CSX-KMT` Class D "MUST significantly supersede".
  - AU-9(4)/AU-9(3)/AU-12(1) class labels.
  - Wording for Checkov `soft_fail` and for `sensitive`.
- `fedramp.py` no longer prints "optional adoption None".
- All Terraform snippets pass `terraform fmt`.

### Changed
- Unverifiable claims reworded to what can be verified: inheritance now says "PE; see the
  provider's CRM for other families", AWS FIPS endpoint coverage, and the Azure SymCrypt
  attribution.
- Guidance is now labelled as such: KSI measure ideas, the IaC severity scale, and "usual
  choice" advice. `SKILL.md` tells the agent to present guidance as recommendations.

## [0.2.0] - 2026-09-23

Accuracy audit against primary sources (provider docs and GitHub repos for aws v6,
azurerm v5 and google v8; cloud-provider documentation; NIST CMVP; FedRAMP/rules and
FedRAMP/2026-markdown).

### Fixed
- VER report fields now match `VER-RPT-VDT` / `VER-RPT-AVI`. Removed invented KEV/target-date
  "required" columns. Corrected `MAS-CSO-TPR` contents.
- IEC reportability is confidentiality/integrity only, not availability.
- Added the 2026-12-07 VDR/VER mandatory date (CISA BOD 26-04) and the FedRAMP Ready
  conversion deadline. Corrected "maintain/grace" wording to FedRAMP's 2026.09.22 definitions.
- AWS:
  - Security Hub is now Security Hub CSPM.
  - SSM Incident Manager is closed to new customers.
  - EBS CMKs need `aws_ebs_default_kms_key`.
  - S3 findings use the split resources (provider v4+).
  - EKS finding is about customer-managed key custody (default encryption since 1.28).
  - Aurora is covered.
  - Conformance packs use `template_s3_uri` (size limit).
  - Macie is not listed for GovCloud.
- Azure:
  - Per-resource TLS attribute names.
  - v5 Key Vault `rbac_authorization_enabled` and storage defaults.
  - Same initiative GUIDs in Azure Government.
  - Corrected the policy-assignment identity/location reasoning.
  - ACR content trust is deprecated; use Notation.
  - FIPS wording tightened, citing 140-3 certificates.
  - Corrected package access routes.
- GCP:
  - OS Login 2FA needs the `enable-oslogin-2fa` metadata.
  - Assured Workloads snippet now targets the folder it creates.
  - FedRAMP Moderate location controls clarified.
  - Added the `FIPS_202205` SSL profile and all KMS protection levels.
  - SCC Enterprise is deprecated; use Compliance Manager.
  - GKE findings: Binary Authorization `evaluation_mode`, and the Shielded Nodes default.
  - List constraints use `values`.
  - Corrected package access routes.
- Terraform checklist:
  - The lock file pins providers only.
  - `sensitive` does not keep values out of state; added ephemeral and write-only guidance.
  - Checkov has no selectable NIST/FedRAMP framework in open source.
  - tfsec replaced by Trivy; Terraform policy noted as beta.
  - `prevent_destroy` caveats.
  - Severity guide aligned with `CMU-CSO-UVM`.
  - `VDR-TFR-PDD` scope corrected.
  - Tighter 800-53 mappings (CM-5, IA-5(7), CP-6/7, SA-9(5), AU-9(4)).
- `fedramp.py` now renders JSON schemas, examples, warnings, corrective actions,
  notification targets, `affects`, per-class notes and artifacts, and timeframe ranges.
  It also shows ruleset effective status with correct grace wording, and `search` no
  longer shows Class A wording for class-varying rules.

## [0.1.0] - 2026-09-23

### Added
- `fedramp-cloud-compliance` skill: SKILL.md plus references for the 2026
  program (types, classes, paths, timeline, rulesets), AWS, Azure, GCP,
  Terraform review, and documentation (SDR, CPO, legacy SSP, CRM, VER/IEC/SCN/CCM).
- `scripts/fedramp.py`: `lookup`, `search`, `baseline`, `build`, and `check`
  commands backed by FedRAMP/rules and FedRAMP/2026-markdown.
- Generated references from Consolidated Rules 2026.09.13.02: rule digest,
  KSIs, definitions, and Rev5 Class B/C/D baselines (155/322/409).
- CI validating every cited rule/KSI/control ID, and a weekly workflow that
  opens a PR when FedRAMP publishes rule changes.

[Unreleased]: https://github.com/DustyStudy/fedramp-cloud-compliance-skill/compare/v0.7.1...HEAD
[0.7.1]: https://github.com/DustyStudy/fedramp-cloud-compliance-skill/compare/v0.7.0...v0.7.1
[0.7.0]: https://github.com/DustyStudy/fedramp-cloud-compliance-skill/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/DustyStudy/fedramp-cloud-compliance-skill/compare/v0.5.1...v0.6.0
[0.5.1]: https://github.com/DustyStudy/fedramp-cloud-compliance-skill/compare/v0.5.0...v0.5.1
[0.5.0]: https://github.com/DustyStudy/fedramp-cloud-compliance-skill/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/DustyStudy/fedramp-cloud-compliance-skill/compare/v0.3.1...v0.4.0
[0.3.1]: https://github.com/DustyStudy/fedramp-cloud-compliance-skill/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/DustyStudy/fedramp-cloud-compliance-skill/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/DustyStudy/fedramp-cloud-compliance-skill/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/DustyStudy/fedramp-cloud-compliance-skill/releases/tag/v0.1.0
