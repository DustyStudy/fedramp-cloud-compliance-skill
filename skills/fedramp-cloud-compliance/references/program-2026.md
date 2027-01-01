# FedRAMP program orientation — Consolidated Rules for 2026 (CR26)

Hand-written summary, checked against FedRAMP Consolidated Rules **2026.09.13.02**
and the fedramp.gov/2026 site as of 2026-09-23. Rule changes through **2026.11.02.01** were
reviewed on 2026-11-19, and through **33** (CR26.v33, 2026-12-03) on 2026-12-05; 33 was still the
latest on 2027-01-01. Rule IDs are given so you can confirm any
detail with `python scripts/fedramp.py lookup <ID>`. The generated files in
`generated/` are digests built from FedRAMP's data, and this file is only a map to them.

## Vocabulary: old term → 2026 term

| Before CR26 | CR26 |
|---|---|
| FedRAMP Authorization / ATO / P-ATO | FedRAMP **Certification** (Rev5 or 20x *type*) |
| Low / Moderate / High baseline | Rev5 **Class B / C / D**. They loosely align, but FedRAMP says there is "not a direct correlation", because providers tailor and agencies categorize their own systems (FIPS 199/200) |
| FedRAMP Ready | Retired. No Ready submissions after 2026-07-28, so seek **20x Class A** instead. Existing Ready holders MUST convert by the later of their annual-assessment expiry or 2026-11-17 (`FRC-CSF-RDY`); 2026-11-17 has passed, so only a later annual-assessment expiry still extends the deadline. Ready status is removed entirely on 2027-12-31 |
| JAB P-ATO / agency ATO | **Program Certification** (by FedRAMP, no sponsor) vs **Agency Certification** (agency sponsor, Rev5 only) |
| System Security Plan (SSP) | **Certification Package Overview (CPO)** + **Security Decision Record (SDR)**, both human-readable **and** JSON (`CPO-CSO-OVR`, `SDR-CSO-FRR`) |
| Provider POA&M / monthly ConMon deliverables | **VDR/VER** vulnerability detection, evaluation, and reporting (`VER-TFR-MHR` monthly report) + **Ongoing Certification Report** every 3 months (`CCM-OCR-AVL`). Agencies keep POA&Ms only for *agency-owned* actions |
| Significant Change Request (SCR) | **Significant Change Notification (SCN)**: adaptive / transformative / routine recurring (`SCN-CSO-EVA`) |
| Continuous | **Persistently** (FRD-PER): repeated in cycles, status always known |
| 3PAO | FedRAMP **Recognized** independent assessment service (REC ruleset) |

## Certification types, classes, paths

| Type | Class | Program path | Agency path |
|---|---|---|---|
| 20x | A | Required | Unavailable |
| 20x | B | Required | Unavailable |
| 20x | C | Required | Unavailable |
| 20x | D | Coming in 2027 | Unavailable |
| Rev5 | A | Unavailable | Unavailable |
| Rev5 | B | Limited | Generally required |
| Rev5 | C | Limited | Generally required |
| Rev5 | D | Unavailable | Required |

- **Class A (20x only):** for existing commercial products. It requires a completed SOC 2
  Type II, GovRAMP, or FedRAMP Rev5 (including Ready) certification within the past 12
  months (`FRC-CLA-ASF`). Its Security Decision Record MUST address 3 required KSIs plus any
  5 optional KSIs the provider chooses (`FRC-CLA-KSI`, new in CR26.v33, which replaced the
  mandatory and recommended Class A rule subsets). The 3 required KSIs are the ones that are MUST
  for every class: `KSI-CMT-LMC`, `KSI-CNA-RNT`, and `KSI-SVC-SIN`. The other 43 are MAY for
  Class A. FedRAMP's guidance is
  that most new entrants should start here.
- **Classes B/C/D** add assurance, federal process maturity, automation, and cost. FedRAMP
  warns against going straight to C or D without an existing agency contract that
  requires it.
- **You can't hold both program types:** a provider must not seek both Rev5 and 20x
  Program Certification for the same offering (`FRC-CSO-POP`).
