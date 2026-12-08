# Use Cases

| Item | Detail |
|---|---|
| Project | AI-Assisted Insurance Claims Investigation & Assessment System |
| Document | `use_cases.md` — Stage 3 deliverable |
| Version | 1.0 — Draft for Client Review |
| Date | 2026-12-08 |
| Prepared by | Business Analyst; reviewed by QA Lead and Solution Architect |
| Related | `SRS.md`, `to_be_workflow.md`, `acceptance_criteria.md` |

> Actors and steps follow the role assumptions in `user_roles_and_responsibilities.md`, which await Client confirmation (OQ-06, OQ-07). Use cases UC-07 and UC-10 depend on proposed changes PC-01 and PC-06.

## Use Case Index

| ID | Use case | Primary actor | Requirements |
|---|---|---|---|
| UC-01 | Create Claim Case and Upload Documents | Claims Processing Executive | FR-001, FR-002, FR-006, FR-007, FR-009, FR-013 |
| UC-02 | Verify Document Classification | Claims Processing Executive | FR-008, FR-010, FR-012 |
| UC-03 | Review Consolidated Claim Summary | Claims Assessor | FR-014 to FR-020 |
| UC-04 | Review Document Completeness | Claims Processing Executive | FR-021 to FR-023 |
| UC-05 | Review and Disposition Findings | Claims Assessor | FR-024 to FR-028 |
| UC-06 | Review Applicable Policy Conditions | Claims Assessor | FR-030 to FR-034 |
| UC-07 | Manage Information Requests | Claims Processing Executive | FR-035, FR-036 |
| UC-08 | Prepare Claim Assessment Note | Claims Assessor | FR-037, FR-039 to FR-042, FR-057 |
| UC-09 | Prepare Investigation Report | Claims Investigation Officer | FR-038, FR-039 to FR-042, FR-057 |
| UC-10 | Submit, Review and Approve Report | Senior Claims Manager | FR-043 to FR-048 |
| UC-11 | Add Supplementary Documents | Claims Processing Executive | FR-011 |
| UC-12 | Assign, Track and Monitor Cases | Senior Claims Manager | FR-003, FR-004, FR-005, FR-055, FR-056 |
| UC-13 | Administer Users and Access | System Administrator | FR-049, FR-050, FR-051 |
| UC-14 | Maintain Configuration and Reference Library | System Administrator | FR-029, FR-054 |
| UC-15 | Review Audit Trail | Auditor | FR-052, FR-053 |
| UC-16 | Close and Reopen Case | Senior Claims Manager | FR-005, FR-058 |

---

## UC-01 — Create Claim Case and Upload Documents

| Field | Detail |
|---|---|
| Primary actor | Claims Processing Executive |
| Secondary actors | System |
| Preconditions | User is signed in with permission to create cases. The claim's documents are available as files. |
| Trigger | A claim and its documents have been received. |
| Postconditions | A case exists with status Processing or Under Assessment; accepted documents are stored; rejected files are reported; the actions are in the audit trail. |
| Related requirements | FR-001, FR-002, FR-006, FR-007, FR-009, FR-013; BR-007 |

**Main success flow**
1. The user chooses to create a case.
2. The user enters claim reference number, insurer, policy number and claim type.
3. The System checks mandatory items and that the claim reference is new for that insurer.
4. The System creates the case with status New.
5. The user selects one or more files and uploads them.
6. The System validates each file, stores the accepted ones and sets status to Processing.
7. The System shows the processing state of each document.
8. When processing is complete, the System sets status to Under Assessment.

**Alternative flows**
- A1 (step 3) Claim reference already exists: the System warns and offers the existing case. The user opens it, or continues after entering a reason.
- A2 (step 6) A document is identical to one already in the case: the System flags it; the user keeps or removes it.

**Exception flows**
- E1 (step 3) A mandatory item is missing: the System refuses creation and indicates the item.
- E2 (step 6) A file is of an unsupported format, too large, corrupt or password-protected: the System rejects that file with the reason and continues with the others.
- E3 (step 7) Processing of a document fails: the System shows "failed". The user retries or proceeds with manual work.

