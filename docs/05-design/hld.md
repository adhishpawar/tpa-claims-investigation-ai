# High-Level Design: AI-Assisted Insurance Claims Investigation & Assessment System

| | |
|---|---|
| Version | 0.1 (draft for review) |
| Date | 2026-12-11 |
| Inputs | SRS v1.1, design_workshop_log.md (DD-01 to DD-23, HD-01 to HD-08), step2_modules_and_screens.md, wireframes.html, ai_usage_map.md, case_lifecycle_ai_flow.html |
| Status | Draft. No products or frameworks are chosen in this document (workshop rule). |

---

## 1. Context and scope

The system supports a health TPA's claim processing team, medical reviewers, investigators and managers. It covers a claim from case creation, through document checks, assessment, referral and field investigation, to the Investigation Report, the Assessment Note, export and close.

**Wave 1 scope**
- Reimbursement claims, end to end.
- Cashless claims only when referred after discharge.
- Manual case creation and document upload (HD-08).

**Out of wave 1**
- Live pre-authorisation and enhancement.
- A feed from the claim system.
- Cross-case analysis (HD-02).
- Rule-based red flags (DD-10).
- Admin and auditor roles (R-ADM, R-AUD).

**Principles that shape every component**

| # | Principle | Source |
|---|---|---|
| P1 | The system never approves or rejects a claim. The AI proposes; people confirm. | BR-001 |
| P2 | Every AI output cites the case pages or policy clauses it used. | SRS, DD-13 |
| P3 | AI output is stored as an unconfirmed proposal until a person accepts it. | HD-03 |
| P4 | Every human action and every AI step is in the case audit trail. | HD-06 |
| P5 | The backend checks role and case access on every request, AI calls included. | HD-07 |
| P6 | AI models sit behind a swappable interface, and a release gate guards quality. | HD-01, HD-04 |

**Users:**
- **R-CPE** (claim processing executive): creates cases, uploads and verifies documents, requests waivers, exports.
- **R-CA** (claims assessor): runs the assessment and recommends referral.
- **R-MR** (medical reviewer): reviews medical items, in parallel with the R-CA.
- **R-CIO** (claims investigation officer): plans and carries out the field investigation, partly on mobile.
- **R-SCM** (senior claims manager): approves critical waivers, decides referrals, reviews, reassigns, closes and reopens, and configures the system.

Users may hold more than one role (DD-18).

---

## 2. Solution shape

There are three tiers (DEC-08), plus supporting stores.

```mermaid
flowchart LR
  subgraph Client["Users (desktop browser; mobile browser for R-CIO)"]
    UI[Web UI<br/>27 screens S01–S27]
  end

  subgraph Backend["Backend (system of record)"]
    API[API & access check<br/>accounts, roles, case access]
    CASE[Case & workflow<br/>statuses, assignment, reassign, reopen]
    DOC[Document service<br/>upload, tags, flags, waivers]
    ASSESS[Findings service<br/>proposals → confirmed findings]
    REP[Report service<br/>IR + Assessment Note, versions, comments, diff]
    EXP[Export service<br/>DOCX + locked PDF]
    AUD[Audit trail<br/>human actions + AI steps]
    CFG[Configuration<br/>checklists, critical flags, limits]
    NOTIF[In-app notifications]
    JOBS[Job orchestrator<br/>queue, retries, per-case limits]
  end

  subgraph AI["AI service"]
    PREP[Preparation workers<br/>F5 read/extract/index, F7 summary]
    AGENT[Agent runtime<br/>F1–F4, fixed read-only tools, step cap]
    GEN[Generation<br/>F6 letter, F8 drafting]
    MODEL[Model interface<br/>swappable hosted models]
  end

  subgraph Stores["Stores (India region)"]
    DB[(Case database)]
    FILES[(Document storage)]
    CIDX[(Per-case search indexes)]
    RIDX[(Shared reference index<br/>policy wordings, checklists)]
  end

  UI --> API
  API --> CASE & DOC & ASSESS & REP & EXP & CFG & NOTIF
  CASE & DOC & ASSESS & REP --> JOBS
  JOBS --> PREP & AGENT & GEN
  API -- "Ask-the-case: direct, streamed" --> AGENT
  PREP & AGENT & GEN --> MODEL
  PREP --> FILES & CIDX
  AGENT --> CIDX & RIDX & FILES
  PREP & AGENT & GEN -- "results as proposals + step records" --> ASSESS & AUD
  CASE & DOC & ASSESS & REP & EXP --> DB
  DOC & EXP --> FILES
  AUD --> DB
```

