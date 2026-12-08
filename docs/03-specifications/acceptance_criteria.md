# Acceptance Criteria

| Item | Detail |
|---|---|
| Project | AI-Assisted Insurance Claims Investigation & Assessment System |
| Document | `acceptance_criteria.md` — Stage 3 deliverable |
| Version | 1.0 — Draft for Client Review |
| Date | 2026-12-08 |
| Prepared by | QA Lead; reviewed by Business Analyst and Client Representative role |
| Related | `SRS.md`, `use_cases.md`, `requirements_traceability_matrix.md` |

---

## 1. How to Read This Document

- Criterion IDs follow the requirement: **AC-024.1** is the first criterion for FR-024; **AC-NFR-006** belongs to NFR-006.
- Every criterion describes something an observer can see and judge as passed or failed.
- **Two kinds of criterion exist.** *Behaviour* criteria test that a function works on prepared data and are testable now. *Quality* criteria test how well the System reads and analyses real documents; they need the validation set and thresholds that the Client has not yet agreed (OQ-42). Quality criteria are gathered under NFR-013.
- A value in **[brackets]** is a parameter still to be agreed with the Client. The criterion is testable in form and becomes executable when the value is set.

## 2. Conditions That Apply to All Criteria

- The user is signed in with the role stated.
- Test cases use prepared claim files whose correct contents are known to the tester.
- "Recorded in the audit trail" means a record with user, time, case and action is visible under UC-15.

---

## 3. Case Management

| ID | Criterion |
|---|---|
| AC-001.1 | **Given** a Claims Processing Executive enters a claim reference, insurer, policy number and claim type, **when** they save, **then** a case is created with status New and appears in their case list. |
| AC-001.2 | **Given** any one of claim reference, insurer or policy number is blank, **when** the user saves, **then** no case is created and the missing item is identified. |
| AC-002.1 | **Given** a case exists for insurer X with claim reference R, **when** a user enters insurer X and reference R for a new case, **then** a warning is shown with a link to the existing case, and the new case is created only after the user enters a reason. |
| AC-003.1 | **Given** cases exist with different statuses, assignees and insurers, **when** the user filters by each attribute in turn, **then** only cases matching the filter, and within the user's permission, are listed. |
| AC-003.2 | **Given** a case not assigned to the user or their team, **when** the user searches by its claim reference, **then** it is not returned. |
| AC-004.1 | **Given** a Senior Claims Manager assigns a case to a user, **when** that user opens their case list, **then** the case is present, and the assignment is recorded in the audit trail. |
| AC-004.2 | **Given** a case Under Assessment, **when** the manager refers it to a Claims Investigation Officer, **then** status becomes Under Investigation and the officer can open it. |
| AC-005.1 | **Given** a case in any status, **when** a transition not listed in `SRS.md` §7.1 is attempted, **then** it is refused. |
| AC-005.2 | **Given** the complete list of case statuses and case fields, **when** inspected, **then** none represents approval, rejection or repudiation of a claim. |

## 4. Document Intake

| ID | Criterion |
|---|---|
| AC-006.1 | **Given** an open case, **when** the user selects five valid files and uploads them in one action, **then** all five are listed in the case. |
| AC-007.1 | **Given** an upload containing three valid files and one file of an unsupported format, **when** uploaded, **then** the three are accepted and the fourth is rejected with its name and the reason. |
| AC-007.2 | **Given** a file larger than **[size limit]**, a corrupt file and a password-protected file, **when** each is uploaded, **then** each is rejected with a reason specific to its fault. |
| AC-008.1 | **Given** a prepared file of a configured document type, **when** processing completes, **then** the document shows a document type and a confidence indication. |
| AC-008.2 | **Given** a document with a proposed type, **when** the user changes the type, **then** the new type is shown, the change is recorded in the audit trail, and the summary and completeness results reflect the new type. |
| AC-008.3 | **Given** a file that matches no configured type, **when** processed, **then** it is shown as "Unclassified". |
| AC-009.1 | **Given** a case containing a document, **when** the identical file is uploaded again, **then** it is flagged as a duplicate and the user can keep or remove it. |
| AC-010.1 | **Given** a prepared document containing a deliberately unreadable page, **when** processed, **then** the document is flagged illegible and the affected page number is shown. |
| AC-011.1 | **Given** an analysed case with a missing checklist item, **when** the missing document is uploaded, **then** it is marked supplementary with its upload date and the checklist item becomes present. |
| AC-011.2 | **Given** a confirmed finding comparing two values, **when** a supplementary document introduces a third, differing value for the same field, **then** the finding returns to Open and the earlier disposition is visible in its history. |
| AC-011.3 | **Given** a case with status Report Approved, **when** a user attempts to upload a document, **then** the upload is refused with a message that the case must be reopened. |
| AC-012.1 | **Given** a multi-page document, **when** the user opens it, **then** it is displayed in the application and the user can move between pages and zoom, with no file downloaded. |
| AC-013.1 | **Given** documents have been uploaded, **when** the user views the case, **then** each document shows one of queued, in progress, complete or failed. |
| AC-013.2 | **Given** a document whose processing has failed, **when** the user selects retry, **then** processing is attempted again; and while it is failed the user can still open the document and work on the rest of the case. |