---

## UC-02 — Verify Document Classification

| Field | Detail |
|---|---|
| Primary actor | Claims Processing Executive |
| Secondary actors | Claims Assessor, System |
| Preconditions | The case has at least one processed document. |
| Trigger | Processing completes, or the user opens the documents section. |
| Postconditions | Every document has a document type confirmed or corrected by a user, or remains flagged; corrections are recorded; dependent results are refreshed. |
| Related requirements | FR-008, FR-010, FR-012; BR-025 |

**Main success flow**
1. The System lists the documents with proposed type and confidence indication.
2. The user opens a document in the viewer to check it.
3. The user accepts the proposed types.

**Alternative flows**
- A1 The proposed type is wrong: the user selects the correct type. The System records the change and repeats extraction and checks for that document.
- A2 The document is "Unclassified": the user assigns a type.

**Exception flows**
- E1 A document or page is flagged illegible: the System identifies the pages. The user confirms the type if it is recognisable, or notes that a better copy is needed (see UC-07).

---

## UC-03 — Review Consolidated Claim Summary

| Field | Detail |
|---|---|
| Primary actor | Claims Assessor |
| Secondary actors | Medical Reviewer, Claims Investigation Officer, System |
| Preconditions | Case status is Under Assessment or later. Documents are classified. |
| Trigger | The user opens the summary. |
| Postconditions | Values the user has reviewed are confirmed or corrected; corrections retain the original; dependent checks have been re-run. |
| Related requirements | FR-014 to FR-020; BR-006, BR-011, BR-015 |

**Main success flow**
1. The System shows the summary in sections: patient, policy, hospitalisation, medical, billing.
2. Each value shows its source and, where applicable, a low-confidence marker.
3. The user selects a value's evidence link; the System opens the document at the page.
4. The user confirms values.
5. The user reviews the bill line-item table and stated total.

**Alternative flows**
- A1 A field has different values in different documents: the System shows each value with its source. (A corresponding finding appears in UC-05.)
- A2 A value is wrong: the user corrects it. The System keeps the original, records the change and re-runs dependent checks.
- A3 The user opens the event timeline (if FR-020 is approved).

**Exception flows**
- E1 No value was found for a field: the field is shown as "not found" and appears in UC-04 if it is mandatory.
- E2 Extraction failed for a document: the section indicates which document is not represented.

---

## UC-04 — Review Document Completeness

| Field | Detail |
|---|---|
| Primary actor | Claims Processing Executive |
| Secondary actors | Claims Assessor, System |
| Preconditions | A checklist is configured for the case's claim type. Documents are classified. |
| Trigger | The user opens the completeness view. |
| Postconditions | Each required document and mandatory field is recorded as present, missing or waived. |
| Related requirements | FR-021 to FR-023; BR-008, BR-009, BR-025 |

**Main success flow**
1. The System shows each required document as present, missing or waived.
2. The System lists mandatory fields with no value.
3. The user notes missing items for follow-up.

**Alternative flows**
- A1 A missing item is not required for this claim: a permitted user marks it waived or not applicable and enters a reason.
- A2 A required document is present but flagged illegible: it is shown as "present — unconfirmed" and counted as missing until its type is confirmed.

**Exception flows**
- E1 No checklist is configured for the claim type: the System states this and performs no document comparison.
- E2 A user without permission attempts a waiver: the System refuses.

---

## UC-05 — Review and Disposition Findings

| Field | Detail |
|---|---|
| Primary actor | Claims Assessor |
| Secondary actors | Medical Reviewer, Claims Investigation Officer, System |
| Preconditions | Analysis has run on the case. |
| Trigger | The user opens the findings list. |
| Postconditions | Each reviewed finding has a disposition with user and time; dismissed findings have a reason. |
| Related requirements | FR-024 to FR-028; BR-003, BR-006, BR-010 |

**Main success flow**
1. The System lists findings with type, description, compared values and evidence links.
2. The user opens the evidence for a finding.
3. The user sets the disposition to Confirmed.
4. The user repeats for each finding.