Rules for how the parts talk to each other:
- Only the backend writes to the case. The AI service reads case material and returns results; the backend stores them as proposals (P3).
- AI work flows through the job orchestrator, except Ask-the-case questions (HD-05).
- The UI never talks to the AI service directly.

---

## 3. Components

### 3.1 Web UI
- 27 screens, as in step2_modules_and_screens.md and wireframes.html.
- Role-based landing page: the work queue (DD-03), with a role switcher (DD-18).
- Live status for background work (DD-02), from the job orchestrator.
- Mobile browser upload for R-CIO, with in-browser retry and no offline mode (DD-12, DD-21).
- AI output is shown with its citations and with accept, correct and reject controls.

### 3.2 Backend modules

| Component | Responsibilities | Modules / screens | Decisions |
|---|---|---|---|
| API & access check | Accounts, sign-in, two-step login, lockout, session timeout; role and case-assignment check on every call | M01 / S01–S04 | HD-07, DD-18 |
| Case & workflow | Case record, intake route, statuses and transitions, assignment and reassignment with a reason, reopen, manual close | M02, M06, M10 / S05, S14–S16, S27 | DD-04, DD-10, DD-15, DD-17, DD-23 |
| Document service | One stored file per document, metadata tags, flags, request letters, waivers by criticality, hand-off blocking | M02, M04 / S06, S09–S11 | DD-01, DD-05–DD-08 |
| Findings service | Stores AI proposals; records accept, correct or reject with the user and time; confirmed findings feed drafting | M05, M07 / S12, S17–S19 | DD-09, DD-11, HD-03 |
| Report service | IR and Assessment Note drafts, versions, author-text labels, limited section regeneration, human-only sections, section comments, diff, section locking | M08, M09 / S21, S22 | DD-13, DD-14, DD-20, DD-22 |
| Export service | DOCX + locked, official PDF; can be exported again | M10 / S23 | DD-16 |
| Audit trail | Time-ordered record of human actions and AI steps for each case; timeline view | M11 / S24 | HD-06 |
| Configuration | Checklists, critical-document flags, regeneration limit, agent step cap, pass marks | M12 / S25 | DD-08, DD-13, HD-03 |
| Notifications | In-app notifications only | S04 | DD-19 |
| Job orchestrator | Queue, job states (queued, running, done, failed), retries, dependencies, per-case limit on concurrent jobs | M03 / S08 | DD-02, DD-06, HD-05 |
| Operations dashboard | Queue health, turnaround times, AI cost and error rates (no personal data) | M13 / S26 | HD-06 |

### 3.3 AI service

| Part | Functions | Type | Reads | Writes |
|---|---|---|---|---|
| Preparation workers | F5 read scans, check tags, extract fields; F7 claim summary; build the case index | Other AI (single step) | The uploaded file | Extracted fields and flags (as proposals), the case index |
| Agent runtime | F1 policy and cross-document checks; F2 Ask-the-case; F3 verification points; F4 evidence mapping and contradictions | Agentic RAG | That case's index, the reference index, pages | Nothing in the case; returns findings with citations |
| Generation | F6 request letter; F8 IR / Assessment Note draft and section regeneration | Other AI (no free search) | Gap list (F6); confirmed findings only (F8) | Draft text with a source for each sentence |
| Model interface | One internal interface to the hosted models; model and prompt versions are recorded | — | — | — |

---

## 4. Main data flow: one case from start to end

The visual version is case_lifecycle_ai_flow.html.