## 5. Extraction and Consolidation

| ID | Criterion |
|---|---|
| AC-014.1 | **Given** a prepared digital document whose type has configured fields, **when** processed, **then** each configured field that is present in the document has a value in the System. |
| AC-015.1 | **Given** an analysed case, **when** the user opens the summary, **then** values appear under patient, policy, hospitalisation, medical and billing sections. |
| AC-015.2 | **Given** the admission date appears with different values in two documents, **when** the summary is viewed, **then** both values are shown, each with its source document. |
| AC-016.1 | **Given** any extracted value in the summary, **when** the user selects its evidence link, **then** the source document opens at the page containing the value. |
| AC-017.1 | **Given** a value whose reliability is below the configured threshold, **when** the summary is viewed, **then** the value carries a visible low-confidence marker. |
| AC-018.1 | **Given** an extracted value, **when** the user corrects it, **then** the new value is shown, and the original value, the user and the time can be viewed. |
| AC-018.2 | **Given** a finding caused by a mismatch, **when** the user corrects the wrongly extracted value so that the values agree, **then** the finding is no longer Open as a mismatch, and its history shows the change. |
| AC-018.3 | **Given** a date field, **when** the user enters an invalid date, **then** the correction is refused. |
| AC-019.1 | **Given** a prepared itemised bill, **when** processed, **then** its line items appear in a table with description, category and amount, alongside the stated bill total. |
| AC-020.1 | **Given** a case with admission, procedure, discharge and bill dates, **when** the timeline is opened, **then** the events are in date order and each links to its source. *(Applies only if PC-05 is approved.)* |

## 6. Completeness

| ID | Criterion |
|---|---|
| AC-021.1 | **Given** a checklist requiring six document types and a case containing four of them, **when** the completeness view is opened, **then** four are shown present and two missing. |
| AC-021.2 | **Given** a required document that is flagged illegible, **when** the completeness view is opened, **then** it is not counted as present until a user confirms its type. |
| AC-021.3 | **Given** no checklist is configured for the case's claim type, **when** the view is opened, **then** the System states that no checklist is configured. |
| AC-022.1 | **Given** discharge date is configured as mandatory and no document in the case contains one, **when** the view is opened, **then** discharge date is listed as missing. |
| AC-023.1 | **Given** a missing item, **when** a Claims Assessor marks it waived and enters a reason, **then** it is shown as waived with the reason, user and time. |
| AC-023.2 | **Given** a missing item, **when** a user attempts to waive it without a reason, or a role not permitted attempts to waive it, **then** the action is refused. |

## 7. Discrepancy Identification

| ID | Criterion |
|---|---|
| AC-024.1 | **Given** a prepared case in which the patient name on the claim form differs from that on the discharge summary beyond the configured matching rule, **when** analysis completes, **then** a finding exists for that check. |
| AC-024.2 | **Given** a prepared case in which all values compared by the configured checks agree, **when** analysis completes, **then** no finding is created by those checks. |
| AC-024.3 | **Given** a check is disabled in the catalogue, **when** a new case is analysed, **then** that check produces no finding. |
| AC-025.1 | **Given** a bill whose line items sum to 48,500 and whose stated total is 50,000, **when** analysed, **then** a finding states the two figures and the difference of 1,500. |
| AC-025.2 | **Given** a claim form amount that differs from the bill total, **when** analysed, **then** a finding states both figures and the difference. |
| AC-026.1 | **Given** any system-generated finding, **when** opened, **then** it shows its type, a description, each compared value and a working evidence link for each value. |
| AC-027.1 | **Given** an open finding, **when** the user sets Confirmed, Dismissed or Needs Clarification, **then** the disposition, user and time are shown and recorded in the audit trail. |
| AC-027.2 | **Given** an open finding, **when** the user selects Dismissed without entering a reason, **then** the action is refused. |
| AC-028.1 | **Given** an open case, **when** a user adds a finding with a description and an evidence link, **then** it appears in the findings list marked as user-entered. |

