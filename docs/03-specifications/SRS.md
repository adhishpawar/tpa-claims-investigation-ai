# Software Requirements Specification (SRS / FRD)

| Item | Detail |
|---|---|
| Project | AI-Assisted Insurance Claims Investigation & Assessment System |
| Document | `SRS.md` — Stage 3 deliverable |
| Version | 1.1 — Draft for Client Review |
| Date | 2026-12-10 |
| Prepared by | Business Analyst and Solution Architect; reviewed by QA Lead; consolidated by Project Manager |
| Status | Internally reviewed; updated with project-owner decisions (`decision_log.md`); **not approved by the Client** |
| Related | `BRD.md`, `use_cases.md`, `acceptance_criteria.md`, `requirements_traceability_matrix.md` |

Tags: **[C]** confirmed in source documents · **[D]** derived from a confirmed statement · **[A]** assumption · **[R]** recommendation · **[Q]** open question.

> This specification states **what** the System must do. It does not choose technology, architecture or design. Requirements tagged [A] or [R], and every value marked "proposed", are subject to Client confirmation.

---

## 1. System Overview

The System is an **interactive workflow application with a human in the loop from start to end**, not a one-click tool (DEC-03). It serves one client, a single TPA (DEC-01), and every health claim the Client handles (DEC-06). It has three parts: a user interface, a backend and an AI service. No technology has been chosen (DEC-08).

The System is a workspace for the Client's claims assessment and investigation staff. For each health insurance claim it stores the claim documents, identifies and reads them, presents the key information in one consolidated view linked to the source documents, lists missing items and potential inconsistencies, presents potentially relevant policy conditions, and produces structured draft reports. People confirm, correct, judge and sign off. The System takes no claim decision.

## 2. System Scope

**Client and claims:** one TPA client (DEC-01); all health claims, with no subset or pilot filter (DEC-06).

**In scope:** case management; document intake and classification; extraction and consolidation; completeness checking; discrepancy identification; policy condition review; information-request tracking (proposed, PC-01); report drafting; report review and sign-off (PC-06); administration; access control; audit.

**Out of scope:** claim approval, rejection or repudiation; recommendation of a decision or payable amount; payment; fraud scoring; access by external parties; outbound communication; replacement of existing claim systems; integration with other systems in the first release; non-health insurance. See `objective.md` §9 (X-1 to X-11).

## 3. User Roles

| Role ID | Role | Summary of access |
|---|---|---|
| R-CPE | Claims Processing Executive | Creates cases, uploads and classifies documents, reviews completeness |
| R-CA | Claims Assessor | Works assigned cases end to end; authors the Claim Assessment Note |
| R-MR | Medical Reviewer | Reviews medical information and medical findings on assigned cases |
| R-CIO | Claims Investigation Officer | Works referred cases; authors the Investigation Report |
| R-SCM | Senior Claims Manager | Assigns, refers, reviews, approves, reopens, closes; views metrics |
| R-ADM | System Administrator | Manages users and configuration [R] |
| R-AUD | Auditor | Read-only access to cases and audit records [R] |

**Role phasing (DEC-07, DEC-10).** The System provides role-based workflows together with role-based access control.

| Wave | Roles | Note |
|---|---|---|
| Wave 1 | R-CPE, R-CA, R-MR | Documents, verification, gap identification, then the Claim Assessment Note with AI in the loop |
| Wave 1 — primary AI role | R-CIO | Investigation Report; heaviest use of AI assistance |
| Wave 1 — oversight | R-SCM | Assignment, referral, review, approval, manager waivers, closure and reopening |
| Deferred | R-ADM, R-AUD | FR-049, FR-053 and FR-054 stay specified; their actor is unconfirmed until these roles are designed |

Detailed profiles and the permission matrix are in `user_roles_and_responsibilities.md`. Duties within wave 1 will be confirmed through the SME process study (OQ-06); report approval authority remains subject to OQ-07.

## 4. Functional Requirements

Priority: **M** Must · **S** Should · **C** Could (proposed, PD-01).

### 4.1 Case Management

