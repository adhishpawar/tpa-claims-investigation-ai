# Proposed Business Workflow (To-Be)

| Item | Detail |
|---|---|
| Project | AI-Assisted Insurance Claims Investigation & Assessment System |
| Document | `to_be_workflow.md` — Stage 2 deliverable |
| Version | 1.0 — Draft for Client Review |
| Date | 2026-12-08 |
| Lead | Business Analyst, with Solution Architect and QA Lead |
| Related | `as_is_workflow.md`, `use_cases.md`, `business_rules.md` |

Tags: **[C]** confirmed · **[A]** assumption · **[R]** recommendation · **[Q]** open question.

> This workflow is a **proposal** [R]. It keeps the Client's existing sequence of work and changes who does the reading, collating and drafting. It depends on the role assumptions in `user_roles_and_responsibilities.md`.

---

## 1. Design Principles

1. **The System prepares; people decide.** Every finding is confirmed or dismissed by a person. No claim decision exists in the System. [C]
2. **Show the source.** Every value and finding opens the document and page it came from. [C] (evidence traceability)
3. **Say when unsure.** Unreadable or low-confidence content is marked, not guessed. [R]
4. **Fit the current process.** The System sits beside existing systems and channels. [A]

## 1A. Delivery Approach — Human in the Loop from Start to End (decided 2026-12-10, DEC-03 / DEC-04)

The System is an **interactive workflow application, not a one-click tool**. Every step of the workflow below follows the same pattern:

| Step | What happens | Who leads |
|---|---|---|
| 1. Digitise | The Client's current process is reproduced in the System as it runs today | Project team with SMEs |
| 2. Identify AI opportunities | Steps that AI can automate or make faster are selected from the digitised process | Project team with SMEs |
| 3. AI prepares | AI gathers and arranges what the employee needs: documents, extracted facts, gaps, discrepancies, clauses, evidence | AI service |
| 4. Joint walkthrough | The employee and the AI go through the case together. The employee accepts, corrects or rejects each item and writes every comment and conclusion. AI then formats the reviewed draft into the template | Employee (decides); AI (assists, formats) |

Steps 1 and 2 shape the product. Steps 3 and 4 repeat for every case. The Investigation Officer's flow (TB-11) is the primary target for AI assistance.

## 2. Proposed Workflow

| Step | Activity | Actor | System responsibility | Human decision point | Use case |
|---|---|---|---|---|---|
| TB-1 | Create a claim case and upload the documents received | Processing Executive | Validate files; warn on duplicate claim reference; store documents | — | UC-01 |
| TB-2 | Documents are read, and each is given a document type | System | Classify documents; flag illegible pages and duplicates; show progress | — | UC-01, UC-02 |
| TB-3 | Check and correct document types | Processing Executive | Show classification and confidence; record corrections | Is each document correctly identified? | UC-02 |
| TB-4 | Review completeness | Processing Executive / Assessor | Compare documents and fields with the required checklist; list what is missing | Is a missing item truly required, or can it be waived with a reason? | UC-04 |
| TB-5 | Record and follow up requests for additional information (if PC-01 approved) | Processing Executive / Assessor | Keep a register of open requests; draft query text | What to ask, and of whom. Sending is done outside the System | UC-07 |
| TB-6 | Review the consolidated claim summary | Assessor, Medical Reviewer | Present extracted medical, financial and policy information with evidence links; mark low-confidence values | Confirm or correct values | UC-03 |
| TB-7 | Review discrepancies | Assessor, Medical Reviewer | Run consistency checks; present each finding with the conflicting values and their sources | Confirm, dismiss with reason, or mark for clarification | UC-05 |
| TB-8 | Review applicable policy conditions | Assessor | Link the policy; present potentially relevant clauses with their text and location; run date checks | Whether each clause applies; remarks | UC-06 |
| TB-9 | Refer for investigation where required | Senior Claims Manager | Record referral and reassign | Whether the claim needs investigation | UC-12 |
| TB-10 | Prepare the Claim Assessment Note | Assessor | Generate a draft from the template using confirmed data, findings and clause determinations, with evidence citations | All wording; edits as needed | UC-08 |
| TB-11 | Prepare the Investigation Report (referred cases) | Investigation Officer | Generate a draft from the template | All wording; investigation conclusions | UC-09 |
| TB-12 | Submit for review | Author | Check that every finding has been dispositioned; block submission otherwise | — | UC-10 |
| TB-13 | Review the report | Senior Claims Manager | Show report alongside evidence; record comments | Return for correction, or approve the report | UC-10 |
| TB-14 | Correct and resubmit | Author | Keep versions and comment history | — | UC-10 |
| TB-15 | Export the approved report | Author / Manager | Produce the final document with approver and date | — | UC-10 |
| TB-16 | Close the case | Senior Claims Manager | Make the case read-only; retain per policy | — | UC-16 |

After TB-15 the approved report is used, outside the System, by authorised employees to decide the claim. [A]

```
 TB-1 Create case, upload
        │
        ▼
 TB-2 System reads + classifies ──► TB-3 Human checks document types
        │
        ▼
 TB-4 Completeness ──(gaps)──► TB-5 Information request ──► new documents ──┐
        │                                                                  │
        ▼                                                                  │
 TB-6 Consolidated summary  ◄──────────────(re-analysis, UC-11)────────────┘
        │
        ▼
 TB-7 Discrepancies ──► TB-8 Policy conditions
        │
        ├──(referred)──► TB-9 ──► TB-11 Investigation Report ──┐
        ▼                                                      │
 TB-10 Claim Assessment Note ──────────────────────────────────┤
                                                               ▼
                                            TB-12 Submit ──► TB-13 Review
                                                   ▲               │
                                                   │   returned    │ approved
                                              TB-14 Correct ◄──────┤
                                                                   ▼
                                                  TB-15 Export ──► TB-16 Close
```

