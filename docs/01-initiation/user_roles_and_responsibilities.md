# User Roles and Responsibilities

| Item | Detail |
|---|---|
| Project | AI-Assisted Insurance Claims Investigation & Assessment System |
| Document | `user_roles_and_responsibilities.md` — Stage 2 deliverable |
| Version | 1.0 — Draft for Client Review |
| Date | 2026-12-08 |
| Lead | Business Analyst |
| Related | `stakeholder_analysis.md`, `business_rules.md`, `SRS.md` §3 |

Tags: **[C]** confirmed · **[A]** assumption · **[R]** recommendation · **[Q]** open question.

> The Proposal names five primary users but does not describe what each does. The division of duties below is the team's working assumption, based on common TPA practice. **It must be validated by the Client (OQ-06, OQ-07) before design.**

---

## 0. Role Phasing (decided 2026-12-10 — `decision_log.md` DEC-07)

| Wave | Roles | Focus |
|---|---|---|
| Wave 1 | R-CPE, R-CA, R-MR | Handle documents, verify them and identify gaps, then produce the Claim Assessment Note with AI in the loop |
| Wave 1 — primary AI role | **R-CIO** | Investigate referred claims and write the Investigation Report. This role makes the heaviest use of AI, because findings and documents are already up to date in the case |
| Wave 1 — oversight | **R-SCM** | Assigns and refers cases, reviews, returns and approves reports, approves manager waivers, closes and reopens cases (DEC-10) |
| Deferred | R-ADM, R-AUD | Administration and audit roles, to be revisited. Until then, the actor for administration (FR-049, FR-054) is unconfirmed |

The System has role-based workflows together with role-based access control. Duties within wave 1 are still to be confirmed through the SME process study.

## 1. Role Summary

| Role ID | Role | Source | One-line description |
|---|---|---|---|
| R-CPE | Claims Processing Executive | [C] role; duties [A] | Opens the case, uploads documents, checks they are complete and correctly identified |
| R-CA | Claims Assessor | [C] role; duties [A] | Examines the claim, resolves findings, reviews policy conditions, writes the Claim Assessment Note |
| R-MR | Medical Reviewer | [C] role; duties [A] | Examines medical information and medical findings, records medical observations |
| R-CIO | Claims Investigation Officer | [C] role; duties [A] | Investigates referred claims and writes the Investigation Report |
| R-SCM | Senior Claims Manager | [C] role; duties [A] | Assigns work, reviews and signs off reports, monitors progress |
| R-ADM | System Administrator | [R] — PC-03 | Manages users, roles, templates, checklists and the reference library |
| R-AUD | Auditor (read-only) | [R] — PC-03 | Views cases and the audit trail; changes nothing |

## 2. Role Profiles

### 2.1 Claims Processing Executive (R-CPE)

| Aspect | Detail |
|---|---|
| Responsibilities | Register the claim in the System; upload the documents received; confirm document types; follow up on missing documents |
| Goals | Get a complete, correctly labelled document set to the assessor quickly |
| Activities in the System | Create case; upload and add documents; correct document classification; review the completeness checklist; raise information requests (if PC-01 is approved) |
| System access | Create and edit cases assigned to them; view documents; no access to report approval or administration |
| Expected outputs | A case with classified documents and a completeness result |

### 2.2 Claims Assessor (R-CA)

| Aspect | Detail |
|---|---|
| Responsibilities | Understand the medical and financial facts of the claim; verify applicable policy conditions; identify and resolve inconsistencies; prepare the Claim Assessment Note |
| Goals | An accurate, well-supported assessment note with minimal re-reading of documents |
| Activities in the System | Review the consolidated claim summary; confirm or correct extracted values; disposition findings; record clause determinations; add manual findings; generate and edit the Claim Assessment Note; submit for review; respond to reviewer comments |
| System access | Full working access to assigned cases; cannot approve own report |
| Expected outputs | Claim Assessment Note (draft, then submitted) |

### 2.3 Medical Reviewer (R-MR)

| Aspect | Detail |
|---|---|
| Responsibilities | Review diagnosis, treatment, investigations and medical consistency; give a medical opinion to the assessor or investigator |
| Goals | See all medical facts with their sources; record a medical view once |
| Activities in the System | Review medical sections of the summary; disposition medical findings; add medical observations |
| System access | Assigned cases; edit medical findings and observations; whether they approve anything is [Q] (OQ-07) |
| Expected outputs | Medical observations included in the report |

### 2.4 Claims Investigation Officer (R-CIO)

