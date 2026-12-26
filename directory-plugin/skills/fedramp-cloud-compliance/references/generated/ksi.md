# FedRAMP 20x Key Security Indicators (KSIs)

_Generated from FedRAMP Consolidated Rules **33** (last updated 2026-12-03, downloaded from FedRAMP/rules@main); control titles from the NIST SP 800-53 Rev5 catalog (usnistgov/oscal-content@v1.5.0)._
_Authoritative source: https://www.fedramp.gov/2026/ — verify anything load-bearing there._

KSIs apply to the 20x certification type. Each indicator lists its related SP 800-53 Rev5 controls.

## KSI-CED — Cybersecurity Education

### KSI-CED-RAT — Reviewing All Training
The effectiveness of relevant cybersecurity education and training is persistently reviewed, including at least general training for all employees, role-specific training for employees in high risk roles, training for development and engineering staff on secure software delivery, and training for staff involved with incident response or disaster recovery.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AT-2, AT-2(2), AT-2(3), AT-3, AT-3(5), AT-4, CM-11, CP-3, CP-3(1), IR-2, IR-2(1), IR-2(2), IR-2(3), IR-9(2), IR-9(4), PL-4, PL-4(1), PS-6, SR-11(1)

## KSI-CMT — Change Management

### KSI-CMT-LMC — Logging Changes
Modifications to the cloud service offering are logged and monitored.
- **All classes (MUST)**

Related controls: AU-2, CA-7(4), CM-3, CM-3(1), CM-3(2), CM-3(6), CM-4(2), CM-6, CM-8(3)

### KSI-CMT-RMV — Redeploying vs Modifying
Changes to machine-based information resources are executed through the redeployment of version controlled resources rather than direct modification wherever reasonable.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: CM-2, CM-3, CM-5, CM-6, CM-7, CM-8(1), SI-3

### KSI-CMT-RVP — Reviewing Change Procedures
The effectiveness of documented change management procedures is persistently reviewed.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: CM-3, CM-3(2), CM-3(4), CM-5, CM-7(1), CM-9

### KSI-CMT-VTD — Validating Throughout Deployment
Persistent testing and validation of changes throughout deployment is automated.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: CM-3, CM-3(2), CM-4(2), CM-6(2), IR-9(4), SI-2

## KSI-CNA — Cloud Native Architecture

### KSI-CNA-DFP — Defining Functionality and Privileges
The functionality and privileges for infrastructure and services are strictly defined.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: CM-2, CM-8(4), CP-10(4), IR-9(4), SI-3

### KSI-CNA-EIS — Enforcing Intended State
Automated services are used to persistently assess the security of all machine-based information resources and automatically enforce their intended operational state.
- **Class A (MAY):**
- **Class B (MAY):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: CA-2(1), CM-11, CM-6(2), CP-10(4), IR-9(4), SC-24, SC-7(18), SI-4(22), SI-7, SI-7(1), SI-7(5), SI-7(7)

### KSI-CNA-IBP — Implementing Best Practices
The use and configuration of third-party machine-based information resources is persistently compared against the original provider's best practices and guidance.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-17(3), CM-2, PL-10, SC-7(18)

### KSI-CNA-MAT — Minimizing Attack Surface
Machine-based information resources are persistently reviewed to ensure they have a minimal attack surface and that lateral movement is minimized if compromised.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-17(3), AC-18(1), AC-18(3), AC-20(1), CA-9, SC-10, SC-7(18), SC-7(3), SC-7(4), SC-7(5), SC-7(8), SC-8, SI-10, SI-11, SI-16

### KSI-CNA-OFA — Optimizing for Availability
Machine-based information resources are persistently reviewed to ensure they are appropriately optimized for high availability and rapid recovery.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: CP-2(5), SC-12(1)

### KSI-CNA-RNT — Restricting Network Traffic
Machine-based information resources are persistently reviewed to ensure they are appropriately configured to limit inbound and outbound network traffic.
- **All classes (MUST)**

Related controls: AC-17(3), CA-9, CM-7(1), SC-7(10), SC-7(18), SC-7(20), SC-7(21), SC-7(5), SI-10, SI-4(11), SI-4(18), SI-4(4), SI-8

### KSI-CNA-RVP — Reviewing Protections
The effectiveness of protection against denial of service attacks and other unwanted activity for machine-based information resources is persistently reviewed.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: IR-4(2), SC-5, SC-7(18), SI-8, SI-8(2)