**Alternative flows**
- A1 The finding is not a real discrepancy: the user sets Dismissed and enters a reason.
- A2 More information is needed: the user sets Needs Clarification and may raise an information request (UC-07).
- A3 The user has noticed something the System did not: the user adds a manual finding with description and evidence link.
- A4 A medical finding: the Medical Reviewer dispositions it.

**Exception flows**
- E1 The user tries to dismiss without a reason: the System refuses.
- E2 A value underlying a dispositioned finding later changes: the finding returns to Open and the earlier disposition is kept in history.

---

## UC-06 — Review Applicable Policy Conditions

| Field | Detail |
|---|---|
| Primary actor | Claims Assessor |
| Secondary actors | Claims Investigation Officer, System |
| Preconditions | Case status is Under Assessment or later. |
| Trigger | The user opens the policy view. |
| Postconditions | The case is linked to a policy wording or marked "policy not available"; each presented clause the user reviewed has a determination. |
| Related requirements | FR-030 to FR-034; BR-012, BR-013 |

**Main success flow**
1. The System shows the linked policy, or prompts the user to link one from the case documents or the library.
2. The user links the applicable policy wording.
3. The System presents potentially relevant clauses, each with text, reference and the claim information that prompted it.
4. The System shows any policy-period or date-condition findings.
5. The user records a determination and remarks for each clause.

**Alternative flows**
- A1 The user searches the policy or guidelines for a term and opens a matching passage.
- A2 The user marks a clause Needs Review for a senior colleague.

**Exception flows**
- E1 No policy wording is available: the System shows "policy not available", records a missing item and presents no clauses.
- E2 The System presents no clauses for a linked policy: the view states that none were identified and that the user should review the policy directly.

---

## UC-07 — Manage Information Requests *(proposed — PC-01)*

| Field | Detail |
|---|---|
| Primary actor | Claims Processing Executive |
| Secondary actors | Claims Assessor, Medical Reviewer, Claims Investigation Officer |
| Preconditions | A case exists. |
| Trigger | A missing item or a finding needs information from a hospital, claimant or insurer. |
| Postconditions | The request is recorded with addressee type, content and status. Nothing has been sent by the System. |
| Related requirements | FR-035, FR-036; BR-023 |

**Main success flow**
1. The user creates an information request, selecting addressee type and describing what is needed, optionally linked to a missing item or finding.
2. The System lists it as Open on the case.
3. The user asks the System for draft query text.
4. The user copies the text and sends it through the existing channel.
5. When the information arrives, the user sets the request to Received and uploads any documents (UC-11).
6. The user closes the request.

**Alternative flows**
- A1 The user sets the case status to Awaiting Information.
- A2 The request is no longer needed: the user closes it with a note.

**Exception flows**
- E1 Mandatory details are missing: the System refuses to save.

---

## UC-08 — Prepare Claim Assessment Note

| Field | Detail |
|---|---|
| Primary actor | Claims Assessor |
| Secondary actors | Medical Reviewer, System |
| Preconditions | The case has been analysed. A Claim Assessment Note template is configured. |
| Trigger | The assessor chooses to generate the note. |
| Postconditions | A draft note exists, marked "Draft — pending human review"; case status is Report in Draft. |
| Related requirements | FR-037, FR-039, FR-040, FR-041, FR-042, FR-057; BR-001, BR-006, BR-016, BR-022 |

**Main success flow**
1. The System generates the draft from the template using confirmed information, dispositioned findings, clause determinations and open information requests.
2. Each system-placed factual statement carries an evidence citation.
3. System-generated text is visibly distinguished.
4. The assessor reads the draft and edits it, adding observations and any conclusion in their own words.
5. The System records the edits as the author's.
6. The assessor saves the draft.

**Alternative flows**
- A1 The assessor regenerates the draft after correcting data; the System warns that manual edits in regenerated sections will be replaced and asks for confirmation.
- A2 The Medical Reviewer's observations are included in the medical section.

**Exception flows**
- E1 A statement has no supporting evidence: it is labelled "unsupported".
- E2 No template is configured: the System states this and generates nothing.