```mermaid
sequenceDiagram
  autonumber
  actor CPE as R-CPE
  actor CA as R-CA / R-MR
  actor SCM as R-SCM
  actor CIO as R-CIO
  participant BE as Backend
  participant Q as Job orchestrator
  participant AI as AI service

  CPE->>BE: Create case (S05), upload files (S06)
  BE->>Q: One preparation job per file
  Q->>AI: F5 read/extract/index, F7 summary
  AI-->>BE: Fields, flags, summary (proposals) + step records
  CPE->>BE: Confirm flags (S09), send letter (F6, S10), waivers (S11)
  BE->>Q: Fan-out: one F1 agent task per checklist item
  Q->>AI: Agents run in parallel (step cap)
  AI-->>BE: Findings with citations (unconfirmed)
  CA->>BE: Accept / correct / reject (S12); Ask-the-case F2 (S13, direct)
  CA->>BE: Recommend referral (S14)
  SCM->>BE: Decide, assign R-CIO (S15/S16)
  BE->>Q: F3 verification points
  CIO->>BE: Edit plan (S17); upload evidence from mobile (S20)
  BE->>Q: F5 on evidence, then F4 mapping per point
  CIO->>BE: Confirm mappings (S18/S19)
  BE->>Q: Fan-in: F8 draft from confirmed findings
  CIO->>BE: Edit IR, write human-only sections, submit (S21)
  SCM->>BE: Comment / approve / reopen (S22)
  CA->>BE: Assessment Note (F8 assisted), submit
  SCM->>BE: Review, export DOCX + PDF, Close (S23)
```

**Statuses**

```
New → Preparing → Doc check → In assessment → Referred → Under investigation
    → Report draft → Under review → (Assessment Note) → Closed
```

Two transitions go backwards:
- Under review → Under investigation, when the R-SCM reopens the investigation (DD-15).
- Closed → reopened, with a reason (DD-17).

Reassignment is possible at any stage (DD-23).

---

## 5. AI service design

### 5.1 Where AI acts

| Function | Screen | Type | Human gate |
|---|---|---|---|
| F5 read, check tags, extract | S06, S08, S09, S20 | Other AI | Confirm or correct flags |
| F7 summary | S07, S12 | Other AI | Accept or correct |
| F6 request letter | S10 | Other AI | Edit before sending |
| F1 policy and cross-document checks | S12 | Agentic RAG | Accept, correct or reject each finding |
| F2 Ask-the-case | S13 | Agentic RAG | Becomes a finding only if added |
| F3 verification points | S17 | Agentic RAG | Add or remove points |
| F4 evidence mapping and contradictions | S18, S19 | Agentic RAG | Accept, re-map or enter manually |
| F8 drafting and regeneration | S21 | Other AI | Edit; human-only sections; review |

There is no AI on S01–S05, S11, S14–S16 or S22–S27.

### 5.2 Retrieval (HD-02)
- **Per-case index:** built from that case's documents. Only agents working on that case can open it. It is deleted along with the case.
- **Shared reference index:** read-only. It holds policy wordings, clause categories and investigation checklists, and is managed through configuration.
- No search across cases in wave 1.

### 5.3 Agent (HD-03)
- **Tools:** all read-only and fixed:
  - `search_case_docs`
  - `search_reference`
  - `read_page`
  - `compare_values`
  - `check_date_condition`
  - `return_findings`
- **Loop:** ReAct (think, call a tool, read the result) up to a configurable cap of about 8–10 steps.
- **Output:** findings, each with citations and a confidence level. If nothing is found, the agent says so and lists what it searched.
- **Never:** writes to the case, sees another case, or decides a claim.

### 5.4 How work is run (HD-05)
1. **Prepare:** one job per file. These must finish before checks start on that file.
2. **Fan-out:** one agent task per requirement or checklist item. Tasks run in parallel, within a limit per case.
3. **Human gate:** proposals are confirmed on screen.
4. **Fan-in:** drafting uses confirmed findings only.

A failed task retries, then shows as failed; the others carry on. Ask-the-case is the only direct call, and its answer is streamed to the screen.

