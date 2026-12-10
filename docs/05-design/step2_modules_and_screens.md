# Phase 6 · Step 2: Module Flow and Screens

| Item | Value |
|---|---|
| Version | 0.1 (proposal for project owner review) |
| Date | 2026-12-10 |
| Built from | Step 1 decisions DD-01–DD-17 (`design_workshop_log.md`), SRS v1.1, use cases UC-01–16, AC set |
| Status | **Agreed 2026-12-10.** The project owner accepted all the Q2 recommendations, recorded as DD-18 to DD-23 in the workshop log. |
| Out of scope here | Visual wireframes (Step 3), components and technology (Step 4 HLD), data model and APIs (Step 5 LLD) |

Tags: [C] confirmed, [DD] agreed in Step 1, [R] recommendation, [Q] open.

---

## 1. Modules

Each module is a business capability, not a software component. The technical split is decided in the HLD.

| ID | Module | Purpose | Journey stage | Main roles | Trace |
|---|---|---|---|---|---|
| M01 | Access & Work Queue | Sign-in, role-based landing page, queues, search, notifications | J0 | All | FR (auth/RBAC), DD-03, DEC-07 |
| M02 | Case Intake | Create a case, choose the intake route, upload documents one file at a time with metadata tags | J1 | R-CPE | DD-01, DD-04 |
| M03 | AI Preparation Engine (background) | OCR/reading, tag check, extraction, summary, gap list, mismatches, policy checks, confidence, retry | J2 | System (status visible to all) | DD-02, DD-05, DD-06 |
| M04 | Document Verification & Completeness | Resolve flags, checklist, requests for information, waivers, hand-off | J3 | R-CPE, R-SCM (critical waivers) | DD-07, DD-08 |
| M05 | Assessment Walkthrough | Item-by-item accept/correct/reject, medical vs non-medical lanes, ask-the-case Q&A, referral recommendation | J4 | R-CA, R-MR | DD-09, DEC-04 |
| M06 | Referral Management | Referral inbox, decision, investigation type, R-CIO assignment | J5 | R-SCM | DD-10 |
| M07 | Investigation Workspace | Plan, checklist per investigation type, field evidence upload (incl. mobile web), AI mapping, contradiction checks, Q&A | J6 | R-CIO | DD-11, DD-12 |
| M08 | Report Drafting | Full AI draft, traced statements, per-section refine/regenerate (limited), human-only sections 9–10, submit | J7 | R-CIO, R-CA | DD-13 |
| M09 | Review & Approval | Section comments, section diff, approve / return / reopen investigation | J8 | R-SCM | DD-14, DD-15 |
| M10 | Export & Closure | DOCX + PDF export, locked PDF, Close button, reopen | J9 | R-CPE, R-SCM | DD-16, DD-17 |
| M11 | Case Record & Audit Trail | Timeline, versions, every decision with user, time and reason; read-only views | All | All (read according to role) | NFR audit, AUD-01–07 |
| M12 | Configuration | Checklists (with critical flag), extraction fields, checks, clause categories, date conditions, templates, regeneration limits | Setup | R-SCM in wave 1 (R-ADM deferred) [Q] | FR-054, NFR-016, DEC-10 |
| M13 | Operational Dashboard | Queue ageing, turnaround, workload per R-CIO | Cross-cutting | R-SCM | PF-19, DEC-10 |

**Shared services used by many modules** (named here so the screens are consistent; designed in the HLD): Evidence Viewer (document beside its source page and highlight), Trace Link, Ask-the-Case Q&A, Status/Background Task indicator, Comments, Notifications.

---

## 2. Module Flow