| ID | Requirement | Pri | Status |
|---|---|---|---|
| FR-001 | The System shall allow a permitted user to create a claim case by entering a claim reference number, insurer, policy number and claim type, and optionally patient name and hospital name. It shall refuse creation when a mandatory item is absent (BR-007). | M | [A] |
| FR-002 | When a user enters a claim reference number that already exists for the same insurer, the System shall warn the user, offer to open the existing case, and allow creation to continue only after the user records a reason. | S | [R] |
| FR-003 | The System shall let a user list the cases they are permitted to see and search or filter them by claim reference, policy number, patient name, insurer, status, assignee and creation date. | M | [A] |
| FR-004 | The System shall allow a Senior Claims Manager to assign a case to a user, reassign it, and refer it to a Claims Investigation Officer, recording who did so and when. | M | [A] |
| FR-005 | The System shall hold exactly one status for each case, drawn from the status model in §7.1, shall change status only through the transitions defined there, and shall record every change. No status shall represent a claim decision (BR-001). | M | [A] |

### 4.2 Document Intake

| ID | Requirement | Pri | Status |
|---|---|---|---|
| FR-006 | The System shall allow a permitted user to upload one or more files to a case in a single action. | M | [A] |
| FR-007 | The System shall validate each uploaded file against the permitted formats and size limit, and shall check that it opens and is not password-protected. A file that fails shall be rejected with its name and the reason, without preventing acceptance of the other files. | M | [A] |
| FR-008 | The System shall assign each accepted document a document type from the configured list, or "Unclassified" when it cannot determine one, shall show an indication of confidence, and shall allow a permitted user to change the type. | M | [D] |
| FR-009 | The System shall flag a document that is identical to another document already in the same case and let the user keep or remove it. | S | [R] |
| FR-010 | The System shall flag any document or page whose content it cannot read reliably, identifying the affected pages. | M | [R] |
| FR-011 | The System shall allow documents to be added to a case after analysis, shall mark them as supplementary with their upload date, shall repeat the analysis, and shall reopen findings affected by the new information while retaining earlier dispositions in history (BR-018). | M | [A] |
| FR-012 | The System shall display any document of a case within the application, with page navigation and zoom, without requiring the file to be downloaded. | M | [D] |
| FR-013 | The System shall show the processing state of each document (queued, in progress, complete, failed), shall let the user retry a failed document, and shall leave the case usable for manual work when processing fails. | M | [R] |

### 4.3 Extraction and Consolidation

| ID | Requirement | Pri | Status |
|---|---|---|---|
| FR-014 | The System shall extract, from each classified document, the data fields configured for that document type. | M | [C] |
| FR-015 | The System shall present a Consolidated Claim Summary for each case that groups extracted information into patient, policy, hospitalisation, medical and billing sections, and shows, for a field found in more than one document, each value and its source. | M | [C] |
| FR-016 | The System shall link every extracted value to the document and page from which it was taken, and selecting the link shall open that document at that page. | M | [C] |
| FR-017 | The System shall visibly mark any extracted value whose reliability is below the configured threshold. | M | [R] |
| FR-018 | The System shall allow a permitted user to confirm or correct an extracted value. On correction it shall retain the original value, the new value, the user and the time (BR-011), and shall re-run the checks that depend on that value. | M | [D] |
| FR-019 | The System shall present hospital bill line items in a table showing description, category, quantity where present, and amount, together with the stated bill total. | M | [D] |
| FR-020 | The System shall present the dated events of a case (for example admission, procedures, discharge, bill dates) in chronological order, each linked to its source. | C | [R] PC-05 |

### 4.4 Completeness

| ID | Requirement | Pri | Status |
|---|---|---|---|
| FR-021 | The System shall compare the document types present in a case with the required-document checklist applicable to the case (BR-008) and shall list each required document as present, missing or waived. A document flagged illegible shall not count as present until a user confirms its type (BR-025). | M | [C] |
| FR-022 | The System shall list each data field configured as mandatory for which no value was found in the case documents. | M | [C] |
| FR-023 | The System shall allow a permitted role to mark a missing document or field as waived or not applicable, and shall require a reason (BR-009). | S | [A] |

### 4.5 Discrepancy Identification

| ID | Requirement | Pri | Status |
|---|---|---|---|
| FR-024 | The System shall run each check in the configured consistency-check catalogue on the case and shall create a finding for each check whose compared values do not agree under the matching rule defined for that check. | M | [C] |
| FR-025 | The System shall check that the sum of bill line items equals the stated bill total and that the amount claimed is consistent with the bill totals, and shall create a finding stating the difference when they are not. | M | [D] |
| FR-026 | The System shall present each finding with its type, a plain-language description, the values compared, and an evidence link for each value (BR-006). | M | [C] |
| FR-027 | The System shall require each system-generated finding to be dispositioned by a permitted user as Confirmed, Dismissed or Needs Clarification, shall require a reason for Dismissed (BR-010), and shall record the user and time. | M | [C] |
| FR-028 | The System shall allow a permitted user to add a finding manually, with a description and, optionally, one or more evidence links, and shall identify it as user-entered. | M | [A] |