### KSI-CNA-ULN — Using Logical Networking
Logical networking and related capabilities are used and persistently reviewed to enforce traffic flow controls.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-12, AC-17(3), AC-4(21), CA-9, CM-11, SC-10, SC-4, SC-7, SC-7(20), SC-7(21), SC-7(7), SC-8

## KSI-IAM — Identity and Access Management

### KSI-IAM-AAM — Automating Account Management
The lifecycle and privileges of all accounts, roles, and groups are securely managed using automation.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-2(13), AC-2(2), AC-2(3), AC-6(7), IA-12, IA-12(2), IA-12(3), IA-12(5), IA-4(4), IA-8(4)

### KSI-IAM-APM — Adopting Passwordless Methods
Secure passwordless methods are used for user authentication and authorization when feasible, otherwise strong passwords with phishing-resistant MFA is used.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-2, AC-3, IA-2, IA-2(1), IA-2(2), IA-2(6), IA-2(8), IA-5, IA-5(1), IA-5(2), IA-5(6), IA-5(8), IA-6, IA-8, IA-8(2), IA-8(4), SC-23

### KSI-IAM-ELP — Ensuring Least Privilege
Identity and access management measures are used and persistently reviewed to ensure each user or device can only access the resources they need.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-12, AC-14, AC-17, AC-17(1), AC-17(2), AC-17(3), AC-18(4), AC-2(11), AC-2(5), AC-2(6), AC-2(7), AC-2(9), AC-20, AC-20(1), AC-21, AC-3, AC-4, AC-6, AC-6(3), AC-6(8), AU-12(3), AU-6(7), CM-2(7), CM-5(1), CM-5(5), CM-7(2), CM-9, IA-11, IA-2, IA-3, IA-4, IA-4(4), IA-5(2), IA-5(6), IR-4(6), IR-9(4), PS-2, PS-3, PS-4, PS-5, PS-6, RA-5(5), SC-2, SC-20, SC-21, SC-22, SC-23, SC-3, SC-39, SC-4, SI-3, SI-4(19)

### KSI-IAM-JIT — Authorizing Just-in-Time
A least-privileged, role and attribute-based, and just-in-time security authorization model is used and persistently reviewed for all user and non-user accounts and services.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-17, AC-17(4), AC-2, AC-2(1), AC-2(11), AC-2(2), AC-2(3), AC-2(4), AC-2(6), AC-2(7), AC-20(1), AC-21, AC-3, AC-4, AC-5, AC-6, AC-6(1), AC-6(10), AC-6(2), AC-6(3), AC-6(5), AC-6(7), AC-6(8), AC-6(9), AC-7, AU-10, AU-12(3), AU-9(4), CA-3(6), CM-5, CM-5(1), CM-5(5), CM-7, CM-7(2), CM-7(5), CM-9, IA-4, IA-4(4), IA-7, IR-4(6), PS-2, PS-3, PS-4, PS-5, PS-6, PS-9, RA-5(5), SC-2, SC-23, SC-3, SC-39

### KSI-IAM-SNU — Securing Non-User Authentication
Appropriately secure authentication methods are used and persistently reviewed for non-user accounts and services.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-2, AC-2(2), AC-2(9), AC-4, AC-6(5), AU-10, IA-2(5), IA-3, IA-5(2), RA-5(5)

### KSI-IAM-SUS — Responding to Suspicious Activity
Accounts with privileged access are disabled or otherwise secured in response to suspicious activity.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-2, AC-2(1), AC-2(11), AC-2(12), AC-2(13), AC-2(3), AC-7, AU-6(5), CM-5(1), CM-6(2), IR-4(2), IR-4(6), PS-4, PS-8, SI-4, SI-4(1), SI-4(19), SI-4(20), SI-4(22), SI-4(4)

## KSI-INR — Incident Response

### KSI-INR-AAR — Generating After Action Reports
Incident after action reports are generated and lessons learned are persistently incorporated.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: IR-3, IR-4, IR-4(1), IR-5(1), IR-8, IR-9(3)

### KSI-INR-RIR — Reviewing Incident Response Procedures
The effectiveness of documented incident response procedures is persistently reviewed.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: IR-4, IR-4(1), IR-4(11), IR-6, IR-6(1), IR-6(3), IR-7, IR-7(1), IR-8, IR-8(1), IR-9(3), SI-4(5)

