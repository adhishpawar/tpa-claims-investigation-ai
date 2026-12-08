# Business Requirements Document (BRD)

| Item | Detail |
|---|---|
| Project | AI-Assisted Insurance Claims Investigation & Assessment System |
| Document | `BRD.md` — Stage 3 deliverable |
| Version | 1.1 — Draft for Client Review |
| Date | 2026-12-10 |
| Prepared by | Business Analyst and Project Manager, with Client Representative role |
| Status | Internally reviewed; updated with project-owner decisions (`decision_log.md`); **not approved by the Client** |
| Related | `objective.md`, `SRS.md`, `requirements_traceability_matrix.md` |

Tags: **[C]** confirmed in source documents · **[D]** derived from a confirmed statement · **[A]** assumption · **[R]** recommendation · **[Q]** open question.

---

## 1. Executive Summary

The Client, a Third Party Administrator handling health insurance claims in India, wants to reduce the manual effort its claims assessment and investigation teams spend reading, correlating and documenting claim information.

The proposed System is a centralised workspace. For each claim it gathers the documents, presents the key medical, financial and policy information in one view linked to its sources, lists what is missing and what is inconsistent, presents the policy conditions that may apply, and prepares structured draft reports. Authorised employees review every finding and every report. The System does not approve, reject or repudiate claims.

This document sets out 13 business requirements serving 9 business objectives. Six items go beyond the approved Proposal and are recorded as proposed changes for the Client to approve or reject. Of 46 questions, the project owner has closed four (single client, BO-08, decision boundary, all health claims) and partly answered two (sponsor, roles); see `decision_log.md`. The remaining working assumptions are accepted as the project baseline but still need Client confirmation.

**The Client is asked to:** confirm the objectives and scope, decide the proposed changes (PC-01 to PC-06), and answer the blocking questions in `open_questions.md` §12.

## 2. Business Background

- The Client receives a large volume of health insurance claims from different insurance companies. [C]
- Each claim comes with many documents: policies, claim forms, hospital bills, discharge summaries, medical reports, prescriptions, investigation reports and other evidence. [C]
- Employees examine these manually, verify policy conditions, find gaps and inconsistencies, and write claim assessment notes and investigation reports. [C]
- Volume and complexity are rising. [C]

## 3. Problem Statement

Claims staff spend considerable time collecting, reviewing, correlating and documenting information. [C] The Proposal identifies eight challenges:

| ID | Challenge |
|---|---|
| CH-1 | Manual examination of multiple claim-related documents |
| CH-2 | Information distributed across medical, financial and policy documents |
| CH-3 | Repeated verification of information across documents |
| CH-4 | Time-consuming policy clause identification and verification |
| CH-5 | Manual identification of missing information and inconsistencies |
| CH-6 | Dependency on experienced employees for complex investigations |
| CH-7 | Manual preparation of structured reports |
| CH-8 | Repeated corrections and clarifications during report review |

## 4. Business Objectives

| ID | Objective | Challenge | Status |
|---|---|---|---|
| BO-01 | Reduce manual document examination effort | CH-1, CH-3 | [C] |
| BO-02 | Consolidate claim information faster, in one place | CH-2 | [C] |
| BO-03 | Improve visibility of missing and inconsistent information | CH-5 | [C] |
| BO-04 | Simplify identification and review of applicable policy conditions | CH-4 | [C] |
| BO-05 | Make report preparation structured and consistent | CH-7 | [C] |
| BO-06 | Provide evidence traceability | CH-3, CH-8 | [C] |
| BO-07 | Reduce report correction and rework | CH-8 | [C] |
| BO-08 | Enable any trained employee to complete the work with less effort through interactive, human-in-the-loop AI assistance | CH-6 | [PO] DEC-03 |
| BO-09 | Keep findings, reports and decisions under human authority | Human Oversight | [C] |

## 5. Project Scope

### 5.1 In scope

**Client and claims:** one TPA client (DEC-01); all health claims from the start (DEC-06).

Claim case workspace; document intake and type identification; extraction and consolidation of information; identification of missing documents and information; identification of inconsistencies; presentation of applicable policy conditions; evidence traceability; structured Claim Assessment Notes and Investigation Reports; human review and sign-off; the access control, audit and administration needed to run these. Health insurance claims only. [C] / [A] as tagged in `objective.md` §8.

### 5.2 Out of scope

Automated claim decisions [C]; recommendation of outcomes or payable amounts [A]; payment and settlement; fraud scoring; access for hospitals, claimants or insurers; outbound communication from the System; replacement of existing claim systems; non-health insurance; multi-customer product use; integration in the first release [A]. Full list: `objective.md` §9.

### 5.3 Proposed changes to approved scope

| ID | Proposal | Decision |
|---|---|---|
| PC-01 | Information-request register and draft query text | Pending |
| PC-02 | Internal guidelines in the reference library | Pending |
| PC-03 | Administrator and Auditor roles | Pending |
| PC-04 | Operational metrics report | Pending |
| PC-05 | Claim event timeline; in-app notifications | Pending |
| PC-06 | Report review and sign-off inside the System | Pending |

