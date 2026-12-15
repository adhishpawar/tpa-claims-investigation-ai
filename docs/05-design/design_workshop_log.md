# Phase 6 — Solution Design Workshop Log

| Item | Detail |
|---|---|
| Project | AI-Assisted Insurance Claims Investigation & Assessment System |
| Document | `docs/05-design/design_workshop_log.md` — running record of the design workshop |
| Started | 2026-12-10 |
| Baseline | `BRD.md` v1.1, `SRS.md` v1.1, `use_cases.md`, `acceptance_criteria.md`, `decision_log.md` (DEC-01 to DEC-10) |
| Current step | **Step 1 — End-to-End User Journey** |

> **Baseline status.** These requirement documents are reviewed internally and include the project owner's decisions. They have **not** been signed off by the Client: no sponsor has been named (DEC-02), and 40 questions remain open. Design built on them carries that risk. Where a design choice depends on an open question, this log marks it.

---

## 1. Workshop Sequence

| Step | Topic | Status |
|---|---|---|
| 1 | End-to-end user journey | **In progress** |
| 2 | Module-wise flow and screens | Not started |
| 3 | UI/UX wireframes and mockups | Not started |
| 4 | High-Level Design | Not started |
| 5 | Low-Level Design | Not started |

## 2. Draft End-to-End Journey (for discussion)

| Stage | Name | Main actor | AI role | Source |
|---|---|---|---|---|
| J0 | Sign in and role-based work queue | All wave 1 roles | — | FR-003, FR-050, FR-051 |
| J1 | Case intake: create the case and upload documents | R-CPE | — | UC-01 |
| J2 | AI preparation: classify, extract, consolidate, check | System | Heavy | FR-008 to FR-032, §7.2 |
| J3 | Document verification and completeness | R-CPE | Assist | UC-02, UC-04 |
| J4 | Assessment walkthrough: summary, findings, policy, medical | R-CA with R-MR | Assist (joint walkthrough) | UC-03, UC-05, UC-06 |
| J5 | Referral decision | R-SCM | — | FR-004, BR-019 |
| J6 | Investigation workspace | R-CIO | **Heaviest** | UC-09, survey §3.2 |
| J7 | Report drafting: AI formats, author writes conclusions | R-CA / R-CIO | Draft and format | UC-08, UC-09, SRS §7.5 |
| J8 | Review and approval | R-SCM | — | UC-10 |
| J9 | Export and close | R-SCM / author | — | FR-043, FR-058 |
| Loops | Information requests; supplementary documents; return for correction; reopen | Various | Re-analysis | UC-07, UC-11, UC-16 |

## 3. Agreed Design Decisions

