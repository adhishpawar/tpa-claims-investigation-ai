# Project Objective Document

| Item | Detail |
|---|---|
| Project | AI-Assisted Insurance Claims Investigation & Assessment System |
| Document | `objective.md` — Stage 1 (Project Kick-off) deliverable |
| Version | 1.0 — Draft for Client Review |
| Date | 2026-12-08 |
| Consolidated by | Project Manager (Service Provider) |
| Business objectives validated by | Client Representative (simulated role — see note below) |
| Status | Internally reviewed (see `requirements_review_report.md`); **not yet approved by the Client** |

> **Note on how this document was produced.** The kick-off was run as a simulated working session between five roles: Client Representative, Project Manager, Business Analyst, Solution Architect and QA Lead. The Client Representative role argues from the two source documents only (the Problem Statement and the Project Proposal). It does **not** stand in for real client sign-off. Nothing in this document should be read as a client confirmation unless it is tagged **[C]**.

## Information Status Legend

The same tags are used in every project document.

| Tag | Meaning |
|---|---|
| **[C]** | Confirmed — stated in the Problem Statement or the Project Proposal |
| **[A]** | Assumption — reasonable working position, not confirmed by the Client |
| **[R]** | Recommendation — proposed by the Service Provider team for the Client to accept or reject |
| **[Q]** | Open question — must be answered by the Client (see `open_questions.md`) |

---

## 1. Project Name

**AI-Assisted Insurance Claims Investigation & Assessment System** [C] (name used in the Project Proposal).

The Problem Statement uses the title "Insurance Claims Assessment & Investigation Documentation Assistant". Both refer to the same initiative. Throughout the project documents it is called **"the System"**.

## 2. Project Background

- The Client is a Third Party Administrator (TPA) handling health insurance claims in India. [C]
- The Client receives a large volume of health insurance claims from different insurance companies. [C]
- Each claim arrives with multiple documents: insurance policies, claim forms, hospital bills, discharge summaries, medical reports, prescriptions, investigation reports and other supporting evidence. [C]
- Claims assessment and investigation teams examine these documents manually, verify policy conditions, identify missing information and inconsistencies, and write claim assessment notes and detailed investigation reports. [C]
- The work involves referring to policy documents and internal guidelines, and coordinating with hospitals and claimants for additional information. [C]
- Claim volume and complexity are increasing, and the team spends considerable time collecting, reviewing, correlating and documenting information. [C]

## 3. Business Problem

The eight challenges below are taken from the Project Proposal. [C]

| # | Challenge |
|---|---|
| CH-1 | Manual examination of multiple claim-related documents |
| CH-2 | Information distributed across different medical, financial and policy documents |
| CH-3 | Repeated verification of information across documents |
| CH-4 | Time-consuming policy clause identification and verification |
| CH-5 | Manual identification of missing information and inconsistencies |
| CH-6 | Dependency on experienced employees for complex claim investigations |
| CH-7 | Manual preparation of structured assessment and investigation reports |
| CH-8 | Repeated corrections and clarifications during report review |

**Problem in one sentence:** skilled claims staff spend most of their time locating, cross-checking and re-typing information that is scattered across many documents, rather than exercising judgement on the claim.

## 4. Project Vision

A single claims investigation and assessment workspace in which an employee can see everything relevant to a claim in one place, each item traceable to the document it came from, with gaps and inconsistencies already surfaced and a structured draft report ready to be checked — while every judgement and every claim decision remains with an authorised person.

## 5. Project Objectives

| ID | Objective | Addresses | Status |
|---|---|---|---|
| BO-01 | Reduce the manual effort of examining claim-related documents | CH-1, CH-3 | [C] |
| BO-02 | Consolidate claim information from medical, financial and policy documents faster and in one place | CH-2 | [C] |
| BO-03 | Improve visibility of missing information and inconsistencies | CH-5 | [C] |
| BO-04 | Simplify identification and review of applicable policy conditions | CH-4 | [C] |
| BO-05 | Make assessment and investigation reports structured and consistent | CH-7 | [C] |
| BO-06 | Provide evidence traceability for information and findings | CH-3, CH-8 | [C] |
| BO-07 | Reduce report correction and rework during review | CH-8 | [C] |
| BO-08 | Enable any trained employee, not only the most experienced, to complete assessment and investigation work with less effort, using AI assistance through an interactive, human-in-the-loop workflow | CH-6 | **[PO] DEC-03** (revised 2026-12-10; was an assumption under OQ-03) |
| BO-09 | Keep all findings, reports and claim decisions under human review and authority | Human Oversight clause | [C] |