```
                ┌──────────── M01 Access & Work Queue (every user starts here) ────────────┐
                │                                                                            │
  Reimbursement ─┐
                 ├─► M02 Intake ──► M03 AI Prep (bg) ──► M04 Doc Verification ──► M05 Assessment
  Cashless post- ┘        ▲               ▲  │ status       │  ▲                    │
  discharge (DD-04)       │               │  ▼              │  │ RFI loop           │ recommend referral?
                          │        new docs re-run          ▼  │                    │
                          └──── supplementary docs ◄── Awaiting Information         ├─ No ─► M08 Draft (Assessment Note)
                                                                                    │
                                                                                    └─ Yes ─► M06 Referral (R-SCM)
                                                                                                │ refer        │ no investigation
                                                                                                ▼              └──► M08 (Assessment Note)
                                                                                         M07 Investigation
                                                                                                │
                                                                                                ▼
                                                                         M08 Draft (Investigation Report)
                                                                                                │ submit
                                                                                                ▼
                                                                                    M09 Review (R-SCM)
                                                     return (section comments) ◄──────┤
                                                     reopen investigation ──► M07 ◄───┤ (DD-15)
                                                                                      │ approve
                                                       Investigation Report approved ─┼──► back to M05 Assessment (SRS §7.1)
                                                                                      ▼
                                                                         M10 Export & Close ──► Closed ──(R-SCM reopen)──► M05/M04
  M11 Audit trail records every step · M12 Configuration feeds M03/M04/M07/M08 · M13 reads all queues
```

### 2.1 Status ownership by module

| Status (SRS §7) | Set by module | Owner role in the queue |
|---|---|---|
| New | M02 | R-CPE |
| Processing | M03 | System (R-CPE watches) |
| Awaiting Information | M04 / M05 | R-CPE |
| Under Assessment | M04 hand-off / M09 (approved IR returns) | R-CA (+ R-MR items) |
| Under Investigation | M06 / M09 reopen | R-CIO |
| Report in Draft | M05 (no referral) / M07 | Author (R-CA or R-CIO) |
| Under Review | M08 submit | R-SCM |
| Returned for Correction | M09 | Author |
| Report Approved | M09 | R-CPE / R-SCM for export |
| Closed | M10 | none (read-only) |

[Q] An approved Assessment Note (no investigation): does it go straight to export, or back through assessment? Proposed: straight to M10 (see Q2-05).

---

## 3. Screen Inventory

27 screens. "Mobile" means it works in a phone browser (DD-12).

| ID | Screen | Module | Roles | Mobile |
|---|---|---|---|---|
| S01 | Sign-in | M01 | All | Yes |
| S02 | My Work Queue | M01 | All (content by role) | R-CIO only |
| S03 | Case Search | M01 | All (results by permission) | No |
| S04 | Notifications panel | M01 | All | Yes |
| S05 | Create Case | M02 | R-CPE | No |
| S06 | Document Upload & Tagging | M02 / M04 | R-CPE (R-CIO for evidence uses S20) | No |
| S07 | Case Overview (the "case home") | M11 | All | Read-only summary for R-CIO |
| S08 | Background Task Status (panel on S07) | M03 | All | Yes |
| S09 | Document Verification | M04 | R-CPE | No |
| S10 | Request for Information composer | M04 / M05 | R-CPE, R-CA | No |
| S11 | Waiver request & approval | M04 | R-CPE request, R-SCM approve | No |
| S12 | Assessment Walkthrough | M05 | R-CA, R-MR | No |
| S13 | Ask-the-Case (Q&A side panel) | shared | R-CA, R-MR, R-CIO | No |
| S14 | Referral Recommendation (dialog) | M05 | R-CA | No |
| S15 | Referral Inbox | M06 | R-SCM | No |
| S16 | Referral Decision | M06 | R-SCM | No |
| S17 | Investigation Plan | M07 | R-CIO | No |
| S18 | Verification Checklist workspace | M07 | R-CIO | No |
| S19 | Evidence Mapping review | M07 | R-CIO | No |
| S20 | Mobile Evidence Upload | M07 | R-CIO | **Yes (primary)** |
| S21 | Report Editor | M08 | R-CIO, R-CA | No |
| S22 | Report Review | M09 | R-SCM | No |
| S23 | Export & Close | M10 | R-CPE, R-SCM | No |
| S24 | Case Timeline & Audit | M11 | All (by permission) | No |
| S25 | Configuration console | M12 | R-SCM (wave 1) | No |
| S26 | Operations Dashboard | M13 | R-SCM | No |
| S27 | Reopen Case (dialog) | M10 | R-SCM | No |