| ID | Decision | Stage | Date |
|---|---|---|---|
| DD-01 | (DQ-01 → A) Documents are uploaded one file per document. At upload the user adds metadata tags to each file (for example document type, date, source). Splitting a bundle is out for wave 1. | J1 | 2026-12-10 |
| DD-02 | (DQ-03 → A) AI preparation starts by itself in the background once files are uploaded. The UI shows the status of each background task and of each document (for example Queued, Processing, Done, Failed), and updates as it changes. New documents start the preparation again. | J1–J2 | 2026-12-10 |
| DD-03 | (DQ-04 → A) After sign-in, each user lands on the work queue for their role. | J0 | 2026-12-10 |
| DD-04 | (DQ-02 → B) Two intake pipelines feed one shared core: assessment, referral, investigation, report and review. Reimbursement claims are fully in wave 1. Cashless claims are in wave 1 only after discharge, when referred for investigation, and then follow the reimbursement path from R6 onwards. Live pre-authorisation and enhancement decisions (IRDAI 1-hour / 3-hour limits) are deferred to wave 2. No change to scope. | J1–J9 | 2026-12-10 |
| DD-05 | (J2) Low-confidence AI results, and tags that don't match the document, are flagged and the case moves on to J3. A person resolves them in J3/J4. Nothing reaches a report until a person confirms it (BR-001). Every finding shows its source page and confidence. | J2 | 2026-12-10 |
| DD-06 | (J2-b) If a document fails to process, the System retries automatically. If it still fails, the document shows "Failed – re-upload" on the case. The case stays with its current owner; there is no separate exceptions queue. | J2 | 2026-12-10 |
| DD-07 | (J3) A case can be sent to assessment while documents are still missing. The Assessor sees the gaps flagged and can work on the parts the gaps don't affect. "Send to assessment" stays disabled until every flag on uploaded documents is resolved. | J3 | 2026-12-10 |
| DD-08 | (J3-b) Waivers depend on how critical the document is. R-CPE can waive non-critical documents, with a reason. A waiver for a critical document needs R-SCM approval (FR-023, FR-058). Whether a document is critical is set per checklist item in config CL-; the client confirms which items are critical (linked to OQ on checklists). | J3 | 2026-12-10 |
| DD-09 | (J4) R-CA and R-MR work at the same time on items the AI has tagged medical or non-medical. Each item shows its owner. Either reviewer can re-tag an item. R-CA owns the case overall and settles conflicts. How far R-MR can comment beyond medical items is still open (OI-03 / OQ-07). | J4 | 2026-12-10 |
| DD-10 | (J5) A referral starts only when R-CA recommends it. R-SCM then refers the case (choosing an investigation type and assigning an R-CIO), sends it back, or proceeds without investigation, and records a reason. Wave 1 has no rule-based red-flag suggestions; they can be reconsidered once the client supplies its red-flag rules. | J5 | 2026-12-10 |
| DD-11 | (J6) The R-CIO uploads raw field evidence: notes, photos, statements and recordings. The AI maps each item to the verification checklist points for the investigation type, and the R-CIO confirms or corrects each mapping. Manual form entry is always available as a fallback. Every point ends as confirmed, contradicted or unverifiable, with evidence links. Whether handwritten or regional-language notes can be read reliably still needs to be checked. | J6 | 2026-12-10 |
| DD-12 | (J6) In wave 1, R-CIO can use a phone browser to upload evidence and view case details. The full workspace stays desktop. There is no native app. Scope note: the current NFRs don't cover mobile, so the NFR set needs one more requirement at the next SRS revision. | J6 | 2026-12-10 |
| DD-13 | (J7) The AI writes a full draft from confirmed findings only, and the author edits it. Every sentence carries a trace link to its evidence. The author can ask the AI to refine or regenerate one section at a time; the number of times per section is limited and configurable. A regeneration uses only that section's traced, confirmed findings and replaces only that section. Sections 9 (Observations) and 10 (Conclusion) are written by a person only, and the AI cannot generate them. Each version is kept for audit. | J7 | 2026-12-10 |
| DD-14 | (J8) R-SCM returns a report by commenting on specific sections. Only those sections can be edited or regenerated (DD-13). On resubmission R-SCM sees a section-level diff. Approval is blocked while any mandatory section is incomplete. | J8 | 2026-12-10 |
| DD-15 | (J8, resolves OI-05) R-SCM can choose "Reopen investigation" during review and must give a reason. The case goes back to the R-CIO (J6) with all evidence kept. The draft report is locked until the investigator resubmits. This needs a new transition, Under Review → Under Investigation, at the next SRS revision (§7.1). | J8 | 2026-12-10 |
| DD-16 | (J9) An approved report exports as both DOCX and PDF. The PDF is the official, locked copy, stored with a record of who exported it and when. The DOCX is for format adjustments outside the System, and those adjustments are not traced. The final export has no DRAFT banner, carries a sign-off block, and includes an evidence index if one is configured. | J9 | 2026-12-10 |
| DD-17 | (J9) A case is closed only with an explicit Close button (R-CPE/R-SCM). It can be exported more than once before closing. A closed case is read-only, and R-SCM can reopen it with a reason. | J9 | 2026-12-10 |

**Step 1 (End-to-End User Journey) is agreed (2026-12-10).** Changes to carry into SRS v1.2: mobile-web upload NFR (DD-12), limited section regeneration (DD-13), Under Review → Under Investigation transition (DD-15).

**Step 2 (Module Flow and Screens): proposal written in one pass at the project owner's request (2026-12-10).** See `step2_modules_and_screens.md`: 13 modules, 27 screens, screen flow by role, permission matrix. Six decisions were waiting for the project owner (Q2-01 to Q2-06).

| ID | Decision (accepted 2026-12-10, all as recommended) |
|---|---|
| DD-18 | (Q2-01) A user can hold several roles and switches between them. The audit trail records which role was used for each action. |
| DD-19 | (Q2-02) Wave 1 notifications are in-app only. No email. |
| DD-20 | (Q2-03) Text the author writes by hand is allowed and labelled "author text" (untraced), and the reviewer can see it. |
| DD-21 | (Q2-04) Mobile upload retries in the browser while the page is open. There is no offline queue in wave 1. |
| DD-22 | (Q2-05) An approved Investigation Report goes back to R-CA, who writes an Assessment Note that includes its findings. The note goes through review, then export (SRS §7.1). This should be checked against the client's practice. |
| DD-23 | (Q2-06) R-SCM can reassign a case at any stage, with a reason (PF-17). |

**Step 2 is agreed (2026-12-10).**

**Step 3 (Wireframes): first draft for review (2026-12-10), format chosen by the project owner: clickable HTML (`wireframes.html`).** All screens S01–S27 are now drawn (several share a page; S08, S13 and S14 appear as panels). Walkthrough gaps fixed 2026-12-10: Assessment Note editor and review, role-based access, review shows the submitted text; each screen is marked for AI use (see `ai_usage_map.md`). **Step 3 and the AI usage map agreed by the project owner 2026-12-10.**

**Step 4 (HLD): started 2026-12-10. Draft v0.1 written 2026-12-11** from HD-01 to HD-08 (hld.md, with case_lifecycle_ai_flow.html as the visual walkthrough). Awaiting review.

## 4. Open Design Questions