## 6. Business Goals

- Improved productivity of claims assessment and investigation teams. [C]
- Ability to absorb increasing claim volume and complexity without a proportional increase in manual effort. [A] — implied by the Problem Statement, not stated as a goal.
- No quantified targets (percentages, turnaround times, volumes) are given in either source document. [Q] — OQ-04, OQ-05.

## 7. Proposed Solution Overview

A centralised claims investigation and assessment workspace [C] that helps employees to:

1. Consolidate claim-related information from the documents received for a claim. [C]
2. Review supporting evidence. [C]
3. Identify potential discrepancies and missing information. [C]
4. Examine applicable policy conditions. [C]
5. Prepare structured assessment and investigation reports for human review. [C]

The System assists with investigation and documentation. It does not independently approve, reject or repudiate claims. [C]

The word "AI-Assisted" appears in the Proposal title, but neither document specifies which activities are to be AI-driven or which technologies are to be used. The team therefore treats AI as a means, not a requirement in itself, and selects no technology at this stage. [A]

## 8. Preliminary Project Scope

| # | In scope | Status |
|---|---|---|
| S-1 | Claim case workspace holding all documents and information for one claim | [C] |
| S-2 | Intake of claim documents and identification of document type | [A] — needed for S-3; method of intake unconfirmed (OQ-14) |
| S-3 | Extraction and consolidation of medical, financial and policy information into one claim summary | [C] |
| S-4 | Identification of missing documents and missing information | [C] |
| S-5 | Identification of inconsistencies across documents | [C] |
| S-6 | Identification of applicable policy conditions for reviewer examination | [C] |
| S-7 | Evidence traceability from each finding to its source document | [C] |
| S-8 | Preparation of structured draft Claim Assessment Notes and Investigation Reports | [C] |
| S-9 | Human review, correction and sign-off of findings and reports | [C] in principle; whether sign-off happens inside the System is [Q] (OQ-12) |
| S-10 | Access control, audit trail and administration needed to operate the above | [A] |
| S-11 | Tracking of additional-information requests to hospitals and claimants | [R] — mentioned in the Problem Statement, absent from the Proposal; recorded as proposed change PC-01 |

**Claim type:** health insurance claims only. [C] Whether both cashless and reimbursement claims are covered is [Q] (OQ-08).

## 9. Out of Scope

| # | Out of scope | Status |
|---|---|---|
| X-1 | Automated approval, rejection or repudiation of claims | [C] |
| X-2 | Recommending a claim decision or a payable amount | [A] — a strict reading of the Human Oversight clause; OQ-10 |
| X-3 | Claim payment, settlement processing and accounting | [A] |
| X-4 | Fraud scoring or automated fraud determination | [A] — not requested in either document |
| X-5 | Portals or direct access for hospitals, claimants or insurers | [A] |
| X-6 | Sending communications to hospitals, claimants or insurers from the System | [A] — OQ-11 |
| X-7 | Replacing the Client's existing claim processing system | [A] |
| X-8 | Non-health lines of insurance | [A] |
| X-9 | Offering the System to other TPAs or insurers as a multi-customer product | [A] — the Proposal lists these as target customers; OQ-01 |
| X-10 | Integration with external systems in the first release | [A] — no integration is evidenced in either document; OQ-30 to OQ-34 |
| X-11 | Detailed technical architecture, sprint planning, environment setup and development | [C] — excluded from the current engagement phases |

## 10. Key Stakeholders