| Aspect | Detail |
|---|---|
| Responsibilities | Investigate claims referred for investigation; gather and assess evidence; prepare the Investigation Report |
| Goals | Organised evidence, a clear list of discrepancies, a report draft to refine |
| Activities in the System | Review case information and findings; add documents and evidence gathered; add manual findings; generate and edit the Investigation Report; submit for review |
| System access | Cases referred to them; cannot approve own report |
| Expected outputs | Investigation Report (draft, then submitted) |

Whether investigation involves field work, and how field evidence is captured, is [Q] (OQ-09).

### 2.5 Senior Claims Manager (R-SCM)

| Aspect | Detail |
|---|---|
| Responsibilities | Allocate work; review reports; return them for correction or sign them off; oversee quality and throughput |
| Goals | Reports that are consistent and need fewer corrections; visibility of the pipeline |
| Activities in the System | Assign and reassign cases; refer cases for investigation; review reports and evidence; comment and return; approve; reopen cases; view operational metrics |
| System access | All cases in their team or unit; approval rights; no user administration |
| Expected outputs | Approved reports; review comments |

### 2.6 System Administrator (R-ADM) [R]

| Aspect | Detail |
|---|---|
| Responsibilities | Maintain user accounts and roles; maintain checklists, report templates, extraction field lists, the check catalogue, and the policy and guideline library |
| Goals | Keep the System configured without vendor involvement |
| System access | Administration functions. Access to claim content should be withheld unless the Client decides otherwise [R] — OQ-39 |
| Expected outputs | Current configuration; user access records |

Whether the policy and guideline library is maintained by the administrator or by a claims or policy specialist is [Q] (OQ-23).

### 2.7 Auditor (R-AUD) [R]

| Aspect | Detail |
|---|---|
| Responsibilities | Examine case history and audit records for compliance or quality review |
| System access | Read-only access to cases, reports and audit logs |
| Expected outputs | None produced in the System, other than exported audit records |

## 3. Permission Matrix (proposed) [A]

Y = permitted · A = permitted on assigned cases only · T = permitted on cases in own team · – = not permitted

| Function | CPE | CA | MR | CIO | SCM | ADM | AUD |
|---|---|---|---|---|---|---|---|
| Create claim case | Y | Y | – | – | Y | – | – |
| Upload / add documents | A | A | – | A | T | – | – |
| Correct document classification | A | A | – | A | T | – | – |
| View documents and summary | A | A | A | A | T | – | Y (read) |
| Confirm / correct extracted values | A | A | A | A | T | – | – |
| Waive checklist item | – | A | – | A | T | – | – |
| Disposition findings | – | A | A (medical) | A | T | – | – |
| Add manual finding | – | A | A | A | T | – | – |
| Record policy clause determination | – | A | – | A | T | – | – |
| Create information request | A | A | A | A | T | – | – |
| Generate / edit Claim Assessment Note | – | A | – | – | – | – | – |
| Generate / edit Investigation Report | – | – | – | A | – | – | – |
| Submit report for review | – | A | – | A | – | – | – |
| Comment on / return report | – | – | A (medical comment) | – | T | – | – |
| Approve report | – | – | – | – | T | – | – |
| Export approved report | – | A | – | A | T | – | Y |
| Assign / reassign / refer case | – | – | – | – | T | – | – |
| Close / reopen case | – | – | – | – | T | – | – |
| View operational metrics | – | – | – | – | T | – | Y |
| Manage users and roles | – | – | – | – | – | Y | – |
| Manage configuration and library | – | – | – | – | – | Y | – |
| View audit log | – | – | – | – | T | Y (admin actions) | Y |

## 4. Segregation of Duties

| Rule | Reference |
|---|---|
| The author of a report cannot approve it | BR-004 |
| Only roles with approval authority can approve a report | BR-005 |
| Users see only cases assigned to them or within their team | BR-014 |
| No role, and no part of the System, records a claim decision in the System | BR-001 |

## 5. Points Requiring Client Confirmation

| Ref | Point |
|---|---|
| OQ-06 | Actual duties of each role and the hand-offs between them |
| OQ-07 | Who has authority to approve each report type; whether the Medical Reviewer signs off separately |
| OQ-09 | What triggers referral to an Investigation Officer; whether investigation includes field work |
| OQ-39 | Whether case visibility must be segregated by team, insurer or region |
| OQ-40 | Number of users per role |
| PC-03 | Acceptance of the Administrator and Auditor roles |
| — | Whether one person can hold more than one role, and whether Processing Executive and Assessor are in practice the same people |