### KSI-INR-RPI — Reviewing Past Incidents
Past incidents are persistently reviewed for patterns or vulnerabilities that were not previously apparent or identified.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: IR-3, IR-4, IR-4(1), IR-4(11), IR-4(4), IR-5, IR-5(1), IR-8, RA-5(8)

## KSI-MLA — Monitoring, Logging, and Auditing

### KSI-MLA-ALA — Authorizing Log Access
A least-privileged, role and attribute-based, and just-in-time access authorization model is used and persistently reviewed for access to log data based on organizationally defined data sensitivity.
- **Class A (MAY):**
- **Class B (MAY):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AU-12(3), AU-6(7), SI-11

### KSI-MLA-EVC — Evaluating Configurations
The configuration of machine-based information resources, especially infrastructure as code, is persistently evaluated and tested.
- **Class A (MAY):**
- **Class B (MAY):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-19, CA-7, CM-2, CM-6, CM-6(1), RA-3, SI-7(7)

### KSI-MLA-LET — Logging Event Types
A list of information resources and event types that will be logged, monitored, and audited is maintained and persistently reviewed to ensure these activities occur.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-17(1), AC-2(4), AC-20(1), AC-6(9), AU-10, AU-12, AU-2, AU-7, AU-7(1), CM-5(1), IR-9(4), SI-4(19), SI-4(20), SI-4(4), SI-4(5), SI-7(7)

### KSI-MLA-OSM — Operating SIEM Capability
A Security Information and Event Management (SIEM) or similar system(s) is used and persistently reviewed for centralized, tamper-resistant logging of events, activities, and changes.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-17(1), AC-20(1), AU-11, AU-12(1), AU-2, AU-3, AU-3(1), AU-4, AU-5, AU-5(1), AU-6(1), AU-6(3), AU-6(4), AU-6(5), AU-7, AU-7(1), AU-8, AU-9, IR-4(1), SI-4(16), SI-4(2), SI-4(4)

### KSI-MLA-RVL — Reviewing Logs
Logs are persistently reviewed and audited.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-2(4), AC-6(9), AU-2, AU-6, AU-6(1), AU-7, RA-5(8), SI-4, SI-4(19), SI-4(4)

## KSI-PIY — Policy and Inventory

### KSI-PIY-GIV — Generating Inventories
Authoritative sources are used to automatically generate real-time inventories of all information resources when needed.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: CM-12, CM-12(1), CM-2(2), CM-7(5), CM-8, CM-8(1), CM-8(2), CM-8(4), CP-2(8)

### KSI-PIY-RES — Reviewing Executive Support
Executive support for achieving the provider's security goals is persistently reviewed and demonstrated.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

### KSI-PIY-RIS — Reviewing Investments in Security
The effectiveness of the provider's investments in achieving security goals is persistently reviewed.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-5, CA-2, CA-2(2), CP-2(1), CP-4(1), IR-3(2), IR-4(11), PM-3, SA-2, SA-3, SR-2(1)

### KSI-PIY-RSD — Reviewing Security in the SDLC
The effectiveness of building security and privacy considerations into the Software Development Lifecycle and aligning with CISA Secure By Design principles is persistently reviewed.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-5, AU-3(3), CM-3(4), IA-5(7), PL-8, PM-7, RA-9, SA-3, SA-8, SC-18, SC-4, SI-10, SI-11, SI-16

### KSI-PIY-RVD — Reviewing Vulnerability Disclosures
The effectiveness of the provider's vulnerability disclosure program is persistently reviewed.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: RA-5(11)

## KSI-RPL — Recovery Planning

### KSI-RPL-ABO — Aligning Backups with Objectives
The alignment of machine-based information resource backups with defined recovery objectives is persistently reviewed.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: CM-2(3), CP-6, CP-9, CP-10, CP-10(2)

### KSI-RPL-ARP — Aligning Recovery Plan
The alignment of recovery plans with defined recovery objectives is persistently reviewed.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: CP-2, CP-2(1), CP-2(3), CP-4(1), CP-6, CP-6(1), CP-6(3), CP-7, CP-7(1), CP-7(2), CP-7(3), CP-8, CP-8(1), CP-8(2), CP-10, CP-10(2)

### KSI-RPL-RRO — Reviewing Recovery Objectives
The desired Recovery Time Objectives (RTO) and Recovery Point Objectives (RPO) are defined and persistently reviewed for alignment with the provider's business needs and capabilities.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: CP-2(3), CP-10