| Stakeholder | Side | Role in the project | Status |
|---|---|---|---|
| Project Sponsor | Client | Funds the project, approves scope and acceptance | [Q] — not identified (OQ-02) |
| Senior Claims Managers | Client | Review and approve reports; oversee teams | [C] |
| Claims Assessors | Client | Assess claims, prepare assessment notes | [C] |
| Claims Processing Executives | Client | Process claims and documents | [C] |
| Medical Reviewers | Client | Review medical information | [C] |
| Claims Investigation Officers | Client | Investigate claims, prepare investigation reports | [C] |
| System Administrator | Client | Manages users and configuration | [R] — not in the Proposal |
| Compliance / Information Security / Legal | Client | Approves handling of personal health data | [A] |
| Client IT | Client | Hosting, access, existing systems | [A] |
| Insurance companies | External | Source of claims and policies; receive outputs | [C] as a source; role as recipient is [Q] (OQ-26) |
| Hospitals and claimants | External | Provide documents and clarifications | [C] — no system access [A] |
| Project Manager, Business Analyst, Solution Architect, QA Lead | Service Provider | Delivery team | — |

Full analysis: `stakeholder_analysis.md`.

## 11. Expected Deliverables

**Requirement-engineering deliverables (this engagement):** `objective.md`, `stakeholder_analysis.md`, `user_roles_and_responsibilities.md`, `as_is_workflow.md`, `to_be_workflow.md`, `business_rules.md`, `inputs_outputs.md`, `integration_requirements.md`, `requirements_analysis.md`, `open_questions.md`, `BRD.md`, `SRS.md`, `use_cases.md`, `acceptance_criteria.md`, `requirements_traceability_matrix.md`, `requirements_review_report.md`.

**Solution deliverables (later phases, subject to approval of these documents):** the working System, configuration (checklists, templates), user and administration documentation, test evidence, training and handover. [A] — commercial scope of later phases is not defined.

## 12. Assumptions

| ID | Assumption |
|---|---|
| A-01 | The first release serves one client: the TPA described in the Problem Statement. |
| A-02 | Only health insurance claims are in scope. |
| A-03 | All users are employees of the Client; no external party logs in. |
| A-04 | Employees upload claim documents into the System; there is no automatic feed from another system in the first release. |
| A-05 | Documents are mainly in English and are a mix of digital files and scans, some containing handwriting. |
| A-06 | The Client can supply policy wordings, internal guidelines, required-document checklists and report formats. |
| A-07 | The Client can supply representative sample claim files, lawfully and suitably protected, for analysis and for validation testing. |
| A-08 | Claim decisions continue to be taken and recorded in the Client's existing systems; the System is not the system of record for decisions. |
| A-09 | The five user roles named in the Proposal exist as distinct roles at the Client, and an administrator role is also needed. |
| A-10 | The System is a web application used on Client-managed devices. |
| A-11 | Both cashless and reimbursement claims are handled. |
| A-12 | The Client's compliance function will permit AI-based processing of claim documents under agreed safeguards. |
| A-13 | Communication with hospitals and claimants continues through the Client's existing channels. |
| A-14 | Two report types are required: Claim Assessment Note and Investigation Report. |

## 13. Constraints

| ID | Constraint | Status |
|---|---|---|
| C-01 | The System must not independently approve, reject or repudiate claims. All findings and reports are reviewed by authorised employees. | [C] |
| C-02 | Claim documents contain sensitive personal and health data. Handling must meet the law and regulation applicable to an Indian TPA (expected to include the Digital Personal Data Protection Act, 2023 and IRDAI requirements). The exact obligations must be confirmed by the Client's compliance function. | [A] / [Q] OQ-35 |
| C-03 | Scope is bounded by the approved Project Proposal. Changes are recorded as proposed changes (PC-xx) and need Client approval. | [C] |
| C-04 | Budget, timeline and team size are not yet defined. | [Q] OQ-44 |
| C-05 | Output quality is limited by the quality of the documents received (scan quality, handwriting, completeness). | [A] |
| C-06 | The System must work alongside existing processes and systems without requiring their replacement. | [A] |
| C-07 | Automated extraction and analysis are probabilistic. Outputs must be presented as assistance, with evidence, never as established fact. | [R] |

## 14. Dependencies