---

## 4. Screen Specifications

Each screen uses the five-part format from the workshop brief: **user does / system does / information needed / output / next**.

### M01 Access & Work Queue

**S01 Sign-in**
- User does: signs in.
- System does: authenticates, loads the user's roles and permissions, records the sign-in.
- Information: user credentials, role assignment.
- Output: a session. If the user has several roles, they get a role switcher [Q Q2-01].
- Next: S02.

**S02 My Work Queue** (DD-03)
- User does: sees their cases, filters and sorts them, opens one.
- System does: lists the cases this role owns, grouped by status; shows ageing (days in status) and the background-task badge (DD-02), with flags for missing documents, low confidence or failed processing. R-SCM sees tabs: Referrals, Reviews, Waivers, Team.
- Information: case status, owner, timestamps, flags.
- Output: the chosen case.
- Next: S07, or the role's working screen directly (S09/S12/S18/S21/S22).

| Role | Default queue content |
|---|---|
| R-CPE | New, Processing, Awaiting Information, Report Approved (to export) |
| R-CA | Under Assessment (my cases), Returned for Correction (Assessment Notes) |
| R-MR | Medical items assigned to me, across cases |
| R-CIO | Under Investigation, Returned for Correction (Investigation Reports) |
| R-SCM | Referral inbox, Under Review, Waiver approvals, team overview |

**S03 Case Search**
- User does: searches by claim number, policy number, insured name, hospital or status.
- System does: returns only the cases this user is allowed to see, and logs searches for audit.
- Output / next: S07.

**S04 Notifications panel**
- Events: preparation done or failed, documents received, case assigned, waiver decided, report returned or approved, investigation reopened.
- In-app only in wave 1 [R]. Email is a later decision [Q Q2-02].

### M02 Case Intake

**S05 Create Case** (DD-01, DD-04)
- User does: enters the claim number, insurer, policy number, insured and patient, hospital, admission and discharge dates, and claim amount. Chooses the **intake route**: *Reimbursement* or *Cashless – post-discharge*.
- System does: checks fields and warns about duplicate claim numbers. For the cashless route, also asks for the pre-auth reference and the approved amount (read-only context).
- Information: claim identifiers; route.
- Output: a case in **New**.
- Next: S06.

**S06 Document Upload & Tagging** (DD-01)
- User does: uploads one file per document. For each file, chooses the document type (from config DT-) and adds tags: document date, source (claimant, hospital, insurer, other) and an optional note.
- System does: checks file type and size, detects duplicate files, stores them, and **starts AI preparation automatically** (DD-02). The status changes to **Processing**.
- Information: files and tags; the document-type list.
- Output: stored documents with tags; background tasks queued.
- Next: S07, with the S08 panel showing progress. The user can leave; the queue badge updates.
- Reused for supplementary documents during **Awaiting Information** (this restarts preparation for the affected outputs).

### M03 AI Preparation (background)

**S08 Background Task Status panel** (DD-02, DD-05, DD-06)
- User does: watches progress; selects "Re-upload" on a failed document.
- System does: shows each document as Queued, Processing, Done, Retrying or **Failed – re-upload**, plus case-level steps (Summary, Gaps, Mismatches, Policy checks). Retries automatically, then flags. Low-confidence results and tag mismatches are flagged, and the case still moves on (DD-05).
- Output: when every step is Done, or Failed and flagged, the case appears in the R-CPE verification queue.
- Next: S09.

The engine itself has no screen. What it produces is shown on S09, S12 and S07.

### M04 Document Verification & Completeness

