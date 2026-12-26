# CI/CD pipeline review checklist for FedRAMP

Use this with [terraform-checks.md](terraform-checks.md), which has the finding format and
the severity guide, whenever a repo's pipeline deploys its infrastructure.

A workflow is live as soon as it is on the default branch and its role exists, even when the
infrastructure it deploys isn't. Fill in a pipeline finding's `Deployed` line for the
workflow, not the infrastructure. If a workflow that exposes credentials may be live, tell the
user to disable it first, then check the cloud audit log for past use of its role.

## CI/CD pipeline: GitHub Actions (CM-3, CM-5, AC-6, IA-5, SA-10, SR-3, SI-7; KSI-CMT-*, KSI-SCR-MIT)

The pipeline holds the credentials that change the boundary, so review `.github/workflows/`
with the same weight as the `.tf` files. Items marked _Guidance_ are organizational
standards, not FedRAMP rules.

**Scope**
- [ ] GitHub (the org, repos, Actions) and its runners are documented as third-party
      information resources when they can affect federal customer data (`MAS-CSO-TPR`):
      usage, configuration, justification, mitigations. Check GitHub's current FedRAMP
      status on the FedRAMP Marketplace rather than assuming it.
- [ ] _Guidance:_ for Class C/D, deploy jobs run on **controlled, ephemeral self-hosted
      runners** inside the boundary (one job per runner, e.g. Actions Runner Controller or
      CodeBuild-hosted runners), not GitHub-hosted runners. Never use self-hosted runners
      on public repos.
- [ ] _Guidance:_ FedRAMP repos live in a separate GitHub organization (or enterprise) with
      its own owners, SSO, and policies, apart from commercial work.

**Hardening**
- [ ] Third-party actions are pinned to a full 40-character commit SHA (with a `# vX.Y.Z`
      comment), kept current by Dependabot (`package-ecosystem: "github-actions"`).
      Enterprise/org policy "require actions to be pinned to a full-length commit SHA"
      where available.
- [ ] Dependabot (or Renovate) also covers Terraform (`package-ecosystem: "terraform"`)
      so providers and modules stay patched (SI-2, SR-3; KSI-SCR-MIT).
- [ ] Workflows are scanned in CI with `zizmor` (security: injection, `pull_request_target`,
      unpinned actions, excessive permissions) and `actionlint` (correctness), as
      required checks. They automate several workflow-level checks, but not trust
      policies, environment protections, org settings, or runner isolation.
- [ ] **Org-level Actions policy:** default `GITHUB_TOKEN` permissions read-only;
      "Allow GitHub Actions to create and approve pull requests" off (otherwise a workflow
      can satisfy its own required review); allowed actions limited to GitHub-owned,
      verified creators, and an explicit allow-list; fork PR workflows from outside
      collaborators need approval. Self-hosted runners have egress limited to an
      allow-list (GitHub, the cloud APIs/FIPS endpoints, package mirrors) (AC-6, CM-7,
      SC-7).
- [ ] Least-privilege `permissions:`: workflow default `contents: read` (or `{}`), and
      each job adds only what it needs. `id-token: write` only on jobs that use OIDC
      (cloud role assumption, artifact attestations).
- [ ] No `pull_request_target` or `workflow_run` job that checks out or runs PR code with
      secrets, write tokens, or cloud credentials.
- [ ] No script injection: `${{ github.event.* }}` / `${{ github.head_ref }}` and other
      untrusted values never appear inside `run:`; pass them through `env:` and quote
      them.
- [ ] **Untrusted PRs can't reach production.** `terraform plan` runs provider code and
      `external` data sources, and reads state. Plans for fork or unreviewed PRs use no
      production credentials, state, or privileged runner networks; a production plan
      runs only on trusted branches or after review.
- [ ] `concurrency:` groups serialize runs per state/environment
      (`group: terraform-${{ inputs.environment }}`), with `cancel-in-progress: false` for
      apply jobs, so two applies can't race and an apply is never killed midway.
- [ ] `terraform init -lockfile=readonly`, so CI can't silently change provider hashes.
- [ ] IaC scanners (Checkov, `trivy config`) and `terraform validate` are required status
      checks.
- [ ] GovCloud: OIDC provider and role ARNs are built from `data.aws_partition` (never
      `arn:aws:`), the job sets `AWS_USE_FIPS_ENDPOINT=true`, and the region is
      `us-gov-west-1` / `us-gov-east-1`.
- [ ] `role-session-name` includes the run ID (e.g. `gha-${{ github.run_id }}`) so
      CloudTrail entries trace back to a workflow run (AU-3).