| ID | Dependency | Owner |
|---|---|---|
| D-01 | Availability of Client subject-matter experts for requirement workshops and review | Client |
| D-02 | Representative sample claim files | Client |
| D-03 | Policy wordings and internal guidelines | Client |
| D-04 | Existing report formats and required-document checklists | Client |
| D-05 | Compliance and information-security approval of the data-handling approach | Client |
| D-06 | Information about existing systems, to decide on integration | Client |
| D-07 | Baseline measurements of the current process (handling time, rework rate) | Client |
| D-08 | Decision on hosting environment | Client and Service Provider |
| D-09 | Client participants for user acceptance testing | Client |

## 15. Initial Risks

| ID | Risk | Likelihood | Impact | Initial response |
|---|---|---|---|---|
| RK-01 | Poor scan quality or handwriting reduces extraction accuracy | High | High | Flag low-confidence and illegible content; human verification; agree accuracy thresholds on real samples |
| RK-02 | Users over-trust System output and review less carefully | Medium | High | Mandatory human disposition of findings; evidence beside every item; training |
| RK-03 | Incorrect or unsupported system-generated content enters a report | Medium | High | Evidence link required for every statement; unsupported content labelled; human sign-off |
| RK-04 | Non-compliance in handling personal health data | Medium | High | Early compliance engagement; privacy and security requirements in the SRS |
| RK-05 | Wide variation in policy wordings across insurers makes clause identification unreliable | High | Medium | Start with an agreed set of insurers and products; reviewer confirms every clause |
| RK-06 | Success criteria are not quantified, so benefit cannot be demonstrated and acceptance may be disputed | High | High | Obtain baselines and targets before design (OQ-04, OQ-05) |
| RK-07 | Scope creep into decisioning, fraud detection, communication or integration | Medium | Medium | Explicit out-of-scope list; change control |
| RK-08 | Client experts are unavailable when needed | Medium | Medium | Agree a workshop calendar at project start |
| RK-09 | Sample claim files are not provided or are unrepresentative | Medium | High | Treat as a precondition for design; D-02 |
| RK-10 | Users resist the new way of working | Medium | Medium | Involve users in validation; fit the existing process |
| RK-11 | Integration needs are unknown, leading to duplicate data entry | Medium | Medium | Resolve OQ-30 to OQ-34 before design |
| RK-12 | Role boundaries differ from those assumed | Medium | Medium | Confirm roles and permissions (OQ-06, OQ-07) |
| RK-13 | The Proposal's wider market positioning conflicts with a single-client build | Low | High | Resolve OQ-01 before design |
| RK-14 | Documents in regional languages cannot be processed reliably | Medium | Medium | Confirm language mix (OQ-17) |
| RK-15 | The System misses a real discrepancy and gives false assurance | Medium | High | State clearly that checks are not exhaustive; measure detection on a validation set |

## 16. Success Criteria

No target values are given in the source documents. The measures below are proposed [R]; targets and baselines are [Q] (OQ-04, OQ-05).

| ID | Measure | Objective | Target |
|---|---|---|---|
| SC-01 | Average employee effort to assess a claim, compared with the current baseline | BO-01 | To be agreed |
| SC-02 | Elapsed time from document upload to a consolidated claim summary | BO-02 | To be agreed |
| SC-03 | Share of missing documents in an agreed validation set that the System identifies | BO-03 | To be agreed |
| SC-04 | Share of seeded inconsistencies in an agreed validation set that the System identifies | BO-03 | To be agreed |
| SC-05 | Share of presented policy clauses that reviewers judge relevant, and time spent on clause identification | BO-04 | To be agreed |
| SC-06 | Share of approved reports that follow the agreed template structure | BO-05 | 100% |
| SC-07 | Share of system-generated findings and report statements with a working evidence link | BO-06 | 100% |
| SC-08 | Report return (rework) rate during review, compared with the current baseline | BO-07 | To be agreed |
| SC-09 | Number of claim decisions issued by the System; share of approved reports with a named human approver | BO-09 | 0; 100% |
| SC-10 | Ability of less experienced staff to complete complex cases with fewer escalations | BO-08 | To be agreed — measure itself needs Client validation |

## 17. Open Questions for the Client

The questions that most affect scope and design are listed here. The complete register, with owners and impact, is in `open_questions.md`.