**S09 Document Verification** (DD-05, DD-07, DD-08)
- Layout: checklist on the left (received / missing / flagged, each marked critical or non-critical); document viewer in the middle; AI extraction and flags on the right.
- User does: confirms or corrects the type and tags of each document, resolves flags, re-uploads failed documents, then deals with the gaps in one of three ways: request information (S10), waive (S11), or leave it flagged.
- System does: keeps the checklist current. **"Send to assessment"** is enabled once every flag on uploaded documents is resolved, even if documents are still missing (DD-07). Missing items move forward as visible gaps.
- Information: checklist CL- (with the critical flag), extracted fields, flags.
- Output: case → **Under Assessment**.
- Next: R-CA queue → S12.

**S10 Request for Information composer**
- User does: chooses the gaps, edits the letter the AI drafted, chooses the recipient (claimant or hospital), and marks it sent. In wave 1 the letter goes out through the client's own channel [A, no integration].
- System does: drafts the letter from the gaps and template, records it, sets **Awaiting Information**, and starts an ageing clock.
- Output: a request-for-information record and a paused case.
- Next: S06 when documents arrive (this restarts preparation), then S09 or S12.

**S11 Waiver** (DD-08)
- For a non-critical document, R-CPE waives it with a reason, and it takes effect immediately.
- For a critical document, R-CPE requests a waiver with a reason. It goes to the R-SCM Waivers tab, and R-SCM approves or rejects it with a reason.
- Output: a waiver record in the audit trail; the checklist is updated.

### M05 Assessment Walkthrough

**S12 Assessment Walkthrough** (DD-09, DEC-04)
- Layout: section navigator (Claim Summary · Document Findings · Mismatches · Policy & Clause Checks · Missing Documents · My Findings); each item is a card with the AI statement, confidence, source link, an **owner lane badge (Medical / Non-medical)**, and the actions Accept / Correct / Reject plus a reason. An evidence viewer is beside it; Ask-the-Case (S13) is available.
- User does:
  - R-CA works non-medical items, can re-tag items, adds its own findings, and settles conflicts.
  - R-MR works medical items at the same time.
  - Either can raise a request for information (S10).
- System does: records every decision with the user, time and reason (BR-001); shows a progress tally of open / accepted / corrected / rejected items; warns when R-CA and R-MR disagree on an item; and blocks completion until every item has a decision.
- Information: prepared case output, flagged gaps, clause categories, date conditions.
- Output: confirmed findings and a **referral recommendation** (S14).
- Next: no referral → **Report in Draft** (Assessment Note) → S21. Referral → S15.

**S13 Ask-the-Case** (shared)
- User asks a question in plain language. The system answers **only from the case's own documents**, citing pages. Answers are advisory; an answer becomes a finding only when the user adds it as one.
- The question-and-answer log is kept for audit [R].

**S14 Referral Recommendation** (DD-10)
- R-CA chooses Refer / Don't refer, a suggested investigation type (I1–I10) and the triggering findings, and gives a reason.

### M06 Referral Management

**S15 Referral Inbox**: a list of recommended referrals with age and suggested type.

**S16 Referral Decision** (DD-10)
- R-SCM reviews the referral pack (summary, triggering findings, evidence links), then chooses:
  - **Refer**: picks the investigation type and scope notes, and assigns an R-CIO, with each R-CIO's workload shown. The case becomes **Under Investigation**.
  - **Return to assessor**, with a comment.
  - **No investigation**: the case goes to drafting the Assessment Note.
- A reason is required for every decision.

### M07 Investigation Workspace

**S17 Investigation Plan**
- The system suggests a checklist for the investigation type (from the type-specific sections of the template). R-CIO adds or removes points, gives reasons, and sets a target date. A turnaround clock is shown [R; target value from the client, Q].

**S18 Verification Checklist workspace**
- Each point shows status (Open / Confirmed / Contradicted / Unverifiable), linked evidence and notes. Ask-the-Case is available. The system flags contradictions between new evidence and the claim documents.
- "Ready to draft" is enabled when every point has a status.

**S19 Evidence Mapping review** (DD-11)
- After an upload, the AI proposes "this photo/note supports point X". R-CIO accepts, re-maps or rejects each proposal. Items the AI cannot read are flagged (handwritten or regional-language notes; RK: to be checked with client samples).
- A manual entry form is always available as a fallback.