### 5.5 Quality gate (HD-04)
- **Test set:** built from the client's samples with personal details removed, with the correct answers recorded.
- **Measures:** extraction and classification accuracy, finding true and false hits, citation correctness, and the rate of "nothing found" answers.
- **Pass marks:** set by the client. Proposed starting values are ≥95% on key fields and 100% citation support.
- **When it runs:** on every model or prompt change, before release. A shadow pilot runs before go-live.

---

## 6. Security and access (HD-07)

**Accounts are managed in the app:**
- passwords stored securely
- two-step login (required for R-SCM; recommended for all)
- lockout after failed attempts
- self-service reset
- session timeout
- prompt disabling of leavers, with a regular access review report

**Access to cases:**
- Every request is checked against the user's role and the case assignment, using the screen access rules in step2 §permission matrix.
- AI calls carry the user and case they act for, so agents inherit those limits.
- Sign-in sits behind its own interface, so the client's company login can be added later.

**Data protection:**
- Data is encrypted in transit and at rest.
- Personal data stays in the India region (HD-01).
- Monitoring and the operations dashboard get no personal data.

---

## 7. Audit and traceability (HD-06)

- **What is recorded:** every human action and every AI step, under the case.
- **AI step records:** reasoning, tool call and result, model and prompt version, citations, and who confirmed or changed the result and when.
- **Trace:** report sentence → confirmed finding → agent steps → source page, shown on S24.
- **Retention:** follows the case's retention period. How long detailed step records are kept is open for the client.

---

## 8. Non-functional requirements and how the design meets them

| Area | Design response | Status |
|---|---|---|
| Data location, DPDP, IRDAI outsourcing | India-region cloud, hosted models in that region (HD-01) | Client to confirm |
| Responsiveness | Slow work runs in the background with live status; only Ask-the-case is answered directly | Targets to be set in SRS v1.2 |
| Resilience | Job retries, a failure in one task doesn't stop the others, re-upload path | — |
| Scale | Concurrency limited per case; workers can scale out | Volumes from the client (HD-08) |
| Availability / backup / DR | Not decided | Open: client target |
| Mobile | Mobile browser upload for R-CIO (DD-12) | NFR in SRS v1.2 |
| Model change safety | Swappable model interface plus quality gate | HD-01, HD-04 |
| Cost control | Per-case limit on concurrent jobs, step cap, limited regeneration | Limits configurable |

---

## 9. Integration and later waves
- **Claim system feed:** connects through the same intake point as manual upload. Claim number uniqueness allows matching (HD-08).
- **Company login:** connects behind the sign-in interface (HD-07).
- **Live pre-auth (wave 2):** needs faster limits and a second intake route (DD-04).
- **Cross-case analysis:** would need a separate, governed index. Out of wave 1.

---

## 10. Open items and risks

| # | Item | Owner |
|---|---|---|
| O-1 | Confirm hosting region and hosted-model use under DPDP / IRDAI outsourcing | Client |
| O-2 | Pass marks; redacted samples and SME time for the test set | Client |
| O-3 | Retention for cases and detailed AI step records | Client |
| O-4 | Availability, backup and DR targets | Client |
| O-5 | Monthly case and document volumes | Client |
| O-6 | Regeneration limit value (3 is a placeholder), agent step cap | Client / PM |
| O-7 | Assessment Note section list (client template) | Client |
| O-8 | R-MR scope (OI-03); R-ADM and R-AUD roles | Client / BA |
| R-1 | OCR quality on handwriting and regional languages | Mitigation: flag and continue (DD-05); test set covers it |
| R-2 | Hosted model quality changes over time | Mitigation: quality gate before every model or prompt change |
| R-3 | Users over-trust AI findings | Mitigation: proposals only, citations, required confirmation |

---

## 11. Next: Step 5, LLD
- Data model.
- Status machine detail.
- API contracts.
- Job and task definitions.
- Agent tool contracts and prompts.
- Audit record schema.
- Screen-level validation rules.

Each will be decided one at a time, as in Steps 1–4.