| ID | Question | Blocks |
|---|---|---|
| OQ-01 | Is the System for this one TPA, or must it serve other TPAs and insurers as a product? | Scope, architecture |
| OQ-02 | Who is the project sponsor and who signs off requirements and acceptance? | Approval |
| OQ-04 | What are the current baselines (handling time, rework rate, volumes)? | Success criteria |
| OQ-05 | What improvement targets does the Client expect? | Success criteria, acceptance |
| OQ-06 | What exactly does each of the five roles do today, and where are the hand-offs? | Roles, workflow |
| OQ-08 | Are both cashless and reimbursement claims in scope? | Scope, checklists |
| OQ-10 | May the System suggest an outcome or payable amount, or must it present findings only? | Scope boundary |
| OQ-11 | Should the System track or send requests for additional information to hospitals and claimants? | Scope (PC-01) |
| OQ-12 | Must report review and sign-off take place inside the System? | Workflow |
| OQ-14 | How do documents reach the team today, and in what formats? | Intake |
| OQ-21 | Which insurers and policy products are in scope, and can policy wordings be supplied? | Policy features |
| OQ-25 | What are the current report formats, and do they differ by insurer? | Reporting |
| OQ-30 | Which existing systems are used, and is integration expected in the first release? | Integration |
| OQ-35 | What regulatory, data-residency and retention obligations apply? | Security, hosting |
| OQ-36 | Is processing of claim data by third-party AI services permitted? | Feasibility |
| OQ-44 | What are the budget, timeline and release expectations? | Planning |

---

## Appendix A — Kick-off Discussion Record (simulated)

Points where the roles challenged one another, and how each was settled.

| # | Raised by | Challenge | Outcome |
|---|---|---|---|
| K-1 | Client Representative | "The Proposal lists insurers and investigation departments as target customers. We are one TPA with a problem to solve. Do not design a product for a market we did not ask about." | Single-client scope adopted as A-01; multi-customer use listed out of scope (X-9); OQ-01 raised. |
| K-2 | Business Analyst | The Problem Statement mentions coordinating with hospitals and claimants and referring to internal guidelines. The Proposal mentions neither. | Recorded as proposed changes PC-01 and PC-02, not silently added. |
| K-3 | Solution Architect | Extraction, discrepancy detection and clause identification are feasible but not exact. Promising "identifies all discrepancies" would be untrue. | Wording throughout is "identifies potential…", constraint C-07 and risk RK-15 added. |
| K-4 | QA Lead | None of the expected outcomes is measurable as written ("reduced", "faster", "improved"). | Success criteria defined as measures with targets marked "to be agreed"; RK-06 rated high. |
| K-5 | Client Representative | "A case status called 'Approved' will be read as the claim being approved." | The report status is named **Report Approved** everywhere; the System holds no claim-decision status. |
| K-6 | Project Manager | The Proposal names challenge CH-6 (dependence on experienced staff) but promises no outcome for it. | BO-08 included as an assumption with OQ-03. |
| K-7 | Solution Architect | Whether third-party AI services may process claim data decides what is technically possible. | OQ-36 raised as a blocking question for the design phase. |
| K-8 | QA Lead | Accuracy cannot be tested without agreed sample files containing known answers. | Dependency D-02 and assumption A-07 added. |

## Appendix B — Proposed Changes to Approved Scope (for Client approval)

| ID | Proposed change | Reason | Decision |
|---|---|---|---|
| PC-01 | Add an information-request register and draft query text (FR-035, FR-036) | The Problem Statement describes coordinating with hospitals and claimants; the Proposal has no matching feature | Pending |
| PC-02 | Include internal guidelines, as well as policy wordings, in the reference library | The Problem Statement mentions internal guidelines; the Proposal mentions policy conditions only | Pending |
| PC-03 | Add System Administrator and Auditor (read-only) roles | Needed to operate and audit the System; not among the Proposal's primary users | Pending |
| PC-04 | Add an operational metrics report (FR-055) | Without it the success criteria cannot be measured | Pending |
| PC-05 | Add a claim event timeline (FR-020) and in-app notifications (FR-056) | Convenience features proposed by the team; lowest priority | Pending |
| PC-06 | Perform report review and sign-off inside the System (FR-044 to FR-048) | The Proposal requires human review but does not say where it happens | Pending |
