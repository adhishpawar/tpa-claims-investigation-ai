# Requirements Analysis

| Item | Detail |
|---|---|
| Project | AI-Assisted Insurance Claims Investigation & Assessment System |
| Document | `requirements_analysis.md` — Stage 2 deliverable |
| Version | 1.0 — Draft for Client Review |
| Date | 2026-12-08 |
| Lead | Business Analyst, with all team roles |
| Related | `BRD.md`, `SRS.md`, `open_questions.md` |

Tags: **[C]** confirmed in source documents · **[D]** derived from a confirmed statement · **[A]** assumption · **[R]** recommendation · **[Q]** open question.

---

## 1. Purpose and Method

This document records how the business need was analysed into candidate requirements, and what remains uncertain. It is the working bridge between the Stage 2 analysis documents and the formal `BRD.md` and `SRS.md`.

Method:

1. Each statement in the Problem Statement and Project Proposal was listed and tagged.
2. Each proposed capability was tested by the Client Representative role: *which of the eight stated challenges does this remove?* A capability with no answer was dropped or marked as a proposed change.
3. The Solution Architect assessed feasibility without choosing technology.
4. The QA Lead assessed whether each requirement can be verified, and what is needed to verify it.

## 2. Source Statement Analysis

| # | Source statement | Document | Leads to |
|---|---|---|---|
| 1 | Consolidate claim-related information | Both | BRQ-01, BRQ-03 |
| 2 | Assist employees in examining supporting evidence | Both | BRQ-02, BRQ-07 |
| 3 | Identify discrepancies and missing information | Both | BRQ-04, BRQ-05 |
| 4 | Examine applicable policy conditions | Proposal | BRQ-06 |
| 5 | Prepare structured claim assessment and investigation reports for human review | Both | BRQ-08, BRQ-09 |
| 6 | Better evidence traceability | Proposal | BRQ-07 |
| 7 | Reduced report correction and rework | Proposal | BRQ-09 |
| 8 | All findings and reports reviewed by authorised employees; no independent approval, rejection or repudiation | Proposal | BRQ-10 |
| 9 | Referring to internal guidelines | Problem Statement | BRQ-06 (PC-02) |
| 10 | Coordinating with hospitals and claimants for additional information | Problem Statement | BRQ-11 (PC-01) |
| 11 | Centralised workspace | Proposal | BRQ-01 |
| 12 | (Not stated) Handling of personal health data, access, audit | — | BRQ-12 [A] |
| 13 | (Not stated) Administration and measurement | — | BRQ-13 [A] |

## 3. Business Requirements

| ID | Business requirement | Objectives | Status |
|---|---|---|---|
| BRQ-01 | A single workspace per claim holding all its documents, information, findings and reports | BO-01, BO-02 | [C] |
| BRQ-02 | Claim documents can be taken in and identified by type | BO-01 | [D] |
| BRQ-03 | Key medical, financial and policy information is extracted and consolidated into one claim summary | BO-02 | [C] |
| BRQ-04 | Missing documents and missing information are identified | BO-03 | [C] |
| BRQ-05 | Potential inconsistencies across documents are identified | BO-03, BO-08 | [C] |
| BRQ-06 | Applicable policy conditions (and internal guidelines) are presented for reviewer examination | BO-04, BO-08 | [C] for policy conditions; guidelines [R] PC-02 |
| BRQ-07 | Every extracted item and finding is traceable to its source evidence | BO-06 | [C] |
| BRQ-08 | Structured Claim Assessment Notes and Investigation Reports are prepared in a consistent format | BO-05 | [C] |
| BRQ-09 | Reports are reviewed, corrected and signed off with a record of comments and versions | BO-07, BO-09 | [C] review required; in-system workflow [R] PC-06 |
| BRQ-10 | People remain in control: findings need human disposition and the System takes no claim decision | BO-09 | [C] |
| BRQ-11 | Requests for additional information from hospitals and claimants are tracked | BO-03 | [R] PC-01 |
| BRQ-12 | Access is controlled, actions are auditable and personal health data is protected | BO-09; C-02 | [A] |
| BRQ-13 | The Client can administer users, checklists, templates and reference documents, and can measure results | BO-05; all success criteria | [A]; metrics [R] PC-04 |

## 4. Candidate Functional Requirements