- **Rev5 Program Closeout** (checked 2027-01-01) is the only Program path left for Rev5. Each
  initiative has its own eligibility criteria and application deadline
  (https://www.fedramp.gov/20x/phase4/rev5/):
  - **Lost Sponsor (Cohort 2):** apply by 2027-03-26, after a pre-application that is open
    from 2026-12-15 to 2027-01-26.
  - **Ready Conversion (Cohort 2):** Class B or C, apply by 2027-03-26.
  - **Li-SaaS Conversion:** Class B or C, apply by 2027-04-26.
  - **Endgame Certification:** moves a late-stage agency-sponsored review to FedRAMP, for
    Class B, C, or D. Pre-application is 2027-03-01 to 2027-04-26; apply by 2027-05-26.

  Offerings approved for Lost Sponsor or Ready Conversion before November 2026 are in
  Cohort 1 and follow the most recent instructions they got from FedRAMP. The table above
  follows fedramp.gov/2026/providers/start/path, which lists the Rev5 Class D Program path
  as Unavailable and doesn't mention the Endgame exception.
- **Class vs agency use:**
  - A covers most non-sensitive uses.
  - B covers most Low and some Moderate/High objectives.
  - C covers most Low/Moderate and some High.
  - D covers most use cases (not classified).

### Mapping a user's "Moderate/High" ask
If a user says "we need FedRAMP Moderate", that usually means **Rev5 Class C** (control
baseline) or **20x Class C** (KSIs). Ask which type their agency customer expects. New
Rev5 applications stop on 2027-06-11, so new engagements should default to 20x unless an
agency sponsor requires Rev5.

## Timeline

| Date | Milestone |
|---|---|
| 2026-06-24 | CR26 official launch |
| 2026-07-04 | Optional early adoption begins |
| 2026-07-06 | Initial Implementation Marketplace listings open |
| 2026-07-28 | FedRAMP Ready becomes legacy (no new submissions) |
| 2026-08-03 | 20x Class A pipeline opens |
| 2026-08-31 | 20x Class B & C pipelines open |
| 2026-11-17 | Fixed conversion date for existing FedRAMP Ready holders (passed); the deadline is this or their annual-assessment expiry, whichever is later (`FRC-CSF-RDY`) |
| 2026-12-07 | VDR and VER mandatory ("Mandated by CISA BOD 26-04"); grace to 2027-03-07 |
| 2027-01-01 | CR26 mandatory for all stakeholders (per-ruleset dates vary; see below) |
| 2027-01-26 | Lost Sponsor (Cohort 2) pre-application window closes |
| 2027-03-26 | Last day to apply under Lost Sponsor and Ready Conversion (Cohort 2) |
| 2027-04-26 | Last day to apply under Li-SaaS Conversion; Endgame pre-application window closes |
| 2027-05-26 | Last day to apply under Endgame Certification |
| 2027-06-11 | No new Rev5 certification applications accepted |

Each ruleset has its own dates for 20x and for Rev5. They are listed at the top of every
ruleset section in `generated/rules.md`. FedRAMP's 2026.09.22 wording:

- **Obtaining Initial Certification:** a provider applying for initial certification after
  this date MUST adopt the ruleset, or certification is denied.
- **Maintaining Ongoing Certification:** existing providers SHOULD adopt the ruleset by this date,
  or a corrective action plan is required.
- **Grace Period Ends:** they MUST have adopted by then, or certification is revoked. For
  some rulesets the grace period is "the first FedRAMP independent assessment started
  after <date>".

Example: existing Rev5 providers SHOULD adopt SDR by 2027-08-01, and MUST adopt it by
their first independent assessment started after 2027-08-01. CMU's Rev5 grace period ends
2027-06-01. Always quote the ruleset-specific date.

## Rulesets at a glance (grep `generated/rules.md` for `## <CODE>`)

| Code | Ruleset | What engineers usually need from it |
|---|---|---|
| FRC | FedRAMP Certification | Package contents (`FRC-CSO-PKG`), JSON schema validity (`FRC-CSO-JSN`), Class A rules, applying, class changes |
| CPO | Certification Package Overview | Replaces the base SSP. Package maintenance cadence: 20x A every 3 months (SHOULD), B monthly / C every 2 weeks / D weekly; Rev5 B/C yearly, D every 6 months (`CPO-CSX-CPM`, `CPO-CSF-CPM`) |
| SDR | Security Decision Record | Per-rule explanation (all classes) + verification + validation + independent V&V (Classes B–D); 20x adds KSI measures and metrics |
| MAS | Minimum Assessment Scope | Boundary = every information resource likely to handle, or affect the CIA of, federal customer data (`MAS-CSO-IIR`); flows; third-party resources |
| CMU | Cryptographic Module Use | Document all modules (`CMU-CSO-CMD`). Validated (CMVP) modules: Class A/B MAY, C SHOULD, D MUST (`CMU-CSO-UVM`). Agency tenants SHOULD default to validated crypto (`CMU-CSO-CAT`) |
| SCG | Secure Configuration Guide | Customer-facing guide explaining the security impact of settings |
| VDR | Vulnerability Detection & Response | Mandatory 2026-12-07 (CISA BOD 26-04). Machine V&V cadence: 20x A monthly (SHOULD), B every 7 days, C every 3 days (MUST) (`VDR-TFR-MVX`); Rev5 monthly (B SHOULD, C/D MUST) (`VDR-TFR-MVF`). Non-machine resources every 3 months for B/C/D (`VDR-TFR-NMV`, MUST; not applicable to Class A). Mitigation timeframes by PAIN × internet-reachability × exploitability for B/C/D; Class A SHOULD mitigate within "appropriate timeframes" (`VDR-TFR-PVR`, SHOULD). KEVs per CISA due dates (`VDR-TFR-KEV`, SHOULD) |
| VER | Vulnerability Evaluation & Reporting | PAIN N0–N5 rating (`VER-EVA-EPA`; N0, added in 2026.10.05.01, means exploitation is extremely unlikely to have any adverse effect on agencies), assume automatable, monthly activity report (`VER-TFR-MHR`), accepted vulnerabilities |
| IEC | Incident Evaluation & Communication | Reportable = affects, or is likely to affect, the **confidentiality or integrity** of federal customer data (`IEC-CSO-EFR`). Availability-only events are not reportable incidents under this rule, but agency contracts, the CISA federal incident notification guidelines, and DFARS 252.204-7012 (for DoD) can still require reporting outages that IEC doesn't count. Default PAIN 5 unless rated (`IEC-CSO-DPR`). Initial/ongoing/final reports with PAIN-based deadlines. Initial report (`IEC-CSO-IIR`): A/B N1–N2 1 business day, N3–N5 6 h; C N1 1 business day, N2 24 h, N3–N5 1 h; D N1–N2 1 h, N3–N5 15 min |
| SCN | Significant Change Notification | Adaptive: notify within 10 business days after. Transformative: initial plans ≥30 business days before, final plans ≥10 business days before, then within 5 business days after finishing and 5 after verification. Routine recurring: SHOULD NOT notify (`SCN-RTR-NNR`) |
| CCM | Collaborative Continuous Monitoring | Ongoing Certification Report every 3 months. Quarterly review meeting (C/D MUST, B SHOULD) |
| IVV | Independent V&V | 20x: all KSIs assessed yearly (B–D). Rev5: all applicable controls over each 3-year cycle |
| CDS | Certification Data Sharing | Public info, trust centers, per-service materials, availability reporting |
| AFC | Addressing FedRAMP Communication | Security inbox, receiving email without disruption, completing required actions |
| MKT | Marketplace Listing | Listing first (`FRC-APP-MLF`), continuous progress |
| AGU / REC | Agency use / assessor recognition | Mostly agency- and assessor-facing |

## 20x Key Security Indicators (10 clusters)

CED (education) · CMT (change mgmt) · CNA (cloud-native architecture) · IAM · INR (incident
response) · MLA (monitoring/logging/auditing) · PIY (policy & inventory) · RPL (recovery
planning) · SCR (supply chain) · SVC (service configuration). There are 46 indicators in
total. Since CR26.v33 each KSI has a force per class. Three are MUST for every
class (`KSI-CMT-LMC`, `KSI-CNA-RNT`, `KSI-SVC-SIN`). Six are MAY for Classes A and B but MUST
for C and D: `KSI-CNA-EIS`, `KSI-MLA-ALA`, `KSI-MLA-EVC`, `KSI-SVC-PRR`, `KSI-SVC-RUD`, and
`KSI-SVC-VCM`. The remaining 37 are MAY for Class A and MUST for B, C, and D. The full text and related controls are in
`generated/ksi.md`.

KSIs are outcome statements. They are validated by assessing the provider's *measures*
(`SDR-CSX-KSI`), which should be automated and produce metrics wherever possible. `SDR-CSX-KMT`
sets the metric requirements by class:
- Class B SHOULD supply 30-day and up-to-1-year metric summaries (this was MUST before
  2026.10.08.01).
- Class C MUST supply those summaries plus all daily metric data, including the status of
  persistent validation, for up to a year.
- Class D MUST significantly supersede the lower classes, with specifics to be set in the
  20x Phase 4 pilot.

When mapping cloud features to KSIs, name the measure, how often it runs, and where its
output is stored.

## Machine-readable package

JSON Schemas for FedRAMP submissions are at https://github.com/FedRAMP/schemas.
`FRC-CSO-JSN` requires JSON that validates against the schema whenever a rule references
one. The provider-side schemas (as of 2026-09-24) are FedRAMP's own JSON formats:
- Certification Package Overview, Security Decision Record, Ongoing Certification Report
- Vulnerability Detail Report, Accepted Vulnerability Info, Historical VER Activity
- Incident Report, Significant Change Notifications
- Assessor and advisor information, plus common definitions

These are not OSCAL. In CR26, OSCAL appears only in `AGU-AGC-GRC`, which requires
*agency* GRC and inventory tools to produce and ingest OSCAL and JSON. FedRAMP publishes no
mapping from SDR/CPO to OSCAL, so don't invent one. Pre-2026 OSCAL SSP/SAP/SAR/POA&M tooling
targets the legacy process. Check the schemas repo before recommending OSCAL-based
generators.

## Authoritative sources

- Rules site: https://www.fedramp.gov/2026/ (changelog: /2026/changelog/)
- Structured rules: https://github.com/FedRAMP/rules (`fedramp-consolidated-rules.json`)
- Guide to the source data, for people and AI agents: https://www.fedramp.gov/2026/sources/
- Control text: NIST SP 800-53 Rev5 OSCAL catalog, https://github.com/usnistgov/oscal-content
- Schemas: https://github.com/FedRAMP/schemas
- Marketplace data: https://github.com/FedRAMP/marketplace-fedramp-gov-data