### 4.6 Policy Condition Review

| ID | Requirement | Pri | Status |
|---|---|---|---|
| FR-029 | The System shall maintain a reference library of policy wordings identified by insurer, product, version and effective dates, and of internal guideline documents identified by title and effective date. | M | [D]; guidelines PC-02 |
| FR-030 | The System shall allow a permitted user to link a case to the applicable policy wording, either from the case's own documents or from the reference library, and shall show "policy not available" and record a missing item when none is linked. | M | [D] |
| FR-031 | For a case with a linked policy, the System shall present the policy clauses it identifies as potentially relevant to the claim, each with its clause text, its clause reference or page, and the claim information that prompted it. | M | [C] |
| FR-032 | The System shall compare the admission date with the policy period, and with any date-based conditions configured for checking, and shall create a finding when the date falls outside the period or within a configured condition window. | M | [D] |
| FR-033 | The System shall allow a permitted user to record, for each presented clause, a determination of Applicable, Not Applicable or Needs Review, with remarks, and shall record the user and time. The System shall not record a determination itself (BR-012). | M | [D] |
| FR-034 | The System shall allow a user to search the text of the policy linked to a case and of the guideline documents, and shall show matching passages with their location. | S | [R] |

### 4.7 Information Requests (proposed — PC-01)

| ID | Requirement | Pri | Status |
|---|---|---|---|
| FR-035 | The System shall allow a permitted user to record an information request on a case, stating the addressee type (hospital, claimant, insurer, other), what is requested, and the related missing item or finding, and to update its status (Open, Received, Closed). Open requests shall be listed on the case. | S | [R] |
| FR-036 | The System shall generate draft query text from the open information requests of a case, for the user to copy and send through existing channels. The System shall not send it (BR-023). | C | [R] |

### 4.8 Report Preparation

| ID | Requirement | Pri | Status |
|---|---|---|---|
| FR-037 | The System shall generate a draft Claim Assessment Note for a case by populating the applicable template with the case's confirmed information, dispositioned findings, clause determinations and open information requests. | M | [C] |
| FR-038 | The System shall generate a draft Investigation Report for a case referred for investigation by populating the applicable template with case information, evidence reviewed, findings and the investigator's observations. | M | [C] |
| FR-039 | Each factual statement that the System places in a report shall carry a citation to its source evidence. A system-generated statement with no source shall be labelled "unsupported" (BR-006). | M | [C] |
| FR-040 | The System shall allow the author to edit any part of a draft report and shall identify which text was changed or added by the author. | M | [D] |
| FR-041 | The System shall mark every unapproved report "Draft — pending human review". The System shall not generate any statement that approves, rejects or repudiates the claim or that recommends such an outcome or a payable amount (BR-001). | M | [C] |
| FR-042 | The System shall keep every submitted version of a report, numbered in sequence, and shall let a permitted user view any earlier version. | M | [D] |
| FR-043 | The System shall allow a permitted user to export an approved report as a file carrying the claim reference, report type, version, author, approver and approval date. An unapproved report shall be exportable only with the draft marking (BR-016). | M | [A] |

### 4.9 Review and Sign-off (PC-06)

| ID | Requirement | Pri | Status |
|---|---|---|---|
| FR-044 | The System shall allow the author to submit a report for review. It shall refuse submission, and list the items concerned, while any system-generated finding on the case has no disposition (BR-003) or any low-confidence value used in the report is unconfirmed (BR-015). | M | [R] |
| FR-045 | The System shall allow the reviewer to add comments against report sections and to return the report to its author. A return shall require at least one comment. | M | [R] |
| FR-046 | The System shall allow a user with approval authority (BR-005) to approve a report, and shall record the approver's identity and the time, and set the case status to Report Approved. | M | [R] |
| FR-047 | The System shall prevent a user from approving a report of which they are the author (BR-004). | M | [A] |
| FR-048 | The System shall show the review history of a report: submissions, comments, returns and approvals, each with user and time. | M | [R] |

