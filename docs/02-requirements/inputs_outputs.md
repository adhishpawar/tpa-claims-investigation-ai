# Inputs and Outputs

| Item | Detail |
|---|---|
| Project | AI-Assisted Insurance Claims Investigation & Assessment System |
| Document | `inputs_outputs.md` — Stage 2 deliverable |
| Version | 1.0 — Draft for Client Review |
| Date | 2026-12-08 |
| Lead | Business Analyst, with Solution Architect |
| Related | `SRS.md` §6, `business_rules.md`, `integration_requirements.md` |

Tags: **[C]** confirmed · **[A]** assumption · **[R]** recommendation · **[Q]** open question.

> File formats, size limits and field lists are **not** given in the source documents. Formats shown are the team's working assumption [A] and are subject to OQ-14, OQ-16 and OQ-19.

---

## 1. Inputs

### 1.1 Claim documents

All are uploaded by an employee [A — A-04]. Assumed formats for all: PDF (digital or scanned) and common image formats (JPEG, PNG, TIFF) [A — OQ-14].

| ID | Input | Source | Purpose | Validation | Status |
|---|---|---|---|---|---|
| IN-01 | Insurance policy (wording, schedule, endorsements) | Insurer / case file or reference library | Policy period, cover, conditions, limits | Readable; policy number present; matches the case's policy number | [C] |
| IN-02 | Claim form | Claimant / hospital | Claimant, patient, policy and claim particulars; amount claimed | Readable; claim reference or policy number present | [C] |
| IN-03 | Hospital bills (final bill, itemised bill, receipts) | Hospital | Charges and totals | Readable; totals present | [C] |
| IN-04 | Discharge summary | Hospital | Diagnosis, treatment, admission and discharge dates | Readable; patient name and dates present | [C] |
| IN-05 | Medical reports | Hospital / diagnostic centre | Clinical evidence | Readable | [C] |
| IN-06 | Prescriptions | Treating doctor | Treatment evidence | Readable — handwriting likely (RK-01) | [C] |
| IN-07 | Investigation reports | Diagnostic centre (assumed meaning: diagnostic test reports) | Test results supporting diagnosis | Readable | [C] — meaning to confirm, OQ-19 |
| IN-08 | Other supporting evidence | Various | Varies | Readable | [C] — content [Q] |

Validation applied to every uploaded file (FR-007): permitted format; within size limit; opens without error; not password-protected. Limits are [Q] (OQ-14).

### 1.2 Data entered by users

| ID | Input | Type | Source | Purpose | Validation | Status |
|---|---|---|---|---|---|---|
| IN-09 | Case details: claim reference number, insurer, policy number, claim type, patient name, hospital name | Form data | Processing Executive | Identify and route the case | Mandatory: claim reference, insurer, policy number (BR-007); claim type from a list | [A] |
| IN-10 | Document-type correction | Selection | User | Correct classification | Must be a configured document type | [A] |
| IN-11 | Correction or confirmation of an extracted value | Field value | User | Accurate summary | Type-appropriate (date, amount, text) | [A] |
| IN-12 | Finding disposition and reason | Selection + text | Assessor, Medical Reviewer, Investigation Officer | Human judgement on each finding | Reason mandatory when dismissing (BR-010) | [A] |
| IN-13 | Manual finding / observation | Text + evidence link | User | Record what the System did not find | Description mandatory | [A] |
| IN-14 | Policy clause determination and remarks | Selection + text | Assessor | Record whether a clause applies | One of the configured values | [A] |
| IN-15 | Waiver of a checklist item, with reason | Selection + text | Permitted role | Handle legitimate exceptions | Reason mandatory (BR-009) | [A] |
| IN-16 | Information request | Form data | User | Track what has been asked of whom | Addressee type and description mandatory | [R] — PC-01 |
| IN-17 | Report edits | Rich text | Author | Finalise report wording | — | [A] |
| IN-18 | Review comments, return or approval | Text + action | Senior Claims Manager | Review outcome | Comment mandatory when returning | [A] |
| IN-19 | Supplementary documents and evidence gathered in investigation | Files | User | Later-arriving material | As IN-01 to IN-08 | [A] |

### 1.3 Reference and configuration data