### KSI-RPL-TRC — Testing Recovery Capabilities
The capability to recover from incidents and contingencies aligned with defined recovery objectives is persistently tested.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: CP-10, CP-2(1), CP-2(3), CP-4, CP-4(1), CP-6, CP-6(1), CP-9(1), IR-3, IR-3(2), IR-9(3), SC-12(1)

## KSI-SCR — Supply Chain Risk

### KSI-SCR-MIT — Mitigating Supply Chain Risk
Potential supply chain risks are persistently identified, reviewed, and mitigated.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-19, AC-20, CA-7(4), RA-3, RA-3(1), SA-10, SA-11, SA-11(1), SA-11(2), SA-15, SA-15(3), SA-16, SA-17, SA-21, SA-22, SA-4, SA-4(1), SA-4(2), SA-4(5), SA-4(9), SA-9, SA-9(1), SA-9(2), SA-9(5), SC-18, SI-7(1), SI-7(15), SR-2, SR-3, SR-5, SR-6

### KSI-SCR-MON — Monitoring Supply Chain Risk
Third party software information resources are automatically monitored for upstream vulnerabilities using mechanisms that may include contractual notification requirements or active monitoring services.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-19, AC-20, CA-2(3), CA-3, IR-6(3), PS-7, RA-3, RA-5, SA-9, SI-5, SR-3, SR-5, SR-6, SR-8

## KSI-SVC — Service Configuration

### KSI-SVC-ACM — Automating Configuration Management
The configuration of machine-based information resources is managed using automation and persistently reviewed for drift.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-2(4), AC-6(8), CM-2, CM-2(2), CM-2(3), CM-6, CM-7(1), PL-10, PL-9, SA-5, SC-45, SC-45(1), SC-7(18), SI-5, SR-10

### KSI-SVC-ASM — Automating Secret Management
Management, protection, and regular rotation of digital keys, certificates, and other secrets is automated and persistently reviewed.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-17(2), IA-5(2), IA-5(6), SC-12, SC-12(1), SC-17

### KSI-SVC-EIS — Evaluating and Improving Security
Information resources are persistently evaluated for opportunities to improve security and those improvements are persistently made.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: CA-7(4), CM-12(1), CM-5(5), CM-7(1), IR-9(4), PL-8, RA-3, SC-39, SC-7, SI-2(2), SI-4, SR-10

### KSI-SVC-PRR — Preventing Residual Risk
Plans, procedures, and the state of information resources are persistently reviewed after making changes to limit and remove unwanted residual elements that would likely negatively affect the confidentiality, integrity, or availability of federal customer data.
- **Class A (MAY):**
- **Class B (MAY):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-19, IR-9(4), SC-12(1), SC-4, SC-7(18)

### KSI-SVC-RUD — Removing Unwanted Data
Unwanted federal customer data is removed promptly when requested by an agency in alignment with customer agreements, including from backups if appropriate; this typically applies when a customer spills information or when a customer seeks to remove information from a service due to a change in usage.
- **Class A (MAY):**
- **Class B (MAY):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: IR-9, SI-12(3), SI-18(4), SI-8, SI-8(2)

### KSI-SVC-SIN — Securing Information
Information is encrypted or otherwise secured from unwanted access or modification.
- **All classes (MUST)**

Related controls: AC-11, AC-11(1), AC-17(2), AC-19(5), AC-21, CP-9(8), IR-9(4), SC-13, SC-20, SC-21, SC-22, SC-23, SC-28, SC-28(1), SC-4, SC-7(18), SC-8, SC-8(1), SI-4(18)

### KSI-SVC-VCM — Validating Communications
The authenticity and integrity of communications between machine-based information resources is persistently validated using automation.
- **Class A (MAY):**
- **Class B (MAY):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-10, AC-17(4), AC-18, AC-19, SC-23, SI-4(22), SI-7(1)

### KSI-SVC-VRI — Validating Resource Integrity
Use cryptographic methods to validate the integrity of machine-based information resources.
- **Class A (MAY):**
- **Class B (MUST):**
- **Class C (MUST):**
- **Class D (MUST):**

Related controls: AC-17(4), AC-18, AC-19, AU-9(3), CM-14, CM-2(2), CM-8(3), SC-13, SC-23, SI-7, SI-7(1), SI-7(15), SR-10, SR-11