## 3. Case Status Model (proposed) [R]

| Status | Meaning | Entered when |
|---|---|---|
| New | Case created; no documents processed | Case creation |
| Processing | Documents are being read | Upload |
| Under Assessment | Information available for review | Processing complete |
| Awaiting Information | An information request is open and work is paused | User sets it |
| Under Investigation | Referred to an Investigation Officer | Referral |
| Report in Draft | A report draft exists | Draft generated |
| Under Review | Report submitted to the reviewer | Submission |
| Returned for Correction | Reviewer returned the report | Return |
| Report Approved | Reviewer signed off the report | Approval |
| Closed | No further work; read-only | Closure |

> **"Report Approved" describes the report, never the claim.** The System holds no status that represents a claim being approved, rejected or repudiated (BR-001).

## 4. Division of Responsibility

| The System does | People do |
|---|---|
| Stores and displays documents | Decide what was received and upload it |
| Proposes document types | Confirm or correct them |
| Extracts values and links them to sources | Confirm or correct them |
| Lists missing documents and fields | Decide what is really required; obtain it |
| Lists potential discrepancies | Judge whether each is real and what it means |
| Presents potentially relevant clauses | Decide whether each applies |
| Drafts the report from confirmed material | Own the wording and conclusions |
| Enforces the review steps and records history | Review, return, approve |
| — | **Decide the claim (outside the System)** |

## 5. Exceptions and Alternative Paths

| ID | Situation | Handling | Reference |
|---|---|---|---|
| EX-01 | A file cannot be accepted (wrong format, too large, corrupt, password-protected) | File is rejected with the reason; other files proceed | FR-007 |
| EX-02 | A document or page cannot be read reliably | Flagged as illegible; it does not satisfy the checklist until a user confirms its type; user may obtain a better copy | FR-010, BR-025 |
| EX-03 | Document type cannot be determined | Marked "Unclassified" for the user to assign | FR-008 |
| EX-04 | Automated processing fails or times out | Status shows the failure; user can retry; user can continue working manually with the documents | FR-013 |
| EX-05 | The same document is uploaded twice | Flagged as a duplicate; user chooses to keep or remove | FR-009 |
| EX-06 | Claim reference already exists | Warning shown; user opens the existing case or continues with a reason | FR-002 |
| EX-07 | No policy document is available for the case | Policy review is marked "policy not available"; recorded as a missing item; clause identification is not performed | FR-030 |
| EX-08 | New documents arrive after analysis | Added as supplementary; re-analysis runs; affected findings are reopened; prior dispositions are kept in history | FR-011, BR-018 |
| EX-09 | New documents arrive after the report is approved | A Senior Claims Manager reopens the case; a new report version is produced and reviewed | BR-018 |
| EX-10 | Reviewer returns the report | Case returns to the author with comments; resubmission creates a new version | FR-045, BR-017 |
| EX-11 | Author tries to submit with unresolved findings | Submission is blocked and the unresolved items are listed | FR-044, BR-003 |
| EX-12 | Assigned user is unavailable | Senior Claims Manager reassigns the case | FR-004 |
| EX-13 | An extracted value is wrong | User corrects it; the original is kept; dependent checks re-run | FR-018, BR-011 |
| EX-14 | The claim meets an escalation condition | Not defined — escalation conditions have not been provided | BR-019, OQ-09 |
| EX-15 | A document is in a language the System does not support | Flagged as unsupported; handled manually | NFR-019, OQ-17 |

## 6. How the To-Be Workflow Addresses Each Challenge

| Challenge | As-Is step | To-Be step | Change |
|---|---|---|---|
| CH-1 Manual examination | AS-3, AS-5, AS-6 | TB-2, TB-6 | Documents read and summarised by the System; people verify |
| CH-2 Scattered information | AS-5 to AS-9 | TB-6 | One consolidated summary |
| CH-3 Repeated verification | AS-9, AS-15 | TB-6, TB-13 | Evidence link beside each value; reviewer sees the same evidence |
| CH-4 Policy clause identification | AS-7, AS-8 | TB-8 | Relevant clauses presented with location |
| CH-5 Missing information and inconsistencies | AS-4, AS-9 | TB-4, TB-7 | Checklist comparison and consistency checks |
| CH-6 Dependence on experienced staff | several | TB-4, TB-7, TB-8 | Checks an expert would perform are run for every case — extent of benefit unproven [A] |
| CH-7 Manual report preparation | AS-12, AS-13 | TB-10, TB-11 | Draft generated from a template |
| CH-8 Corrections during review | AS-15 | TB-12 to TB-14 | Submission gate, consistent structure, tracked comments |

## 7. Points Requiring Client Confirmation

| Ref | Point |
|---|---|
| OQ-06 | Whether the step-to-role allocation matches reality |
| OQ-09 | Referral and escalation triggers (TB-9, EX-14) |
| OQ-11 / PC-01 | Whether TB-5 is wanted |
| OQ-12 / PC-06 | Whether review and sign-off (TB-12 to TB-14) happen inside the System |
| OQ-13 | Whether every claim follows this workflow or only selected claims |
| OQ-29 | Rules for reopening after approval (EX-09) |
