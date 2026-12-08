# Open Questions, Assumptions and Pending Decisions

| Item | Detail |
|---|---|
| Project | AI-Assisted Insurance Claims Investigation & Assessment System |
| Document | `open_questions.md` — Stage 2 deliverable (maintained through Stage 4) |
| Version | 1.0 — Draft for Client Review |
| Date | 2026-12-08 |
| Owner | Project Manager |
| Related | All project documents |

> **Status update 2026-12-10:** the project owner answered OQ-01, OQ-02 (in part), OQ-03, OQ-06 (in part), OQ-10 and OQ-13, and set the method for OQ-04/OQ-05 — see `decision_log.md`. The remaining working assumptions are accepted as the project baseline (DEC-09) but still need Client confirmation via `client-inputs/client_information_request.md`. Where the team needed a working position in order to proceed, it is shown in the "Working assumption" column and must not be read as an answer.

Priority: **B** = blocks design or acceptance · **H** = high · **M** = medium.

---

## 1. Business and Scope

| ID | Question | Why it matters | Working assumption | Priority |
|---|---|---|---|---|
| OQ-01 | Is the System for this TPA alone, or must it serve other TPAs and insurers (the Proposal's "target customers")? | Determines data separation, configuration depth and cost | **CLOSED — DEC-01:** single client | B |
| OQ-02 | Who is the project sponsor? Who approves requirements and who accepts the System? | Nothing can be approved without named approvers | **PARTLY ANSWERED — DEC-02:** no sponsor; project owner decides; acceptance authority still open | B |
| OQ-03 | Is reducing dependence on experienced employees an objective to be measured? If so, how? | BO-08 has no outcome in the Proposal | **CLOSED — DEC-03:** BO-08 revised (any employee, interactive human-in-the-loop) | M |
| OQ-04 | What are the current baselines: effort per claim, time to report, report return rate? | Success cannot be shown without them | **Method decided — DEC-04:** from SME process study | B |
| OQ-05 | What improvement targets are expected for each outcome in the Proposal? | Acceptance criteria for benefits | **Method decided — DEC-05:** from client working flow | B |
| OQ-13 | Will every claim pass through the System, or only some (for example complex or high-value claims)? | Volume, workflow, adoption | **CLOSED — DEC-06:** all health claims | H |

## 2. Users and Workflow

| ID | Question | Why it matters | Working assumption | Priority |
|---|---|---|---|---|
| OQ-06 | What does each of the five roles do today, and where are the hand-offs? Can one person hold several roles? | Roles, permissions, workflow | **PARTLY ANSWERED — DEC-07:** role-based workflows + RBAC; wave 1 = R-CPE, R-CA, R-MR, R-CIO; duties from SME study | B |
| OQ-07 | Who may approve each report type? Does the Medical Reviewer sign off separately? How many review levels are there? | Approval rules | Senior Claims Manager approves; one level | B |
| OQ-08 | Are both cashless and reimbursement claims in scope? Do they differ in documents and process? | Checklists, workflow | A-11: both | H |
| OQ-09 | What triggers referral for investigation or escalation? Does investigation include field work, and how is field evidence recorded? | BR-019; Investigation Report content | Manual referral; no automatic escalation | H |
| OQ-10 | May the System suggest a claim outcome or payable amount for a person to accept, or must it present findings only? | Boundary of the Human Oversight clause | **CLOSED — DEC-04:** findings and drafting only; employee finalises | B |
| OQ-11 | Should the System track requests for additional information? Should it send them? | PC-01; BR-023 | Track only; no sending | H |
| OQ-12 | Must review and sign-off of reports take place inside the System? | PC-06 | Yes | H |

## 3. Documents and Data

| ID | Question | Why it matters | Working assumption | Priority |
|---|---|---|---|---|
| OQ-14 | How do claim documents reach the team (email, portal, paper, existing system)? In what file formats and sizes? | Intake design; file validation limits | A-04: user upload of PDF and image files | B |
| OQ-15 | How many claims per day and month? How many documents and pages per claim, typical and maximum? | Capacity, performance targets | None | B |
| OQ-16 | What share of documents is scanned, photographed or handwritten? | Accuracy risk RK-01 | A-05: mixed | H |
| OQ-17 | Which languages appear in claim documents? | NFR-019; RK-14 | Mainly English | H |
| OQ-18 | What is the required-document checklist for each claim type and insurer? | BR-008; completeness check | Client will supply | B |
| OQ-19 | Which data fields matter in each document type? Does "investigation reports" mean diagnostic test reports, field investigation reports, or both? | Extraction scope | Diagnostic reports | B |
| OQ-20 | Which cross-document checks do assessors perform today? | Discrepancy checks | Illustrative list in `business_rules.md` §9 | B |

## 4. Policy and Rules

| ID | Question | Why it matters | Working assumption | Priority |
|---|---|---|---|---|
| OQ-21 | Which insurers and policy products are in scope first? Can policy wordings be supplied? Which kinds of clause should be surfaced? | Policy features; RK-05 | Client will supply | B |
| OQ-22 | How is the policy version applicable to a claim determined? Is the policy schedule supplied with each claim? | BR-013 | Version in force at admission date | H |
| OQ-23 | What internal guidelines exist, in what form, how often do they change, and who maintains them? | PC-02; library ownership | Documents supplied by the Client | H |
| OQ-24 | Can a required document be waived? By whom? | BR-009 | Assessor or above, with reason | M |

## 5. Reports

| ID | Question | Why it matters | Working assumption | Priority |
|---|---|---|---|---|
| OQ-25 | What are the current formats of the claim assessment note and investigation report? Do they differ by insurer? | Templates | Client will supply; one template per report type | B |
| OQ-26 | Who receives the final reports (internal only, insurers)? In what file format and by what channel? | Export; possible integration | Internal; exported file | H |
| OQ-27 | Are the Claim Assessment Note and the Investigation Report the only outputs required? Desk research found up to 11 assessment/report categories and 10 investigation types in common practice (`research/investigation_report_survey.md` §3) | Scope | A-14: yes | H |
| OQ-28 | How does report review work today, and what are the usual reasons for returning a report? | Whether the System actually reduces rework | None | H |
| OQ-29 | Can a report be changed after approval? Who may reopen a case? What should happen to a report that is under review when new documents arrive for the case? | BR-018; FR-011 | Reopening by Senior Claims Manager. No rule is assumed for documents arriving during review | M |

## 6. Integrations

| ID | Question | Why it matters | Working assumption | Priority |
|---|---|---|---|---|
| OQ-30 | Which systems are used in claim assessment today? Is integration expected in the first release? | RK-11 | Stand-alone | B |
| OQ-31 | Where does the claim reference number originate? Can claim details be provided electronically? | BR-007; duplicate entry | Typed by the user | H |
| OQ-32 | Is there a corporate identity provider or single sign-on that must be used? | Authentication | System-managed accounts unless told otherwise | H |
| OQ-33 | Where are claim documents stored today? | Intake | Not integrated | M |
| OQ-34 | Must approved reports be sent to another system automatically? | Output integration | No | M |

## 7. Security, Privacy and Compliance

| ID | Question | Why it matters | Working assumption | Priority |
|---|---|---|---|---|
| OQ-35 | Which legal and regulatory obligations apply (data protection, IRDAI, insurer contracts), including data residency? | C-02; NFR-004 | Data kept in India; obligations to be advised by Client compliance | B |
| OQ-36 | Is processing of claim data by third-party AI or document-reading services permitted, and on what conditions? | Feasibility of the core capability | A-12: permitted with safeguards | B |
| OQ-37 | Where must the System be hosted (Client premises, Client cloud, Service Provider cloud)? | Infrastructure, cost | None | B |
| OQ-38 | How long must claim documents, reports and audit records be kept, and how must they be disposed of? | NFR-012, NFR-018 | None | H |
| OQ-39 | Must case visibility be segregated by team, insurer or location? May administrators see claim content? | BR-014 | By assignment and team; administrators do not see content | H |

## 8. Non-Functional Expectations

| ID | Question | Why it matters | Working assumption | Priority |
|---|---|---|---|---|
| OQ-40 | How many users per role, how many at once, at which locations and working hours? | Capacity, availability | None | H |
| OQ-41 | How quickly must a claim's documents be processed? What availability is expected? Are there turnaround commitments to insurers or regulatory timelines the System must support? | NFR-006, NFR-009 | Proposed targets in `SRS.md` §11, unconfirmed | B |
| OQ-42 | What accuracy is expected of extraction, classification and discrepancy detection? Who provides and verifies the validation set? | NFR-013; acceptance | Thresholds to be agreed on real samples | B |

## 9. Project and Delivery

| ID | Question | Why it matters | Working assumption | Priority |
|---|---|---|---|---|
| OQ-43 | Is a pilot or phased roll-out expected (by team, insurer or claim type)? | Release planning | None | M |
| OQ-44 | What are the budget, timeline and release expectations? | Planning | None | B |
| OQ-45 | Who carries out user acceptance testing and who is the acceptance authority? | Acceptance | None | H |
| OQ-46 | What training and post-go-live support are expected? | Scope of later phases | None | M |

**Count:** 46 questions (4 closed, 2 partly answered — see `decision_log.md`), of which 21 are rated **B** (blocking), 18 **H** and 7 **M**.

---

## 10. Assumption Register

Full wording is in `objective.md` §12.

| ID | Assumption (short) | Would be invalidated by |
|---|---|---|
| A-01 | Single client | OQ-01 |
| A-02 | Health claims only | — |
| A-03 | Internal users only | OQ-26 |
| A-04 | Documents uploaded by users | OQ-14, OQ-30, OQ-33 |
| A-05 | Mainly English; mixed digital, scanned and handwritten | OQ-16, OQ-17 |
| A-06 | Client supplies wordings, guidelines, checklists, templates | OQ-18, OQ-21, OQ-23, OQ-25 |
| A-07 | Client supplies sample claim files | OQ-42 |
| A-08 | Decisions stay in existing systems | OQ-10, OQ-34 |
| A-09 | Five roles are distinct; administrator needed | OQ-06 |
| A-10 | Web application on Client devices | OQ-37, OQ-40 |
| A-11 | Cashless and reimbursement both in scope | OQ-08 |
| A-12 | AI-based processing permitted with safeguards | OQ-36 |
| A-13 | External communication stays on existing channels | OQ-11 |
| A-14 | Two report types | OQ-27 |

## 11. Pending Client Decisions

| ID | Decision | Related |
|---|---|---|
| PC-01 | Approve or reject the information-request register (FR-035, FR-036) | OQ-11 |
| PC-02 | Approve or reject internal guidelines in the reference library | OQ-23 |
| PC-03 | Approve or reject the Administrator and Auditor roles | OQ-06 |
| PC-04 | Approve or reject the operational metrics report (FR-055) | OQ-04 |
| PC-05 | Approve or reject the claim event timeline (FR-020) and notifications (FR-056) | — |
| PC-06 | Approve or reject in-system review and sign-off (FR-044 to FR-048) | OQ-12 |
| PD-01 | Confirm the MoSCoW priorities proposed in `SRS.md` | — |
| PD-02 | Confirm or replace the proposed non-functional targets in `SRS.md` §11 | OQ-41, OQ-42 |
| PD-03 | Confirm the business rules marked [A] and [R] in `business_rules.md` | — |
| PD-04 | Sign off `BRD.md` and `SRS.md` | OQ-02 |

## 12. What Blocks Progress to Design

The requirement documents are complete as far as the source documents allow. The following must be settled before detailed technical design starts:

1. **Approvers named** — OQ-02.
2. **Scope boundary** — OQ-01, OQ-10, and decisions PC-01 to PC-06.
3. **Data handling permitted** — OQ-35, OQ-36, OQ-37.
4. **Client content supplied** — sample claim files, checklists, policy wordings, report formats (OQ-18 to OQ-21, OQ-25).
5. **Measurable targets** — OQ-04, OQ-05, OQ-15, OQ-41, OQ-42.
6. **Roles and approvals** — OQ-06, OQ-07.
7. **Integration position** — OQ-30.
8. **Commercial frame** — OQ-44.