**S20 Mobile Evidence Upload** (DD-12)
- A phone-browser page: choose an assigned case → take a photo or upload a file → choose an evidence type → add a short note → submit. The page also gives a read-only case summary and the checklist.
- Uploads land in S19 for mapping on desktop. If the connection is poor, the page retries or queues the upload [Q Q2-04].

### M08 Report Drafting

**S21 Report Editor** (DD-13)
- Layout: the template sections in order (Investigation Report sections 0–12, or the Assessment Note outline). Each AI sentence has a **trace chip**; clicking it opens the source evidence.
- User does: edits text, uses **Refine** or **Regenerate** on a section (with a counter showing what is left, e.g. "2 of 3 left"; the limit is configurable), writes **sections 9 Observations and 10 Conclusion**, and submits.
- System does:
  - Builds the full draft only from confirmed findings.
  - Regeneration changes only that section, using its traced findings.
  - The Regenerate action is not available in sections 9 and 10.
  - Each version is saved.
  - Before submitting, checks that every mandatory section is filled in and warns about untraced text that was edited by hand [Q Q2-03].
- Output: status **Under Review**.
- Next: S22.
- When the report is returned, only the sections the reviewer commented on can be edited (DD-14).

### M09 Review & Approval

**S22 Report Review** (DD-14, DD-15)
- Layout: the report with trace chips; a **section diff** when the report is resubmitted; a comment box on each section.
- R-SCM chooses one of three actions:
  - **Approve**: blocked while any mandatory section is incomplete. Status → **Report Approved**.
  - **Return for correction**: needs at least one section comment. Status → **Returned for Correction**; only the commented sections unlock.
  - **Reopen investigation**: needs a reason. Status → **Under Investigation**; the draft is locked (DD-15).
- Next:
  - An approved Investigation Report goes back to **Under Assessment** (SRS §7.1), so the assessor can take it into account. Then on to an Assessment Note or export [Q Q2-05].
  - An approved Assessment Note goes to S23.

### M10 Export & Closure

**S23 Export & Close** (DD-16, DD-17)
- User does: chooses export (DOCX + PDF), downloads, sends to the insurer outside the System, then presses **Close** (a separate action).
- System does: renders the final document from the template with no DRAFT banner, adds the sign-off block and the evidence index if one is configured, locks and stores the PDF, records who exported it and when, and allows repeated exports. **Close** sets **Closed** (read-only).
- Next: none. Reopening is through S27.

**S27 Reopen Case** (DD-17): R-SCM only. A reason is required, and the user picks the status to return to (Awaiting Information or Under Assessment).

### M11 Case Record & Audit

**S07 Case Overview**: the case's home page. It shows the header (identifiers, route, status, owner, ageing), the S08 panel, document count, open flags, key findings, the status path so far, and links into the working screen for the user's role.

**S24 Case Timeline & Audit**: every event in time order (uploads, AI runs, accept/reject decisions with reasons, waivers, referrals, versions, exports), filterable. Read-only. Can be exported for audit [R].

### M12 Configuration (R-SCM, wave 1)

**S25 Configuration console**: one tab for each configurable item:
- document types;
- checklists (each item marked critical or non-critical);
- extraction fields;
- checks;
- policy clause categories;
- date conditions;
- report templates;
- regeneration limits;
- investigation types and checklists.

Every change gets a version and an audit entry. The config schemas already exist in `client-inputs/config-templates/`.

### M13 Operational Dashboard

**S26 Operations Dashboard**: queue counts by status, ageing buckets, turnaround by stage, R-CIO workload, failed-preparation count, waiver and return rates. Wave 1 is read-only with no export [R].

---

## 5. Screen Flow by Role

| Role | Typical path |
|---|---|
| R-CPE | S01 → S02 → S05 → S06 → (S08) → S09 → [S10 / S11] → send to assessment … later S23 → Close |
| R-CA | S02 → S12 (+S13) → S14 → [no referral] S21 → submit … returned → S21 |
| R-MR | S02 (medical items) → S12 medical lane (+S13) |
| R-SCM | S02 tabs → S15 → S16 · S11 approvals · S22 → approve / return / reopen · S23 · S27 · S25 · S26 |
| R-CIO | S02 → S17 → S18 ⇄ S19 (+S13) · S20 from the field → S21 → submit |