---

## UC-09 — Prepare Investigation Report

| Field | Detail |
|---|---|
| Primary actor | Claims Investigation Officer |
| Secondary actors | Senior Claims Manager, System |
| Preconditions | The case has been referred for investigation (status Under Investigation). An Investigation Report template is configured. |
| Trigger | The officer chooses to generate the report. |
| Postconditions | A draft Investigation Report exists, marked as draft; case status is Report in Draft. |
| Related requirements | FR-038, FR-039, FR-040, FR-041, FR-042, FR-057; BR-001, BR-006 |

**Main success flow**
1. The officer reviews the case summary and findings and adds any evidence gathered (UC-11) and manual findings (UC-05).
2. The System generates the draft from the template with case information, evidence reviewed and findings.
3. The officer writes the investigation observations and edits the draft.
4. The officer saves the draft.

**Alternative flows**
- A1 As UC-08 A1.

**Exception flows**
- E1 The case has not been referred: the Investigation Report option is not available.
- E2 As UC-08 E1 and E2.

---

## UC-10 — Submit, Review and Approve Report *(in-system review — PC-06)*

| Field | Detail |
|---|---|
| Primary actor | Senior Claims Manager (reviewer) |
| Secondary actors | Claims Assessor or Claims Investigation Officer (author), Medical Reviewer, System |
| Preconditions | A draft report exists. |
| Trigger | The author submits the report. |
| Postconditions | The report is Approved with the approver's identity and time, and can be exported as final; or it is Returned with comments. Every version and comment is retained. |
| Related requirements | FR-043 to FR-048; BR-002 to BR-005, BR-015 to BR-017 |

**Main success flow**
1. The author submits the report.
2. The System confirms that every system-generated finding is dispositioned and every low-confidence value used is confirmed.
3. The System stores the report as a numbered version and sets status to Under Review.
4. The reviewer opens the report and checks statements against their evidence.
5. The reviewer approves the report.
6. The System records approver and time and sets status to Report Approved.
7. A permitted user exports the approved report.

**Alternative flows**
- A1 (step 5) The reviewer adds comments and returns the report. Status becomes Returned for Correction. The author revises and resubmits; a new version is created; flow resumes at step 2.
- A2 The Medical Reviewer adds a comment on medical content.
- A3 The reviewer views the review history or an earlier version.

**Exception flows**
- E1 (step 2) Undispositioned findings or unconfirmed low-confidence values exist: submission is refused and the items are listed.
- E2 (step 5) The reviewer is the report's author: approval is refused.
- E3 (step 5) Return without a comment: refused.
- E4 (step 7) Export of an unapproved report: the file carries the draft marking.

---

## UC-11 — Add Supplementary Documents

| Field | Detail |
|---|---|
| Primary actor | Claims Processing Executive |
| Secondary actors | Claims Assessor, Claims Investigation Officer, Senior Claims Manager |
| Preconditions | The case exists and has been analysed at least once. |
| Trigger | Further documents or evidence are received. |
| Postconditions | New documents are stored as supplementary; analysis is refreshed; affected findings are Open; earlier dispositions are in history. |
| Related requirements | FR-011; BR-018 |

**Main success flow**
1. The user uploads the new files to the case.
2. The System validates and classifies them and marks them supplementary.
3. The System repeats the analysis.
4. The System reopens findings affected by the new information and updates completeness.
5. The user reviews the changes.

**Alternative flows**
- A1 The new document satisfies a missing checklist item: the item becomes present.

**Exception flows**
- E1 The case's report is already approved, or the case is closed: the System refuses the upload until a Senior Claims Manager reopens the case (UC-16).

---

## UC-12 — Assign, Track and Monitor Cases

| Field | Detail |
|---|---|
| Primary actor | Senior Claims Manager |
| Secondary actors | All case users |
| Preconditions | Cases exist. |
| Trigger | The manager needs to allocate work or check progress. |
| Postconditions | Cases have the intended assignee; referrals are recorded; the manager has current information. |
| Related requirements | FR-003, FR-004, FR-005, FR-055, FR-056; BR-014, BR-019 |