Full statements are in `SRS.md` §4. Priority is a **proposed** MoSCoW rating [R] awaiting Client confirmation (PD-01): **M** Must · **S** Should · **C** Could.

| ID | Title | BRQ | Priority | Status |
|---|---|---|---|---|
| FR-001 | Create claim case | BRQ-01 | M | [A] |
| FR-002 | Duplicate claim reference warning | BRQ-01 | S | [R] |
| FR-003 | Search and filter cases | BRQ-01 | M | [A] |
| FR-004 | Assign, reassign and refer cases | BRQ-01 | M | [A] |
| FR-005 | Case status lifecycle | BRQ-01 | M | [A] |
| FR-006 | Upload documents | BRQ-02 | M | [A] |
| FR-007 | File validation | BRQ-02 | M | [A] |
| FR-008 | Document classification with user correction | BRQ-02 | M | [D] |
| FR-009 | Duplicate document detection | BRQ-02 | S | [R] |
| FR-010 | Illegible content flagging | BRQ-02 | M | [R] |
| FR-011 | Supplementary documents and re-analysis | BRQ-02 | M | [A] |
| FR-012 | Document viewer | BRQ-01 | M | [D] |
| FR-013 | Processing status and retry | BRQ-02 | M | [R] |
| FR-014 | Field extraction | BRQ-03 | M | [C] |
| FR-015 | Consolidated Claim Summary | BRQ-03 | M | [C] |
| FR-016 | Evidence link for extracted values | BRQ-07 | M | [C] |
| FR-017 | Low-confidence indication | BRQ-03 | M | [R] |
| FR-018 | Confirm or correct extracted values | BRQ-03 | M | [D] |
| FR-019 | Bill line-item consolidation | BRQ-03 | M | [D] |
| FR-020 | Claim event timeline | BRQ-03 | C | [R] PC-05 |
| FR-021 | Required-document checklist comparison | BRQ-04 | M | [C] |
| FR-022 | Missing mandatory information detection | BRQ-04 | M | [C] |
| FR-023 | Waive checklist item with reason | BRQ-04 | S | [A] |
| FR-024 | Cross-document consistency checks | BRQ-05 | M | [C] |
| FR-025 | Financial consistency checks | BRQ-05 | M | [D] |
| FR-026 | Finding presentation with evidence | BRQ-07 | M | [C] |
| FR-027 | Finding disposition | BRQ-10 | M | [C] |
| FR-028 | Manual findings | BRQ-05 | M | [A] |
| FR-029 | Policy and guideline reference library | BRQ-06 | M | [D]; guidelines PC-02 |
| FR-030 | Link case to applicable policy | BRQ-06 | M | [D] |
| FR-031 | Relevant clause identification | BRQ-06 | M | [C] |
| FR-032 | Policy period and date checks | BRQ-06 | M | [D] |
| FR-033 | Reviewer clause determination | BRQ-10 | M | [D] |
| FR-034 | Search within policy and guidelines | BRQ-06 | S | [R] |
| FR-035 | Information request register | BRQ-11 | S | [R] PC-01 |
| FR-036 | Draft query text | BRQ-11 | C | [R] PC-01 |
| FR-037 | Draft Claim Assessment Note | BRQ-08 | M | [C] |
| FR-038 | Draft Investigation Report | BRQ-08 | M | [C] |
| FR-039 | Evidence citations in reports | BRQ-07 | M | [C] |
| FR-040 | Edit draft report | BRQ-08 | M | [D] |
| FR-041 | Draft marking and no-decision content | BRQ-10 | M | [C] |
| FR-042 | Report versioning | BRQ-08 | M | [D] |
| FR-043 | Export report | BRQ-08 | M | [A] |
| FR-044 | Submit for review with gating | BRQ-09 | M | [R] PC-06 |
| FR-045 | Reviewer comments and return | BRQ-09 | M | [R] PC-06 |
| FR-046 | Report approval | BRQ-09 | M | [R] PC-06 |
| FR-047 | Segregation of author and approver | BRQ-09 | M | [A] PC-06 |
| FR-048 | Review history | BRQ-09 | M | [R] PC-06 |
| FR-049 | User and role management | BRQ-12 | M | [A] |
| FR-050 | Authentication | BRQ-12 | M | [A] |
| FR-051 | Role-based access control | BRQ-12 | M | [A] |
| FR-052 | Audit logging | BRQ-12 | M | [A] |
| FR-053 | Audit log view and export | BRQ-12 | M | [A] |
| FR-054 | Configuration management | BRQ-13 | M | [A] |
| FR-055 | Operational metrics report | BRQ-13 | S | [R] PC-04 |
| FR-056 | In-app notifications | BRQ-13 | C | [R] PC-05 |
| FR-057 | System-generated content labelling | BRQ-10 | M | [R] |
| FR-058 | Case closure and retention | BRQ-12 | M | [A] |