| ID | Question | Stage | Options on the table | Status |
|---|---|---|---|---|
| DQ-01 | How does a claim enter the System? | J1 | A manual case plus upload · B upload a claim bundle and let the System split it · C intake from an existing system | Closed → DD-01 |
| DQ-02 | Does the System cover the cashless pre-authorisation stage (decisions within hours) or start at discharge / reimbursement? | J1–J4 | A post-discharge and reimbursement only · B both, with a fast path for cashless · C reimbursement first, cashless later · D (proposed by the project owner) two separate pipelines | Closed → DD-04 |
| DQ-03 | When does AI preparation start? | J1–J2 | A automatically on upload · B when the user clicks "Prepare case" | Closed → DD-02 |
| DQ-04 | Where does a user land after sign-in? | J0 | A role-based work queue · B search-first | Closed → DD-03 |

## 5. Challenges Raised

| # | Perspective | Challenge | Response |
|---|---|---|---|
| CHG-01 | Project Manager | The documents are called "signed-off", but they are not client-approved | Noted in the baseline status above. Proceed, and flag the dependencies |
| CHG-02 | Business Analyst | "Do not assume every claim follows the same workflow." Cashless and reimbursement claims, and referred and non-referred cases, differ | DQ-02 is raised. Branches are shown in J5 |

### Step 4 (HLD) decisions

| ID | Decision | Date |
|---|---|---|
| HD-01 | (HLD-Q1 → A) Claim data and AI processing run in an India-region cloud, using hosted AI models in that region. The AI model sits behind a swappable interface, so a later move to on-premise or another provider needs no redesign. Pending client confirmation of its data policy (DPDP Act 2023, IRDAI outsourcing rules). | 2026-12-11 |
| HD-02 | (HLD-Q2) Each case gets its own search index, and the agent for a case can open only that index. One shared read-only index holds reference material: policy wordings, clause categories, investigation checklists. Case indexes follow the case's retention and deletion. Cross-case pattern analysis is out of wave 1; if added later, it is a separate, governed feature. | 2026-12-11 |
| HD-03 | (HLD-Q3) The agent (F1–F4) uses a fixed set of read-only tools: search the case documents, search the reference material, read a page, compare values, check a date condition, and return findings with citations. Each run has a step cap (about 8–10; the exact value is configurable). Every step is logged. If the agent finds nothing, it says so and lists what it searched. The agent never writes to the case; the backend stores its output as unconfirmed proposals. | 2026-12-11 |
| HD-04 | (HLD-Q4) AI quality is gated by a test set built from the client's samples, with personal details removed, plus pass marks for each AI function. The test set covers extraction, classification, check findings (true and false hits) and whether cited pages support the answer. Any change to a model or prompt must pass it before release. A shadow pilot with real users then confirms quality before go-live. The client sets the pass marks, starting from proposed values (for example, at least 95% on key fields and 100% correct citations). Needs the client's samples and SME time (client pack part B). | 2026-12-11 |
| HD-05 | (HLD-Q5) The backend sends AI work to the AI service as queued jobs. Only Ask-the-case questions (S13) get a direct, streamed answer. Jobs run in this order: (1) read and extract, one job per file (OCR, classify, pull fields, index); (2) fan-out: one agent task per requirement or checklist item (F1, F3, F4), each running its own ReAct loop in parallel within the step cap, producing unconfirmed proposals with citations; (3) a person (CA or MR) confirms, edits or rejects each proposal; (4) fan-in: drafting (F8) uses confirmed findings only. Each job shows its state (queued, running, done, failed) on the live status screen and retries on its own (DD-02, DD-06). A failed requirement does not block the others. The number of jobs running at once is limited per case to control cost and rate limits. | 2026-12-11 |
| HD-06 | (HLD-Q6) The record of every AI step is kept under the case, in its audit trail, next to the human actions. Each record holds the reasoning, the tool used and what came back, the model and prompt version, the citations, and who confirmed, edited or rejected the result and when. This gives one trail from a report sentence to a confirmed finding, the agent's steps and the source pages, shown on S24. The record follows the case's retention and deletion (HD-02, DPDP Act). Monitoring gets only operational metrics (speed, cost, errors) with no personal data. Retention period for detailed step logs: open, client to confirm. | 2026-12-11 |
| HD-07 | (HLD-Q7) User accounts are managed inside the app, with no dependency on the client's company login. Because the app owns sign-in, it must provide: securely stored passwords; two-step login (mandatory for R-SCM and admin, recommended for all); self-service reset; lockout after failed attempts; session timeout; prompt disabling of leavers, with a periodic access review report for R-SCM. Roles, multi-role users (DD-18) and case assignment are held in the app. The backend checks every request, AI calls included, so an agent only works on a case the user may open. The design keeps sign-in behind its own interface, so a company login can be added later without changing roles. Needs NFRs in SRS v1.2. | 2026-12-11 |
| HD-08 | (HLD-Q8) In wave 1, R-CPE creates cases by hand (S05) and uploads documents (S06), for both reimbursement claims and cashless claims referred after discharge. The backend has one intake point (case and documents in); a later feed from the claim system (API or file drop) will plug into that same point without changing the core. The claim number is unique and checked for duplicates, so a later feed can match existing cases. The client should confirm monthly case and document volumes to size the feed decision. | 2026-12-11 |