### 5.4 Delivery approach (DEC-03, DEC-04)

The System is an interactive workflow application with a human in the loop from start to end. It is not a one-click tool. Delivery follows four steps:

1. Digitise the Client's current process.
2. Identify the steps AI can automate or make faster.
3. AI prepares and arranges everything the employee needs.
4. The employee and the AI walk through the case together. The employee finalises every comment, and AI formats the reviewed draft into the template.

## 6. Stakeholders

| Group | Members | Role |
|---|---|---|
| Users | Claims Processing Executives, Claims Assessors, Medical Reviewers, Claims Investigation Officers, Senior Claims Managers [C] | Operate the System |
| Proposed users | System Administrator, Auditor [R] | Administer and audit |
| Client governance | Sponsor [Q], Compliance / Legal, Information Security, IT [A] | Approve, constrain, host |
| External | Insurance companies, hospitals, claimants [C]; regulators [A] | Sources of documents and obligations; no access |
| Service Provider | Project Manager, Business Analyst, Solution Architect, QA Lead | Deliver |

**Role phasing (DEC-07, DEC-10):** wave 1 covers Claims Processing Executives, Claims Assessors, Medical Reviewers, Claims Investigation Officers (the primary AI-assisted role) and Senior Claims Managers. The System Administrator and Auditor roles are deferred. Workflows are role-based, with role-based access control.

Detail: `stakeholder_analysis.md`, `user_roles_and_responsibilities.md`.

## 7. Business Requirements

| ID | Business requirement | Objective | Rationale | Priority | Status |
|---|---|---|---|---|---|
| BRQ-01 | The business needs one workspace per claim that holds all its documents, information, findings and reports. | BO-01, BO-02 | Ends hunting across files and systems (CH-1, CH-2) | Must | [C] |
| BRQ-02 | The business needs claim documents to be taken in and identified by type without reading each one first. | BO-01 | First step of manual examination (CH-1) | Must | [D] |
| BRQ-03 | The business needs the key medical, financial and policy information of a claim extracted and shown together. | BO-02 | Information is scattered (CH-2) | Must | [C] |
| BRQ-04 | The business needs missing documents and missing information to be identified. | BO-03 | Done by hand today (CH-5) | Must | [C] |
| BRQ-05 | The business needs potential inconsistencies across documents to be identified. | BO-03, BO-08 | Done by hand and dependent on experience (CH-3, CH-5, CH-6) | Must | [C] |
| BRQ-06 | The business needs the policy conditions that may apply to a claim, and relevant internal guidelines, to be presented for examination. | BO-04, BO-08 | Clause identification is slow (CH-4) | Must | [C]; guidelines PC-02 |
| BRQ-07 | The business needs every extracted item and finding to be traceable to its source document. | BO-06 | Avoids re-verification; supports review (CH-3, CH-8) | Must | [C] |
| BRQ-08 | The business needs Claim Assessment Notes and Investigation Reports prepared in a consistent structure. | BO-05 | Reports are written by hand and vary (CH-7) | Must | [C] |
| BRQ-09 | The business needs reports to be reviewed, corrected and signed off with a record of comments and versions. | BO-07, BO-09 | Repeated corrections (CH-8) | Must | [C]; in-system PC-06 |
| BRQ-10 | The business requires that people remain in control: every finding is judged by a person and the System takes no claim decision. | BO-09 | Human Oversight clause | Must | [C] |
| BRQ-11 | The business needs requests for additional information from hospitals and claimants to be tracked. | BO-03 | Coordination described in the Problem Statement | Should | [R] PC-01 |
| BRQ-12 | The business requires controlled access, an audit trail and protection of personal health data. | BO-09 | Sensitive data; accountability (C-02) | Must | [A] |
| BRQ-13 | The business needs to administer users, checklists, templates and reference documents itself, and to measure results. | BO-05 | Sustained operation; proof of benefit | Must (metrics: Should, PC-04) | [A] |

## 8. Current and Proposed Workflows

### 8.1 Current (As-Is)

Claim received → registered and allotted → each document read individually → completeness checked → medical and financial facts understood → policy and guidelines consulted → information compared across documents → hospital or claimant contacted where needed → assessment note or investigation report written → reviewed, corrected, resubmitted → used for the claim decision.

Activities are confirmed by the source documents; their order and the roles performing them are assumed. Detail: `as_is_workflow.md`.

### 8.2 Proposed (To-Be)

| Step | Who | What changes |
|---|---|---|
| Create case and upload documents | Processing Executive | Single place for the claim |
| Documents read and classified | System, then checked by a person | No first-pass reading |
| Completeness reviewed | Processing Executive / Assessor | Missing items listed automatically |
| Consolidated summary reviewed | Assessor, Medical Reviewer | Facts shown together with sources |
| Discrepancies reviewed | Assessor, Medical Reviewer | Potential inconsistencies listed; person judges each |
| Policy conditions reviewed | Assessor | Relevant clauses presented; person decides applicability |
| Report drafted | Assessor / Investigation Officer | Structured draft generated; author edits |
| Report reviewed and signed off | Senior Claims Manager | Gate before submission; tracked comments and versions |
| Claim decided | Authorised employees, **outside the System** | Unchanged |