### 4.10 Administration, Security and Audit

| ID | Requirement | Pri | Status |
|---|---|---|---|
| FR-049 | The System shall allow an administrator to create, modify, deactivate and reactivate user accounts and to assign roles and team membership. | M | [A] |
| FR-050 | The System shall require every user to authenticate before any access, and shall deny access to deactivated accounts. | M | [A] |
| FR-051 | The System shall restrict each function and each case to the roles and users permitted by the permission matrix and BR-014, and shall refuse and log any other attempt. | M | [A] |
| FR-052 | The System shall record in an audit trail every sign-in, every creation or change of case data, every document upload and removal, every disposition, determination, submission, return, approval, export, configuration change and user-administration action, with user, time, case and the before and after values where applicable (BR-020). | M | [A] |
| FR-053 | The System shall allow permitted roles to view the audit trail filtered by case, user, action and date range, and to export the result. | M | [A] |
| FR-054 | The System shall allow an administrator to maintain document types, required-document checklists, extraction field lists, the consistency-check catalogue, policy clause categories, date-based policy conditions and report templates. Each change shall create a new version, and existing cases shall keep the version they started with (BR-024). | M | [A] |
| FR-055 | The System shall provide a report of the number of cases by status, the elapsed time between case creation, report submission and report approval, and the number of returns per report, for a chosen period. | S | [R] PC-04 |
| FR-056 | The System shall notify a user within the application when a case is assigned to them, when a report they authored is returned or approved, and when a report awaits their review. | C | [R] PC-05 |
| FR-057 | The System shall visibly distinguish content generated by the System from content entered or confirmed by a user, on screen and in draft reports (BR-022). | M | [R] |
| FR-058 | The System shall allow a Senior Claims Manager to close a case, making it read-only, and to reopen it with a recorded reason. Closed cases shall be retained and disposed of according to the configured retention period (NFR-018). | M | [A] |

## 5. Detailed Feature Descriptions

| Feature | Description | Requirements |
|---|---|---|
| F-01 Claim Case Workspace | One place per claim. A case header (claim reference, insurer, policy, status, assignee) with sections for documents, summary, completeness, findings, policy, information requests, reports and history. | FR-001 to FR-005, FR-012 |
| F-02 Document Intake | Upload, validation, classification and quality flags. The user corrects what the System gets wrong. Later documents trigger re-analysis. | FR-006 to FR-011, FR-013 |
| F-03 Consolidated Claim Summary | Key facts drawn from all documents, grouped by subject, each with source link and reliability marker; users confirm or correct. | FR-014 to FR-020 |
| F-04 Completeness Check | A checklist view showing what is present, missing or waived. | FR-021 to FR-023 |
| F-05 Findings | One list of everything needing human judgement: missing items, discrepancies, date and financial exceptions, manual findings. Each has evidence and a disposition. | FR-024 to FR-028, FR-032 |
| F-06 Policy Condition Review | Linked policy, presented clauses with location, the reviewer's determination, and search. | FR-029 to FR-034 |
| F-07 Information Requests | Register of what has been asked of whom, and draft wording. | FR-035, FR-036 |
| F-08 Report Preparation | Template-driven drafts with citations, editable, versioned, exportable. | FR-037 to FR-043 |
| F-09 Review and Sign-off | Submission gate, comments, return, approval, history. | FR-044 to FR-048 |
| F-10 Administration and Audit | Users, roles, configuration, audit trail, metrics, notifications, closure. | FR-049 to FR-058 |

## 6. Input and Output Specifications

Inputs IN-01 to IN-26 and outputs OUT-01 to OUT-12 are specified in `inputs_outputs.md`. Summary:

| Group | Items | Used by |
|---|---|---|
| Claim documents | IN-01 to IN-08, IN-19 | FR-006 to FR-014 |
| User-entered data | IN-09 to IN-18 | FR-001, FR-008, FR-018, FR-023, FR-027, FR-028, FR-033, FR-035, FR-040, FR-045 |
| Reference and configuration data | IN-20 to IN-26 | FR-029, FR-049, FR-054 |
| On-screen outputs | OUT-01 to OUT-06, OUT-09 | FR-008, FR-015, FR-021, FR-026, FR-031, FR-035, FR-048 |
| Reports | OUT-07, OUT-08 | FR-037 to FR-043 |
| Audit, metrics, notifications | OUT-10 to OUT-12 | FR-053, FR-055, FR-056 |