**Main success flow**
1. The manager lists and filters the team's cases.
2. The manager assigns a case to a user.
3. The assigned user sees the case in their list and, if FR-056 is approved, is notified.
4. The manager views the metrics report for a period.

**Alternative flows**
- A1 The manager reassigns a case.
- A2 The manager refers a case for investigation and selects an Investigation Officer; status becomes Under Investigation.
- A3 Any user searches for a case they are permitted to see.

**Exception flows**
- E1 A user searches for a case outside their permission: it does not appear.

---

## UC-13 — Administer Users and Access

| Field | Detail |
|---|---|
| Primary actor | System Administrator |
| Secondary actors | All users |
| Preconditions | The administrator is signed in. |
| Trigger | A user joins, changes role or leaves. |
| Postconditions | The account reflects the change; the action is in the audit trail. |
| Related requirements | FR-049, FR-050, FR-051; BR-014, BR-021 |

**Main success flow**
1. The administrator creates a user with a unique identifier, role and team.
2. The user signs in.
3. The System gives access to the functions and cases the role permits.

**Alternative flows**
- A1 The administrator changes a user's role or team.
- A2 The administrator deactivates a user; the user can no longer sign in; their cases remain and can be reassigned.

**Exception flows**
- E1 Duplicate identifier or no role: the System refuses.
- E2 A user attempts a function or case outside their permission: refused and logged.
- E3 Failed sign-in attempts reach the limit: the account is locked.

---

## UC-14 — Maintain Configuration and Reference Library

| Field | Detail |
|---|---|
| Primary actor | System Administrator |
| Secondary actors | Senior Claims Manager (content owner — to be confirmed, OQ-23) |
| Preconditions | The administrator is signed in. |
| Trigger | A checklist, template, field list, check, policy wording or guideline needs adding or changing. |
| Postconditions | The new version is in force for new cases; existing cases keep their version; the change is in the audit trail. |
| Related requirements | FR-029, FR-054; BR-008, BR-024 |

**Main success flow**
1. The administrator opens the configuration item.
2. The administrator makes the change and saves.
3. The System stores it as a new version with an effective date.

**Alternative flows**
- A1 The administrator adds a policy wording to the library with insurer, product, version and effective dates.
- A2 The administrator adds or replaces a guideline document.
- A3 The administrator retires a policy wording; it stays linked to existing cases but is no longer offered for new ones.

**Exception flows**
- E1 Mandatory attributes are missing: the System refuses.

---

## UC-15 — Review Audit Trail

| Field | Detail |
|---|---|
| Primary actor | Auditor |
| Secondary actors | Senior Claims Manager, System Administrator |
| Preconditions | The user has permission to view audit records. |
| Trigger | A compliance, quality or dispute review. |
| Postconditions | The user has the records; the viewing and export are themselves recorded. |
| Related requirements | FR-052, FR-053; BR-020 |

**Main success flow**
1. The user filters the audit trail by case, user, action or date range.
2. The System shows matching records with user, time, case and before/after values.
3. The user exports the result.

**Exception flows**
- E1 A user without permission attempts to view the audit trail: refused and logged.
- E2 Any attempt to change or delete an audit record: not possible through any function.

---

## UC-16 — Close and Reopen Case

| Field | Detail |
|---|---|
| Primary actor | Senior Claims Manager |
| Secondary actors | — |
| Preconditions | The case's report is approved. |
| Trigger | Work on the case is finished, or must resume. |
| Postconditions | Closed: the case is read-only. Reopened: the case is Under Assessment with the reason recorded. |
| Related requirements | FR-005, FR-058; BR-018 |

**Main success flow**
1. The manager closes the case.
2. The System sets status to Closed and makes the case read-only.

**Alternative flows**
- A1 The manager reopens an approved or closed case and enters a reason. Status becomes Under Assessment. The previously approved report remains as a retained version.

**Exception flows**
- E1 Reopening without a reason: refused.
- E2 A user without authority attempts to close or reopen: refused.