**Totals:** 58 functional requirements — 49 Must, 6 Should, 3 Could.

## 5. Candidate Non-Functional Requirements

Full statements and proposed targets are in `SRS.md` §11.

| ID | Area | Title | Target status |
|---|---|---|---|
| NFR-001 | Security | Encryption in transit | Definable now |
| NFR-002 | Security | Encryption at rest | Definable now |
| NFR-003 | Security | Session and access protection | Proposed values [R] |
| NFR-004 | Privacy | Regulatory compliance and data residency | [Q] OQ-35 |
| NFR-005 | Privacy | Control of third-party processing | [Q] OQ-36 |
| NFR-006 | Performance | Document processing time | [Q] OQ-41 |
| NFR-007 | Performance | Interactive response time | Proposed value [R] |
| NFR-008 | Scalability | Volume and concurrent users | [Q] OQ-15, OQ-40 |
| NFR-009 | Availability | Service availability | [Q] OQ-41 |
| NFR-010 | Reliability | No loss of documents or work | Definable now |
| NFR-011 | Reliability | Backup and recovery | [Q] OQ-41 |
| NFR-012 | Auditability | Tamper-evident, retained audit trail | Retention [Q] OQ-38 |
| NFR-013 | Accuracy | Measured extraction, classification and detection quality | [Q] OQ-42 |
| NFR-014 | Traceability | Evidence coverage | 100% |
| NFR-015 | Usability | Browser-based, learnable | Proposed values [R] |
| NFR-016 | Maintainability | Configuration without code change | Definable now |
| NFR-017 | Compatibility | Supported browsers and file formats | [Q] OQ-14 |
| NFR-018 | Privacy | Retention and disposal | [Q] OQ-38 |
| NFR-019 | Compatibility | Language support | [Q] OQ-17 |
| NFR-020 | Maintainability | Monitoring of processing failures | Definable now |

## 6. Feasibility Assessment (Solution Architect)

No technology is selected at this stage. The table states what is achievable and what it depends on.

| Capability | Feasibility | Depends on | Caution |
|---|---|---|---|
| Document storage, viewing, workflow, access control, audit | High — conventional | Hosting decision | — |
| Document classification | High for common, distinct document types | Sample documents | Unusual or mixed documents will be "Unclassified" |
| Extraction from digital and good-quality scanned documents | High | Agreed field lists | — |
| Extraction from handwriting and poor scans | Medium to low | Document quality | Must be flagged, not guessed (FR-010, FR-017) |
| Evidence link to page and location | High | — | Location precision may be page-level for poor scans |
| Missing-document detection | High, once checklists exist | OQ-18 | Depends on correct classification |
| Consistency checks on names, dates, amounts | High for defined checks | OQ-20 | Name variants and spelling need tolerant matching — tolerance rules need Client agreement |
| Medical consistency (for example diagnosis against treatment) | Medium | Medical Reviewer input | Presented as a prompt for the Medical Reviewer only; no clinical conclusion |
| Policy clause identification | Medium | Policy wordings (OQ-21); variety across insurers | Indicative; reviewer decides (BR-012). Recommend starting with an agreed set of insurers and products |
| Draft report generation | High when built from confirmed data and a template | Templates (OQ-25) | Free-text narrative must cite evidence (BR-006) |
| Regional-language documents | Unknown | OQ-17 | Not assumed |
| Whole capability if third-party processing is disallowed | Reduced or costlier | OQ-36, OQ-37 | Blocking question |

**Complexity avoided on purpose:** no fraud scoring, no decision recommendation, no external portals, no outbound messaging, no integration in the first release. Each was considered and left out because neither source document asks for it.

## 7. Testability Assessment (QA Lead)