**Change control**
- [ ] **Separate plan and change roles.** A read-only plan role (plus state-lock writes)
      that PR/branch jobs can assume, and an apply role whose trust `sub` is scoped to a
      GitHub **environment** (`repo:<org>/<repo>:environment:prod`). The environment has
      required reviewers, "Prevent self-review" on, admin bypass off, and deployment
      branch/tag restrictions. Required reviewers on private repos need GitHub
      Enterprise (on Free, Pro, and Team they're available only for public repos); check
      the plan (CM-3, CM-5, AC-5).
      The plan role is not harmless just because it is read-only:
      - `terraform plan` on PR code runs code the PR author controls (`external` data
        sources, provider and module sources), with the plan role's credentials.
      - State read access exposes every secret stored in state.

      So:
      - Pin the plan role's trust to same-repo `pull_request` events or a protected
        environment; never fork PRs or `pull_request_target`.
      - Scope it to that stack's state only (its state key and lock file).
      - Keep plaintext secrets out of state (pass secret ARNs, not values).
      - Enforce the provider allowlist, a committed `.terraform.lock.hcl` and pinned
        module sources before `plan` runs (CM-7, SA-10, SC-28).
- [ ] **Deploys run only through a central reusable workflow.** The org customizes the
      OIDC `sub` claim template (GitHub REST API: OIDC subject claim customization) to
      include `repo`, `context`, and `job_workflow_ref`, and each repo opts in
      (`use_default: false`); the org template doesn't apply until it does. Customizing
      replaces the default subject format, so the trust must match the complete new
      `sub`, keeping the repo and environment parts, with `job_workflow_ref` pinned to
      `<org>/<platform-repo>/.github/workflows/deploy.yml@refs/heads/main` (or a tag). A
      repo can't then write its own job that assumes the role. Keep the platform repo's
      own rules strict, since anyone allowed to call the workflow can use it
      (CM-3, CM-5, AC-6).
- [ ] The apply role can't widen its own access: no unbounded `iam:PassRole`, no rights
      to edit its own trust or policies, or to remove permission boundaries and SCPs
      (AC-6, CM-5).
- [ ] **What was reviewed is what runs.** Apply uses the saved plan file (`terraform apply
      tfplan`) produced from the approved commit, not a fresh plan. Bind it to the commit
      SHA, workflow run, and target state, and check its digest before applying. Never
      run `apply` on `pull_request` events (CM-3, CM-4, SI-7).
- [ ] Branch rulesets on the default branch: PR required, approvals, CODEOWNERS review
      (CODEOWNERS covers `*.tf`, `.github/workflows/`, and `CODEOWNERS` itself), status
      checks required, no force pushes or deletions, bypass limited and logged.
- [ ] _Guidance:_ signed commits required by ruleset. This strengthens SI-7 integrity
      evidence; it doesn't by itself meet CM-14 (Class D), which is about verifying signed
      software and firmware components before installation (e.g. image signature
      verification).

**Secrets and evidence**
- [ ] No stored cloud keys: no `AWS_ACCESS_KEY_ID`/`AWS_SECRET_ACCESS_KEY`, Azure client
      secrets, or GCP key JSON in repo, environment, or org secrets; OIDC only
      (IA-5, KSI-IAM-SNU).
- [ ] Secret scanning with push protection is on for every repo.
- [ ] Saved plan artifacts contain cleartext sensitive values. Anyone with read access to
      the repo can download Actions artifacts; environment protection rules do not limit
      downloads. Keep plans in storage only the deploy roles can read, or encrypt them
      before upload with a key only the apply job can use, and set a short
      `retention-days` (SC-28).
- [ ] Plan output posted to PRs or job summaries (tfcmt, Atlantis, custom scripts) is a
      summary or redacted, because anyone with repo read access sees it. `sensitive`
      only masks marked values; data sources and some attributes can still print secrets
      (SC-28, AC-3).
- [ ] The GitHub audit log is streamed to the SIEM (enterprise audit log streaming) and
      retained per AU-11 (AU-2, AU-6; KSI-MLA-OSM).
- [ ] _Guidance:_ build provenance attestations (`actions/attest`; `actions/attest-build-provenance`
      v4+ is a wrapper on it) for
      images and artifacts deployed into the boundary, verified before deploy (SR-4,
      SI-7; KSI-SCR-MIT).

**Evidence automation (20x)**
- [ ] _Guidance:_ a scheduled workflow (e.g. nightly) produces the persistent,
      machine-generated evidence KSIs expect and writes it to an Object-Locked evidence
      bucket under dated keys. Its OIDC role is read-only except `s3:PutObject` on the
      evidence prefix and the KMS permissions to encrypt (or a separate writer role):
      - AWS Config conformance pack compliance and Security Hub CSPM NIST 800-53 score
      - a `terraform plan -detailed-exitcode` drift result per workspace (`VDR-TFR-PDD`)
      - an inventory export (Config advanced query / Resource Explorer) compared with
        state (KSI-PIY-GIV)
      - IAM user/access-key counts, IMDSv1 count, public-resource count
      It feeds the historical metrics in the SDR (`SDR-CSX-KMT`): Class B SHOULD supply
      30-day and up-to-1-year summaries; Class C MUST also supply all daily metric data,
      including the status of persistent validation. Alert on a failed run: a
      broken evidence job is a failed detection (`VDR-CSO-FAV`).