## 8. Policy Condition Review

| ID | Criterion |
|---|---|
| AC-029.1 | **Given** an administrator adds a policy wording with insurer, product, version and effective-from date, **when** saved, **then** it is available for linking to cases. |
| AC-029.2 | **Given** any of those four attributes is missing, **when** saved, **then** the entry is refused. |
| AC-030.1 | **Given** a case, **when** the user links a policy wording from the library, **then** the policy view shows the linked wording's insurer, product and version. |
| AC-030.2 | **Given** a case with no linked policy, **when** the policy view is opened, **then** "policy not available" is shown, a missing item is recorded, and no clauses are presented. |
| AC-031.1 | **Given** a prepared case and a prepared policy containing a clause known to bear on that case, **when** the policy view is opened, **then** that clause is presented with its text, its clause reference or page, and the claim information that prompted it. |
| AC-031.2 | **Given** any presented clause, **when** the user selects its location, **then** the policy opens at that clause. |
| AC-032.1 | **Given** a policy period ending on 31 March and an admission date of 5 April in the same year, **when** analysed, **then** a finding states that the admission date falls outside the policy period. |
| AC-032.2 | **Given** an admission date within the policy period and outside every configured condition window, **when** analysed, **then** no date finding is created. |
| AC-033.1 | **Given** a presented clause, **when** the user records Applicable, Not Applicable or Needs Review with remarks, **then** the determination, user and time are shown. |
| AC-033.2 | **Given** a newly analysed case, **when** the policy view is opened before any user action, **then** every presented clause has no determination. |
| AC-034.1 | **Given** a linked policy containing a known phrase, **when** the user searches for that phrase, **then** the passage is returned with its location. |

## 9. Information Requests *(apply only if PC-01 is approved)*

| ID | Criterion |
|---|---|
| AC-035.1 | **Given** an open case, **when** a user records a request with addressee type and description, **then** it is listed on the case as Open. |
| AC-035.2 | **Given** an open request, **when** the user sets Received and then Closed, **then** each status change is shown with user and time. |
| AC-036.1 | **Given** a case with two open requests, **when** the user asks for draft query text, **then** text covering both requests is displayed for copying. |
| AC-036.2 | **Given** the full set of System functions, **when** inspected, **then** none sends a message to a party outside the Client. |

## 10. Report Preparation

| ID | Criterion |
|---|---|
| AC-037.1 | **Given** an analysed case and a configured template, **when** the assessor generates the Claim Assessment Note, **then** a draft is produced containing every section of the template in template order. |
| AC-037.2 | **Given** a case with confirmed findings and dismissed findings, **when** the draft is generated, **then** confirmed findings appear in the findings section and dismissed findings do not appear as discrepancies. |
| AC-038.1 | **Given** a case with status Under Investigation and a configured template, **when** the officer generates the Investigation Report, **then** a draft is produced containing every section of the template. |
| AC-038.2 | **Given** a case that has not been referred for investigation, **when** a user views report options, **then** the Investigation Report cannot be generated. |
| AC-039.1 | **Given** a generated draft, **when** inspected, **then** every system-placed factual statement has a citation that opens its source, or is labelled "unsupported". |
| AC-040.1 | **Given** a draft, **when** the author edits a paragraph and saves, **then** the edit is retained and the edited text is identified as the author's. |
| AC-041.1 | **Given** any report not yet approved, **when** viewed or exported, **then** it carries the marking "Draft — pending human review". |
| AC-041.2 | **Given** drafts generated for the agreed set of test cases, **when** inspected before any author edit, **then** none contains a statement approving, rejecting or repudiating the claim, or recommending such an outcome or a payable amount. |
| AC-042.1 | **Given** a report submitted, returned and resubmitted, **when** the user views versions, **then** versions 1 and 2 are both available and version 1 is unchanged. |
| AC-043.1 | **Given** an approved report, **when** a permitted user exports it, **then** a file is produced showing claim reference, report type, version, author, approver and approval date, and the export is recorded in the audit trail. |

## 11. Review and Sign-off *(in-system review — PC-06)*