Permitted file formats, size limits and report export formats are not confirmed (OQ-14, OQ-26).

## 7. Business Logic

### 7.1 Case status transitions

| From | To | Triggered by |
|---|---|---|
| New | Processing | Documents uploaded |
| Processing | Under Assessment | Processing complete or user proceeds after failure |
| Under Assessment / Under Investigation | Awaiting Information | User sets, with an open information request |
| Awaiting Information | The status held before Awaiting Information | User resumes, or supplementary documents added |
| Under Assessment | Under Investigation | Referral by Senior Claims Manager |
| Under Assessment / Under Investigation | Report in Draft | Draft report generated |
| Report in Draft | Under Review | Report submitted |
| Under Review | Returned for Correction | Reviewer returns report |
| Returned for Correction | Under Review | Author resubmits |
| Under Review | Report Approved | Approver approves |
| Report Approved (Investigation Report) | Under Assessment | Investigation Report approved on a referred case; the Claim Assessment Note is prepared next *(added 2026-12-10, review of client-inputs pack)* |
| Report Approved | Closed | Senior Claims Manager closes |
| Report Approved / Closed | Under Assessment | Senior Claims Manager reopens with reason |

No other transition is permitted (FR-005).

### 7.2 Analysis sequence

1. Validate file → 2. classify → 3. extract fields → 4. build summary → 5. evaluate checklist → 6. run consistency and financial checks → 7. identify clauses and run date checks (if a policy is linked).

A failure at any step for one document shall not prevent the remaining documents from being processed (FR-013). Steps 4 to 7 are repeated when a document is added (FR-011), a document type is corrected (FR-008) or a value is corrected (FR-018).

### 7.3 Finding lifecycle

Open → Confirmed | Dismissed (reason required) | Needs Clarification. A finding returns to Open when the values it compares change. All transitions are recorded.

### 7.4 Report lifecycle

Draft → Submitted (version *n*) → Returned → Draft → Submitted (version *n*+1) → Approved. Only an Approved report is exported without the draft marking.

### 7.5 Interaction model — human in the loop (DEC-03, DEC-04)

Every case follows this pattern:

1. **AI prepares.** The AI service gathers and arranges what the employee needs: classified documents, extracted facts, gaps, discrepancies, candidate policy clauses and evidence links (FR-008 to FR-034).
2. **Joint walkthrough.** The employee goes through each item with the AI. The employee confirms, corrects or rejects each one (FR-018, FR-023, FR-027, FR-033) and writes every comment and conclusion.
3. **AI formats.** The AI service formats the reviewed content into the report template (FR-037, FR-038). Sections reserved to the author are left for the author to write (FR-041).
4. **Human finalisation.** The author submits the report, and an authorised role reviews and approves it (FR-044 to FR-048).

**Decision boundary (DEC-04; OQ-10 closed).** The System finds and drafts. It does not decide or recommend a claim outcome or a payable amount. The employee finalises every comment and conclusion.

### 7.6 Business rules

BR-001 to BR-025 are defined in `business_rules.md` and are binding on this specification. Their confirmation status is shown there.

## 8. Validation Rules

| ID | Rule | Requirement |
|---|---|---|
| VR-01 | Claim reference number, insurer and policy number are mandatory at case creation | FR-001 |
| VR-02 | Claim type must be one of the configured values | FR-001 |
| VR-03 | An uploaded file must be of a permitted format and within the size limit (values [Q] OQ-14) | FR-007 |
| VR-04 | An uploaded file must open without error and must not be password-protected | FR-007 |
| VR-05 | A corrected date must be a valid calendar date; a corrected amount must be a non-negative number | FR-018 |
| VR-06 | A reason is mandatory when dismissing a finding, waiving a checklist item, continuing past a duplicate-reference warning, or reopening a case | FR-027, FR-023, FR-002, FR-058 |
| VR-07 | A comment is mandatory when returning a report | FR-045 |
| VR-08 | A library policy wording must have insurer, product, version and effective-from date | FR-029 |
| VR-09 | A user account must have a unique identifier and at least one role | FR-049 |
| VR-10 | A checklist must contain at least one document type | FR-054 |

## 9. Exception Handling