Detail, status model and exception paths: `to_be_workflow.md`.

### 8.3 Human-in-the-loop pattern

At every To-Be step, AI prepares, the employee decides, and AI formats. No claim decision is made in the System; the employee finalises every comment and conclusion (DEC-04).

## 9. Business Rules

Twenty-five business rules are defined in `business_rules.md`. The two that are confirmed by the Client's documents are:

- **BR-001** — The System shall not approve, reject or repudiate a claim. [C]
- **BR-002** — All findings and generated reports shall be reviewed by an authorised employee. [C]

The principal derived and assumed rules are: every finding needs human disposition before submission (BR-003); an author cannot approve their own report (BR-004); every value and finding must reference its evidence (BR-006); required documents follow a checklist by claim type (BR-008); clause applicability is recorded by a person (BR-012); users see only their own or their team's cases (BR-014).

The Client has not yet supplied checklists, check definitions, clause categories, guidelines or escalation conditions (`business_rules.md` §8).

## 10. Assumptions and Constraints

**Assumptions** A-01 to A-14 are listed in `objective.md` §12. The project owner has accepted them as the project baseline (DEC-09), and A-01 is now a decision (DEC-01). Facts about the Client must still be confirmed through `client-inputs/client_information_request.md`. The most consequential: single client (A-01); documents uploaded by users (A-04); Client supplies wordings, guidelines, checklists, templates and sample files (A-06, A-07); AI-based processing is permitted with safeguards (A-12).

**Constraints** C-01 to C-07 are listed in `objective.md` §13. The most consequential: no automated claim decision (C-01) [C]; regulated personal health data (C-02); scope bounded by the approved Proposal (C-03); output quality limited by document quality (C-05).

## 11. Risks and Dependencies

**Top risks** (full register RK-01 to RK-15 in `objective.md` §15):

| ID | Risk | Response |
|---|---|---|
| RK-06 | Benefits cannot be demonstrated because no baseline or target exists | Obtain baselines through the SME process study (DEC-04) before design |
| RK-01 | Poor scans and handwriting reduce accuracy | Flag unreliable content; human verification; agree thresholds on real samples |
| RK-15 | A missed discrepancy is trusted as "checked" | State what is checked; measure detection on a validation set; train users |
| RK-04 | Non-compliant handling of personal health data | Compliance engagement before design |
| RK-02 | Over-reliance on System output | Mandatory human disposition; evidence beside each item |

**Dependencies** D-01 to D-09 (`objective.md` §14): Client experts, sample claim files, policy wordings and guidelines, report formats and checklists, compliance approval, information on existing systems, baseline measurements, hosting decision, acceptance-test participants.

## 12. Business Success Criteria

Measures are proposed [R]. Targets marked "to be agreed" need the baseline requested in OQ-04 and the expectation requested in OQ-05.

| ID | Measure | Objective | Target | How measured |
|---|---|---|---|---|
| SC-01 | Average employee effort to assess a claim | BO-01 | To be agreed against baseline | Time study before and after; FR-055 |
| SC-02 | Time from upload to consolidated summary | BO-02 | To be agreed | System timing (NFR-006) |
| SC-03 | Share of missing documents identified in a validation set | BO-03 | To be agreed | Validation test (NFR-013) |
| SC-04 | Share of seeded inconsistencies identified in a validation set | BO-03 | To be agreed | Validation test (NFR-013) |
| SC-05 | Share of presented clauses judged relevant by reviewers; time spent on clause identification | BO-04 | To be agreed | Reviewer determinations (FR-033); time study |
| SC-06 | Approved reports following the template structure | BO-05 | 100% | Inspection of reports |
| SC-07 | System-generated findings and statements with a working evidence link | BO-06 | 100% | Test (NFR-014) |
| SC-08 | Report return rate during review | BO-07 | To be agreed against baseline | FR-055 |
| SC-09 | Claim decisions issued by the System; approved reports with a named human approver | BO-09 | 0; 100% | Test and audit trail |
| SC-10 | Share of cases completed by trained employees of any experience level through the interactive workflow, and their effort compared with the baseline | BO-08 | To be agreed after the SME study | SME study baseline; FR-055 |

## 13. Approval

| Role | Name | Decision | Date |
|---|---|---|---|
| Project Sponsor (Client) | None named (DEC-02); project owner decides in the interim | Pending | — |
| Head of Claims / Senior Claims Manager (Client) | Not yet identified | Pending | — |
| Compliance (Client) | Not yet identified | Pending | — |
| Project Manager (Service Provider) | — | v1.1 submitted for review | 2026-12-10 |

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-08 | First issue for Client review |
| 1.1 | 2026-12-10 | Incorporates project-owner decisions DEC-01 to DEC-10 (`decision_log.md`). Changes: single client and all health claims (§5); BO-08 revised (§4); interactive, human-in-the-loop delivery approach (§5.4, §8.3); role phasing (§6); question status (§1); assumptions accepted as the baseline (§10); RK-06 response updated (§11); SC-10 reworded (§12); approval position (§13) |