| ID | Criterion |
|---|---|
| AC-044.1 | **Given** a case with one finding that has no disposition, **when** the author submits the report, **then** submission is refused and the finding is listed. |
| AC-044.2 | **Given** all findings are dispositioned and all low-confidence values used in the report are confirmed, **when** the author submits, **then** status becomes Under Review and a numbered version is stored. |
| AC-044.3 | **Given** the report uses a low-confidence value that no user has confirmed, **when** the author submits, **then** submission is refused and the value is listed. |
| AC-045.1 | **Given** a report Under Review, **when** the reviewer adds a comment to a section and returns the report, **then** status becomes Returned for Correction and the author can see the comment against that section. |
| AC-045.2 | **Given** a report Under Review, **when** the reviewer attempts to return it with no comment, **then** the return is refused. |
| AC-046.1 | **Given** a report Under Review, **when** a Senior Claims Manager who is not its author approves it, **then** status becomes Report Approved and the approver's name and the time are shown on the report. |
| AC-046.2 | **Given** a user whose role has no approval authority, **when** they view a report Under Review, **then** no approve action is available to them. |
| AC-047.1 | **Given** a user who is both the author of a report and holds a role with approval authority, **when** they attempt to approve it, **then** approval is refused. |
| AC-048.1 | **Given** a report that has been submitted, returned, resubmitted and approved, **when** the history is opened, **then** all four events are listed in order with user and time. |

## 12. Administration, Security and Audit

| ID | Criterion |
|---|---|
| AC-049.1 | **Given** an administrator creates a user with a unique identifier, a role and a team, **when** saved, **then** the user can sign in and has that role's access. |
| AC-049.2 | **Given** an active user, **when** the administrator deactivates the account, **then** that user's next sign-in is refused and their cases remain available for reassignment. |
| AC-050.1 | **Given** a person who is not signed in, **when** they request any page or document address of the System directly, **then** no case information is shown and sign-in is required. |
| AC-051.1 | **Given** each role in turn, **when** every function in the permission matrix is attempted, **then** permitted functions succeed and non-permitted functions are refused. |
| AC-051.2 | **Given** a refused attempt, **when** the audit trail is viewed, **then** the attempt is recorded. |
| AC-052.1 | **Given** a user performs each action type listed in FR-052 once on a test case, **when** the audit trail is filtered by that case, **then** one record exists for each action with user, time and, for changes, before and after values. |
| AC-053.1 | **Given** audit records for several cases and users, **when** an Auditor filters by case, by user, by action and by date range, **then** each filter returns only matching records, and the result can be exported. |
| AC-054.1 | **Given** an administrator adds a document type to a checklist, **when** a new case of that claim type is created, **then** the new item is in its checklist; and a case created before the change still shows the earlier checklist. |
| AC-054.2 | **Given** an administrator changes a report template, **when** a report is generated on a new case, **then** it follows the new template. |
| AC-055.1 | **Given** test cases with known creation, submission and approval times and known return counts, **when** the metrics report is run for the period, **then** counts by status, elapsed times and return counts equal the known values. *(Applies only if PC-04 is approved.)* |
| AC-056.1 | **Given** a case is assigned to a user, **when** that user next views the application, **then** a notification of the assignment is shown. *(Applies only if PC-05 is approved.)* |
| AC-057.1 | **Given** a summary containing extracted values and user-corrected values, and a draft containing generated and author-written text, **when** viewed, **then** system-generated content is visually distinguishable from user content in both. |
| AC-058.1 | **Given** a case with status Report Approved, **when** a Senior Claims Manager closes it, **then** status is Closed and no user can change its data. |
| AC-058.2 | **Given** a Closed case, **when** a Senior Claims Manager reopens it with a reason, **then** status becomes Under Assessment, the reason is recorded and the previously approved report remains available as a version; reopening without a reason is refused. |

## 13. Non-Functional Acceptance Criteria