| ID | Condition | Required behaviour | Requirement |
|---|---|---|---|
| EH-01 | File rejected at upload | Show file name and reason; continue with other files | FR-007 |
| EH-02 | Document or page unreadable | Flag; exclude from checklist satisfaction until user confirms type | FR-010, FR-021 |
| EH-03 | Document type undetermined | Set "Unclassified"; prompt user | FR-008 |
| EH-04 | Processing failure or time-out | Show "failed"; allow retry; keep case usable | FR-013 |
| EH-05 | Duplicate document | Flag; user keeps or removes | FR-009 |
| EH-06 | Duplicate claim reference | Warn; open existing or continue with reason | FR-002 |
| EH-07 | No policy linked | Show "policy not available"; record missing item; skip clause identification | FR-030 |
| EH-08 | Submission with undispositioned findings or unconfirmed low-confidence values | Refuse; list items | FR-044 |
| EH-09 | Author attempts to approve own report | Refuse; log | FR-047 |
| EH-10 | Unauthorised access attempt | Refuse; log | FR-051 |
| EH-11 | Documents added after report approval | Require reopening by Senior Claims Manager | FR-011, FR-058 |
| EH-12 | Unsupported language detected | Flag document as unsupported; manual handling | NFR-019 |
| EH-13 | Two users edit the same item at once | The second save is refused with a message; no silent overwrite | NFR-010 |

## 10. Integration Requirements

No integration is a confirmed requirement. The first release is assumed to operate stand-alone (`integration_requirements.md`). Requirements IR-01 to IR-05 in that document apply. Candidates INT-01 to INT-10 are pending Client confirmation (OQ-30 to OQ-34, OQ-36).

## 11. Non-Functional Requirements

"Proposed" values are recommendations [R] to make each requirement testable. They are **not** Client commitments (PD-02).

| ID | Area | Requirement | Target | Status |
|---|---|---|---|---|
| NFR-001 | Security | All data exchanged between users and the System, and between System components across a network, shall be encrypted in transit. | 100% of connections | [R] |
| NFR-002 | Security | All stored claim documents, extracted data, reports and backups shall be encrypted at rest. | 100% of stores | [R] |
| NFR-003 | Security | A user session shall end after a period of inactivity, and an account shall be locked after repeated failed sign-in attempts. | Proposed: 15 minutes; 5 attempts | [R] |
| NFR-004 | Privacy | The System shall be operated in compliance with the data-protection and insurance regulation applicable to the Client, and claim data shall be stored and processed only in the locations the Client permits. | To be defined by Client compliance | [Q] OQ-35 |
| NFR-005 | Privacy | Claim data shall not be sent to any service outside the Client's approved environment except under terms approved by the Client, and shall not be used to train models available to other parties. | Zero unapproved transfers | [R]; OQ-36 |
| NFR-006 | Performance | The System shall complete automated processing of a claim's documents within an agreed time of upload. | To be agreed; depends on pages per claim | [Q] OQ-15, OQ-41 |
| NFR-007 | Performance | Interactive operations (opening a case, a summary, a document page, saving a change) shall respond promptly. | Proposed: within 3 seconds for 95% of operations at expected load | [R] |
| NFR-008 | Scalability | The System shall support the Client's stated claim volume and number of concurrent users, and growth agreed with the Client, without loss of the performance targets. | To be agreed | [Q] OQ-15, OQ-40 |
| NFR-009 | Availability | The System shall be available during the Client's working hours. | To be agreed | [Q] OQ-41 |
| NFR-010 | Reliability | No accepted document, confirmed value, disposition or saved report text shall be lost as a result of a processing failure, concurrent editing or a restart. | Zero loss in test | [R] |
| NFR-011 | Reliability | Data shall be backed up, and the System shall be recoverable within agreed limits of data loss and downtime. | To be agreed | [Q] OQ-41 |
| NFR-012 | Auditability | Audit records shall not be alterable or deletable by any user, including administrators, and shall be retained for the agreed period. | No alteration possible; retention to be agreed | [R]; OQ-38 |
| NFR-013 | Accuracy | The quality of classification, extraction, discrepancy detection and clause identification shall be measured against a validation set agreed with the Client and shall meet agreed thresholds before acceptance. | Thresholds to be agreed | [Q] OQ-42 |
| NFR-014 | Traceability | Every system-generated extracted value, finding and report statement shall have a working evidence link, or be labelled unsupported. | 100% | [C] basis |
| NFR-015 | Usability | The System shall be usable in a current desktop web browser without installing software, and a trained user shall be able to complete the main workflow unaided. | Proposed: supported browsers to be agreed; unaided completion by at least 90% of trained test users | [R] |
| NFR-016 | Maintainability | Document types, checklists, field lists, checks, policy clause categories, date-based policy conditions and templates shall be changeable by an administrator without a software release. | All seven configurable | [R] |
| NFR-017 | Compatibility | The System shall accept the file formats agreed with the Client. | Proposed: PDF, JPEG, PNG, TIFF | [A]; OQ-14 |
| NFR-018 | Privacy | Case data shall be retained for the period the Client specifies and then disposed of in the manner the Client specifies. | To be agreed | [Q] OQ-38 |
| NFR-019 | Compatibility | The System shall process documents in the languages agreed with the Client and shall flag documents in other languages as unsupported. | Proposed: English | [A]; OQ-17 |
| NFR-020 | Maintainability | Processing failures shall be recorded with enough detail to diagnose them and shall be visible to support staff. | Every failure recorded | [R] |