---

## 6. Permission Matrix (screen × role)

E = edit/act · V = view · — = no access.

| Screen | R-CPE | R-CA | R-MR | R-CIO | R-SCM |
|---|---|---|---|---|---|
| S05/S06 Intake | E | — | — | — | V |
| S09 Verification | E | V | — | — | V |
| S10 Request for information | E | E | V | — | V |
| S11 Waiver | E (request; non-critical waive) | — | — | — | E (critical) |
| S12 Walkthrough | V | E (non-medical + arbitration) | E (medical) | V | V |
| S14 Recommendation | — | E | — | — | V |
| S15/S16 Referral | — | V (own) | — | — | E |
| S17–S20 Investigation | — | V | — | E (assigned) | V |
| S21 Editor | — | E (Assessment Note) | — | E (Investigation Report) | V |
| S22 Review | — | V | — | V | E |
| S23 Export/Close | E | — | — | — | E |
| S24 Audit | V | V | V | V | V |
| S25 Config | — | — | — | — | E |
| S26 Dashboard | — | — | — | — | V |

This needs to match `client-inputs/config-templates/roles_permissions.sample.json`. Differences go to Step 5.

---

## 7. Step 2 Decisions Needing You

| ID | Question | Options | My recommendation |
|---|---|---|---|
| Q2-01 | Can one user hold several roles (e.g. R-CA + R-MR)? | A one role per user · B several roles with a role switcher | B. Smaller teams overlap; the audit records the role used for each action |
| Q2-02 | Notifications channel in wave 1 | A in-app only · B in-app + email | A. Email needs a mail integration, and our assumption is no integrations |
| Q2-03 | Text the author types by hand in an AI-drafted section has no trace link. What happens? | A allowed and shown as "author text" · B block submit until it is linked | A. Authors must be free to write; the reviewer sees what is untraced |
| Q2-04 | Mobile upload with a poor connection | A retry in the browser while the page is open · B a true offline queue (PWA) | A for wave 1. Offline adds complexity |
| Q2-05 | After an Investigation Report is approved, what happens to the case? | A back to R-CA, who writes an Assessment Note including the IR findings, then that note is reviewed · B the IR itself is the final output, exported directly | Needs the client's practice. A follows SRS §7.1 as written |
| Q2-06 | Should R-SCM be able to reassign a case at any stage (absence, workload)? | A yes, with a reason · B only at referral | A. PF-17 already covers it |

## 8. Challenges Raised During Step 2

| ID | From | Challenge | Handling |
|---|---|---|---|
| CHG-03 | UI/UX | 27 screens is a lot for wave 1 | Several are dialogs or panels (S08, S11, S13, S14, S27). There are about 18 full screens |
| CHG-04 | Project Manager | M12 Configuration and M13 Dashboard can grow without limit | Wave 1 keeps them as basic forms and a read-only dashboard. No custom reports |
| CHG-05 | Solution Architect | S13 Ask-the-Case must not drift into general chat | Answers come only from the case documents, with citations required. If there is no citation, the System says it can't answer |
| CHG-06 | Business Analyst | R-MR's scope beyond medical items is still open (OI-03) | The lane design allows re-tagging, so either answer fits without redesign |
| CHG-07 | Client Representative | The request-for-information letter is "sent" outside the System | Accepted for wave 1. The audit trail records "marked sent" by the user |

## 9. Changes to Carry into SRS v1.2 (in addition to Step 1's three)

- Intake route field (Reimbursement / Cashless post-discharge) on the case (DD-04).
- Critical flag on checklist items; waiver approval by R-SCM (DD-08).
- Section-level comments and diff in review (DD-14).
- Close as an explicit action, with repeated export (DD-17).
- Ask-the-Case answers only from case documents (CHG-05).
