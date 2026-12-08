# Business Rules

| Item | Detail |
|---|---|
| Project | AI-Assisted Insurance Claims Investigation & Assessment System |
| Document | `business_rules.md` — Stage 2 deliverable |
| Version | 1.0 — Draft for Client Review |
| Date | 2026-12-08 |
| Lead | Business Analyst, with Client Representative and QA Lead |
| Related | `SRS.md` §7, `to_be_workflow.md`, `open_questions.md` |

Tags: **[C]** confirmed in source documents · **[D]** derived directly from a confirmed statement · **[A]** assumption · **[R]** recommendation · **[Q]** open question.

> Only BR-001 and BR-002 are stated by the Client's documents. Every other rule is derived, assumed or recommended and **needs Client confirmation** before it is built. The Client has supplied no claim-assessment rules (checklists, thresholds, escalation conditions); the System must hold these as configuration, to be filled with the Client's content.

---

## 1. Human Oversight Rules

| ID | Rule | Status | Enforced by |
|---|---|---|---|
| BR-001 | The System shall not approve, reject or repudiate a claim, and shall hold no field or status that represents a claim decision. | [C] | FR-041, FR-005 |
| BR-002 | All findings and generated reports shall be reviewed by an authorised employee before they are used. | [C] | FR-027, FR-044, FR-046 |
| BR-003 | Every system-generated finding shall be dispositioned by a person (confirmed, dismissed or marked for clarification) before a report on the case can be submitted for review. | [D] from BR-002 | FR-027, FR-044 |
| BR-012 | A policy clause presented by the System is a prompt for review. Whether it applies is recorded by a person. | [D] from BR-001 | FR-031, FR-033 |
| BR-022 | Content produced by the System shall be visibly distinguishable from content entered or confirmed by a person. | [R] | FR-057 |

## 2. Approval and Review Rules

| ID | Rule | Status | Enforced by |
|---|---|---|---|
| BR-004 | The author of a report shall not approve that report. | [A] | FR-047 |
| BR-005 | Only a user whose role carries approval authority shall approve a report. Assumed: Senior Claims Manager. | [A] — OQ-07 | FR-046, FR-051 |
| BR-016 | A report is marked "Draft — pending human review" until it is approved. Only an approved report can be exported as final. | [A] | FR-041, FR-043 |
| BR-017 | A returned report goes back to its author with the reviewer's comments. Resubmission creates a new version; earlier versions and comments are kept. | [D] from CH-8 | FR-042, FR-045 |

## 3. Evidence and Data Rules

| ID | Rule | Status | Enforced by |
|---|---|---|---|
| BR-006 | Every extracted value and every system-generated finding shall reference the document and page it was taken from. A report statement with no supporting evidence shall be labelled as unsupported. | [D] from "better evidence traceability" | FR-016, FR-026, FR-039 |
| BR-011 | When a user corrects an extracted value, the original value, the new value, the user and the time are retained. | [D] | FR-018 |
| BR-015 | A value marked low-confidence shall be confirmed or corrected by a user before it appears, unmarked, in an approved report. | [R] | FR-017, FR-018, FR-044 |
| BR-010 | Dismissing a finding requires a recorded reason. | [A] | FR-027 |

## 4. Validation and Document Rules

| ID | Rule | Status | Enforced by |
|---|---|---|---|
| BR-007 | A case cannot be created without a claim reference number, the insurer and a policy number. | [A] — OQ-31 | FR-001 |
| BR-008 | The documents required for a case are defined by a checklist chosen by claim type and, where they differ, by insurer. | [A] — checklist content is [Q] OQ-18 | FR-021, FR-054 |
| BR-009 | A required document or field can be waived or marked not applicable only by a permitted role and only with a recorded reason. | [A] — OQ-24 | FR-023 |
| BR-025 | A document flagged illegible does not satisfy a checklist item until a user confirms its type. | [R] | FR-010, FR-021 |
| BR-013 | The policy version applied to a case is the one in force for the insured on the date of admission. | [A] — OQ-22 | FR-030, FR-032 |

## 5. Access Rules

| ID | Rule | Status | Enforced by |
|---|---|---|---|
| BR-014 | A user can open only cases assigned to them or, where the role allows, cases of their team. | [A] — OQ-39 | FR-051 |
| BR-021 | Access to personal and health information is limited to users who need it for their role. | [A] — expected legal obligation, OQ-35 | FR-051, NFR-003 |
| BR-020 | Every action that creates, changes, views-for-export or approves case information is recorded in the audit trail. | [D] | FR-052 |

## 6. Exception-Handling Rules

| ID | Rule | Status | Enforced by |
|---|---|---|---|
| BR-018 | When documents are added after analysis, the analysis is repeated and affected findings are reopened. If the report is already approved, a user with approval authority must reopen the case first. | [A] — OQ-29 | FR-011, FR-005, FR-058 |
| BR-023 | Requests for information to hospitals, claimants or insurers are sent by employees through existing channels. The System does not communicate with external parties. | [A] — OQ-11 | FR-035, FR-036 |
| BR-024 | A change to a checklist, template or check definition applies to cases created after the change. Existing cases keep the version they started with. | [A] | FR-054 |

## 7. Escalation Rules

| ID | Rule | Status | Enforced by |
|---|---|---|---|
| BR-019 | Cases meeting the Client's escalation or investigation-referral conditions are referred by a Senior Claims Manager to an Investigation Officer. **The conditions have not been provided.** Until they are, referral is a manual decision and the System applies no automatic escalation. | [Q] — OQ-09 | FR-004 |

## 8. Rules the Client Must Supply

These are needed as configuration content. Nothing has been invented for them.

| Needed | Question |
|---|---|
| Required-document checklist for each claim type and insurer | OQ-18 |
| Data fields that matter for each document type | OQ-19 |
| Cross-document checks that assessors perform today | OQ-20 |
| Policy clause categories to be surfaced (for example waiting periods, exclusions, sub-limits) | OQ-21 |
| Internal guidelines | OQ-23 |
| Investigation-referral and escalation conditions | OQ-09 |
| Who may waive requirements | OQ-24 |
| Who may approve which report | OQ-07 |

## 9. Candidate Consistency Checks (illustrative) [R]

Examples to start the discussion under OQ-20. They are **not** confirmed requirements.

| Check | Compares |
|---|---|
| Patient identity | Name, age, gender across claim form, discharge summary, bills, policy |
| Policy identity | Policy number and insured name across claim form and policy |
| Hospital identity | Hospital name across bills, discharge summary, claim form |
| Admission and discharge dates | Dates across claim form, discharge summary, bills |
| Length of stay | Days billed against admission-to-discharge duration |
| Diagnosis | Diagnosis across claim form, discharge summary, medical reports |
| Bill arithmetic | Sum of line items against stated bill total |
| Claimed amount | Amount on claim form against bill totals |
| Policy period | Admission date against policy start and end dates |
| Document dates | Prescription and report dates against the hospitalisation period |