| Observation | Consequence |
|---|---|
| Workflow, access, audit and report-structure requirements are deterministic | Testable now with Given–When–Then criteria |
| Extraction, classification, discrepancy and clause requirements are probabilistic | Functional behaviour is testable now; *quality* is testable only against an agreed validation set with known answers (NFR-013; D-02) |
| Nine non-functional acceptance criteria cannot be executed until the Client agrees their parameters (`acceptance_criteria.md` §13) | Proposed targets are given where the team could responsibly suggest one, so that the criteria are testable in form; values need confirmation (PD-02) |
| Business outcomes ("reduced effort", "less rework") need a baseline | Measurable only after go-live, using FR-055 and the baseline from OQ-04 |
| "Identifies discrepancies" is unbounded | Bounded by the configured check catalogue (FR-024): the System is tested against the checks it claims to run, no more |

## 8. Conflicts and Inconsistencies Found

| ID | Conflict | Between | Handling |
|---|---|---|---|
| CF-01 | The Proposal names insurers and investigation departments as target customers; the Problem Statement describes one TPA client | Proposal vs Problem Statement | Single-client scope assumed (A-01); OQ-01 |
| CF-02 | Coordination with hospitals and claimants appears in the Problem Statement but no feature covers it in the Proposal | Problem Statement vs Proposal | PC-01 |
| CF-03 | Internal guidelines appear in the Problem Statement, not in the Proposal | Problem Statement vs Proposal | PC-02 |
| CF-04 | Challenge CH-6 (dependence on experienced staff) has no corresponding expected outcome | Within the Proposal | BO-08 as assumption; OQ-03 |
| CF-05 | The Problem Statement says "claim assessment notes"; the Proposal says "assessment reports" | Terminology | One term adopted: **Claim Assessment Note**; OQ-27 |
| CF-06 | The Proposal is titled "AI-Assisted" but its body names no AI function | Within the Proposal | Treated as an approach, not a requirement; technology not selected |
| CF-07 | "Investigation reports" is both an input document type (Problem Statement) and an output of the System | Terminology | Input assumed to mean diagnostic reports; output is the **Investigation Report**; OQ-19 |
| CF-08 | The Proposal promises "reduced" and "faster" outcomes without measures | Proposal vs testability | Measures defined; targets open (OQ-04, OQ-05) |
| CF-09 | A meaningful assessment note usually leads towards a conclusion, yet the System may not decide | Proposal's report purpose vs Human Oversight clause | The author writes any conclusion; the System generates none (FR-041); OQ-10 |

## 9. Gaps — Missing Information

| Gap | Effect | Question |
|---|---|---|
| No volumes, user counts or performance expectations | Capacity and performance requirements cannot be finalised | OQ-15, OQ-40, OQ-41 |
| No checklists, field lists or check definitions | Core functions have no content to run on | OQ-18, OQ-19, OQ-20 |
| No policy wordings or guideline samples | Clause identification cannot be designed or tested | OQ-21, OQ-23 |
| No report formats | Templates cannot be built | OQ-25 |
| No description of existing systems | Integration unknown | OQ-30 to OQ-34 |
| No compliance position | Hosting and processing approach unknown | OQ-35 to OQ-38 |
| No named approvers | Documents cannot be signed off | OQ-02 |
| No budget or timeline | Planning cannot start | OQ-44 |
| No escalation or referral rules | BR-019 is empty | OQ-09 |

## 10. Risks Identified in Analysis

The risk register is in `objective.md` §15 (RK-01 to RK-15). Analysis confirmed all fifteen and added no new risk. The three that most threaten a successful outcome are:

1. **RK-06** — benefits cannot be demonstrated without baselines and targets.
2. **RK-01 / RK-15** — document quality limits accuracy, and a missed discrepancy may be trusted as "checked".
3. **RK-04** — data-handling permission is unresolved and could change the solution approach.

## 11. Scope Check

| Test | Result |
|---|---|
| Does every Must requirement trace to a stated challenge or to the Human Oversight clause? | Yes, except BRQ-12 and BRQ-13, which are operating necessities marked [A] |
| Is any requirement present only because it is technically interesting? | FR-020 (timeline) and FR-056 (notifications) are conveniences; rated Could and listed as PC-05 |
| Has anything been added beyond the Proposal? | Yes — PC-01 to PC-06, each recorded for approval rather than absorbed |
| Has anything in the Proposal been left out? | No |