| ID | Input | Source | Format | Purpose | Validation | Status |
|---|---|---|---|---|---|---|
| IN-20 | Policy wordings by insurer, product and version | Client / insurers | PDF [A] | Clause identification | Insurer, product, version and effective dates mandatory | [C] that policy documents are referred to; supply is [Q] OQ-21 |
| IN-21 | Internal guidelines | Client | PDF or document [A] | Reference during assessment | Title and effective date | [C] that they exist; PC-02; OQ-23 |
| IN-22 | Required-document checklists | Client | Configuration | Completeness check | At least one document type per checklist | [Q] — OQ-18 |
| IN-23 | Extraction field lists per document type | Client with Service Provider | Configuration | Define what is extracted | — | [Q] — OQ-19 |
| IN-24 | Consistency-check catalogue | Client with Service Provider | Configuration | Define what is compared | — | [Q] — OQ-20 |
| IN-25 | Report templates | Client | Document templates | Report structure | Template name and report type | [Q] — OQ-25 |
| IN-26 | Users and roles | Client | Configuration | Access control | Unique user identifier; at least one role | [A] |

## 2. Outputs

| ID | Output | Format | Intended user | Information included | Business purpose | Approval required | Status |
|---|---|---|---|---|---|---|---|
| OUT-01 | Document classification result | On screen | Processing Executive | Document, proposed type, confidence indicator, illegibility and duplicate flags | Confirm what was received | User confirmation of uncertain items | [A] |
| OUT-02 | Completeness result | On screen | Processing Executive, Assessor | Required documents and fields: present, missing, waived | See what is missing | Waiver needs a permitted role | [C] purpose |
| OUT-03 | Consolidated Claim Summary | On screen | Assessor, Medical Reviewer, Investigation Officer, Manager | Patient, policy, hospitalisation, diagnosis, treatment, billing; each value with evidence link and confidence | One view of the claim | Values confirmed by users | [C] purpose |
| OUT-04 | Findings list | On screen | Assessor, Medical Reviewer, Investigation Officer, Manager | Missing items, discrepancies, date and financial checks; conflicting values with sources; disposition | Surface inconsistencies | Human disposition of every finding (BR-003) | [C] purpose |
| OUT-05 | Policy conditions view | On screen | Assessor | Clause text, clause reference, location in policy, reason shown, reviewer determination | Speed up policy review | Human determination (BR-012) | [C] purpose |
| OUT-06 | Information request register and draft query text | On screen; copyable text | Processing Executive, Assessor | Open and closed requests, addressee, date, status; draft wording | Track follow-up | User sends via existing channel | [R] — PC-01 |
| OUT-07 | Claim Assessment Note | Draft on screen; final as PDF and/or editable document [A — OQ-26] | Senior Claims Manager; onward recipients [Q] | Template sections populated with confirmed data, findings, clause determinations, evidence citations; author, approver, dates, version | Structured, consistent assessment record | Approval by authorised role (BR-005) | [C] |
| OUT-08 | Investigation Report | As OUT-07 | Senior Claims Manager; onward recipients [Q] | Template sections; evidence reviewed; findings; investigator's observations | Structured investigation record | Approval by authorised role | [C] |
| OUT-09 | Review comments and history | On screen | Author, Manager, Auditor | Comments, returns, approvals with user and time | Reduce rework; accountability | — | [A] |
| OUT-10 | Audit trail | On screen; export [A] | Auditor, Manager, Administrator | Who did what, when, on which case | Accountability, compliance | Restricted access | [A] |
| OUT-11 | Operational metrics | On screen; export [A] | Senior Claims Manager | Cases by status, elapsed times, report return counts | Measure success criteria | — | [R] — PC-04 |
| OUT-12 | Notifications | In-app | All users | Assignment, return, approval | Prompt action | — | [R] — PC-05 |

**No output states or recommends a claim decision or a payable amount** (BR-001; X-2; OQ-10).

## 3. Illustrative Content of the Consolidated Claim Summary [R]

For discussion under OQ-19. Not a confirmed field list.

| Section | Example fields |
|---|---|
| Patient / claimant | Patient name, age, gender, relationship to insured, claimant name |
| Policy | Insurer, policy number, product, policy period, sum insured |
| Hospitalisation | Hospital name, admission date, discharge date, length of stay, treating doctor |
| Medical | Diagnosis, procedures, treatment given, relevant history noted |
| Billing | Bill number and date, line items by category, bill total, amount claimed |

## 4. Open Points

| Ref | Point |
|---|---|
| OQ-14 | File formats, size limits, how documents arrive |
| OQ-16 | Share of scanned and handwritten documents |
| OQ-17 | Languages |
| OQ-19 | Field lists; meaning of "investigation reports" |
| OQ-25, OQ-26 | Report formats and recipients |
| OQ-27 | Whether any outputs other than the two reports are needed |