## 12. Security Requirements

| ID | Requirement | Related |
|---|---|---|
| SEC-01 | Authentication is required for all access | FR-050 |
| SEC-02 | Access is granted by role and by case assignment or team, on a least-privilege basis | FR-051, BR-014, BR-021 |
| SEC-03 | Data is encrypted in transit and at rest | NFR-001, NFR-002 |
| SEC-04 | Sessions time out and accounts lock after repeated failures | NFR-003 |
| SEC-05 | Unauthorised attempts are refused and logged | FR-051, FR-052 |
| SEC-06 | Administrators cannot alter audit records and, by default, do not see claim content | NFR-012; OQ-39 |
| SEC-07 | Claim data leaves the approved environment only under Client-approved terms | NFR-005 |
| SEC-08 | Exported reports carry identification of who exported them and when, in the audit trail | FR-043, FR-052 |
| SEC-09 | Use of corporate single sign-on, if the Client has it | INT-05; OQ-32 |

Specific regulatory controls await OQ-35.

## 13. Audit and Logging Requirements

| ID | Requirement | Related |
|---|---|---|
| AUD-01 | The events listed in FR-052 are recorded with user, time, case and before/after values | FR-052 |
| AUD-02 | Audit records are tamper-evident and cannot be changed or deleted by users | NFR-012 |
| AUD-03 | Audit records are searchable and exportable by permitted roles | FR-053 |
| AUD-04 | System-generated content and human-entered content are distinguishable in the record | FR-057 |
| AUD-05 | Corrections retain the original value | FR-018, BR-011 |
| AUD-06 | Processing failures are logged for support | NFR-020 |
| AUD-07 | Audit records are retained for the agreed period | NFR-012; OQ-38 |

## 14. System Constraints

| ID | Constraint | Source |
|---|---|---|
| SC-C1 | The System shall take and record no claim decision | C-01, BR-001 |
| SC-C2 | Automated outputs are presented as assistance, with evidence and reliability markers | C-07 |
| SC-C3 | The System shall be usable with manual upload and export only | IR-01 |
| SC-C4 | The design shall not prevent later inbound and outbound interfaces | IR-05 |
| SC-C5 | Data location and third-party processing are limited to what the Client approves | C-02, NFR-004, NFR-005 |
| SC-C6 | Accuracy depends on input quality; the System shall flag rather than guess | C-05, FR-010, FR-017 |
| SC-C7 | Technology, hosting and architecture are not decided in this document | Engagement boundary |

## 15. Items Awaiting Client Decision

Project-owner decisions made so far are in `decision_log.md`. Items still open for the Client are listed below.

See `open_questions.md` §11 (PC-01 to PC-06, PD-01 to PD-04) and §12.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-08 | First issue for Client review |
| 1.1 | 2026-12-10 | Incorporates project-owner decisions DEC-01 to DEC-10 (`decision_log.md`). Changes: single client and all health claims (§2); interactive, human-in-the-loop interaction model added (§1, §7.5); role phasing with R-SCM in wave 1 and R-ADM / R-AUD deferred (§3); findings and drafting only, with the employee finalising (§7.5); FR-054 and NFR-016 extended to policy clause categories and date conditions (OI-04); status transition from approved Investigation Report back to assessment (§7.1, OI-02) |