| ID | Criterion | Executable now? |
|---|---|---|
| AC-NFR-001 | **Given** the deployed System, **when** every user-facing and inter-component network connection is inspected, **then** each is encrypted and unencrypted connection attempts are refused. | Yes |
| AC-NFR-002 | **Given** the deployed System, **when** the stores holding documents, extracted data, reports and backups are inspected, **then** each is encrypted at rest. | Yes |
| AC-NFR-003 | **Given** a signed-in user is inactive for **[15 minutes]**, **when** they next act, **then** they must sign in again; and **given** **[5]** consecutive failed sign-ins, **then** the account is locked. | Yes, with proposed values |
| AC-NFR-004 | **Given** the compliance checklist supplied by the Client, **when** the deployed System is assessed against it, **then** every item is met, and data is stored only in **[permitted locations]**. | No — needs OQ-35 |
| AC-NFR-005 | **Given** the list of external services approved by the Client, **when** outbound data flows are inspected during processing of a test case, **then** claim data goes only to services on that list. | No — needs OQ-36 |
| AC-NFR-006 | **Given** a test claim of **[N pages]**, **when** uploaded under expected load, **then** processing completes within **[agreed time]** in at least **[agreed share]** of runs. | No — needs OQ-15, OQ-41 |
| AC-NFR-007 | **Given** **[expected concurrent users]** performing typical operations, **when** response times are measured, **then** at least 95% of interactive operations complete within **[3 seconds]**. | No — needs OQ-40 |
| AC-NFR-008 | **Given** **[agreed peak volume]** of claims and users, **when** a load test runs, **then** AC-NFR-006 and AC-NFR-007 still hold. | No — needs OQ-15, OQ-40 |
| AC-NFR-009 | **Given** **[agreed service hours]** over **[agreed measurement period]**, **when** availability is measured, **then** it is at least **[agreed percentage]**. | No — needs OQ-41 |
| AC-NFR-010 | **Given** a processing failure, a restart during processing, and two users saving the same item at once, **when** each is induced in test, **then** no accepted document, confirmed value, disposition or saved report text is lost, and the second concurrent save is refused with a message. | Yes |
| AC-NFR-011 | **Given** a backup taken at a known time, **when** a restore is performed in test, **then** the System is operational within **[agreed recovery time]** with no more than **[agreed data-loss window]** of data missing. | No — needs OQ-41 |
| AC-NFR-012 | **Given** every role including System Administrator, **when** each attempts to change or delete an audit record through any function, **then** no such function exists or the attempt is refused. | Yes (retention period needs OQ-38) |
| AC-NFR-013 | **Given** the validation set agreed with the Client, with known correct answers, **when** the System processes it, **then** classification accuracy ≥ **[threshold]**, field extraction accuracy ≥ **[threshold]**, share of seeded missing documents detected ≥ **[threshold]**, share of seeded discrepancies detected ≥ **[threshold]**, share of findings that are false ≤ **[threshold]**, and share of expected clauses presented ≥ **[threshold]**. | No — needs OQ-42 and D-02 |
| AC-NFR-014 | **Given** all system-generated values, findings and report statements on the validation set, **when** each evidence link is followed, **then** 100% open the cited source or the item is labelled "unsupported". | Yes |
| AC-NFR-015 | **Given** **[agreed browsers]**, **when** the main workflow (UC-01 to UC-10) is run in each, **then** it completes without installing software; and **given** trained test users, **then** at least **[90%]** complete it unaided. | Partly — browsers to be agreed |
| AC-NFR-016 | **Given** an administrator, **when** they change a document type, a checklist, a field list, a check, a policy clause category, a date-based condition and a template, **then** each change takes effect for new cases without a software release. | Yes |
| AC-NFR-017 | **Given** one valid file of each agreed format **[PDF, JPEG, PNG, TIFF]**, **when** uploaded, **then** each is accepted and processed. | Yes, with proposed formats |
| AC-NFR-018 | **Given** a closed test case whose retention period **[agreed period]** has elapsed, **when** the disposal process runs, **then** the case data is disposed of in the agreed manner and the disposal is recorded. | No — needs OQ-38 |
| AC-NFR-019 | **Given** a document in a language outside **[agreed languages]**, **when** processed, **then** it is flagged as unsupported and no extracted values are presented as reliable. | Yes, with proposed language |
| AC-NFR-020 | **Given** an induced processing failure, **when** support logs are inspected, **then** a record exists identifying the case, document, step and error. | Yes |

## 14. Parameters Awaiting Agreement

| Parameter | Used in | Question |
|---|---|---|
| File size limit; permitted formats | AC-007.2, AC-NFR-017 | OQ-14 |
| Pages per claim; processing time | AC-NFR-006 | OQ-15, OQ-41 |
| Concurrent users; peak volume | AC-NFR-007, AC-NFR-008 | OQ-15, OQ-40 |
| Service hours; availability; recovery limits | AC-NFR-009, AC-NFR-011 | OQ-41 |
| Accuracy thresholds; validation set | AC-NFR-013 | OQ-42 |
| Compliance checklist; permitted locations; approved services | AC-NFR-004, AC-NFR-005 | OQ-35, OQ-36 |
| Retention period and disposal method | AC-NFR-012, AC-NFR-018 | OQ-38 |
| Supported browsers; languages | AC-NFR-015, AC-NFR-019 | OQ-17, OQ-40 |
| Matching rules for name and other comparisons | AC-024.1 | OQ-20 |
| Low-confidence threshold | AC-017.1 | OQ-42 |

## 15. Acceptance of Business Outcomes

The criteria above accept the **System**. The **business outcomes** (SC-01, SC-05, SC-08, SC-10 in `BRD.md` §12) can be judged only after a period of live use, against the baselines requested in OQ-04. How and when that judgement is made is a Client decision (OQ-45).
