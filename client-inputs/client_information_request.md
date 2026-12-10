# Client Information Request

| Item | Detail |
|---|---|
| Project | AI-Assisted Health Claims Investigation & Assessment Workspace |
| Document | `client-inputs/client_information_request.md` |
| Version | 0.1 — for issue to the Client |
| Date | 2026-12-10 |
| Covers | Open questions in `open_questions.md` except those already decided (below) |

**How to answer.** Reply in this document (fill the "Answer" lines) or attach files named with the question ID (e.g. `OQ-18_checklists.xlsx`). Where a fill-in template exists in `config-templates/`, please use it — it can be loaded directly into the System. All examples below are **illustrative only**; they are not assumptions about your organisation.

**Already decided — not asked again:** OQ-01 (single TPA client), OQ-03 (dependence on experienced staff — not asked), OQ-13 (all health claims in scope). OQ-06 is partly decided (first-wave roles: Claims Processing Executive, Claims Assessor, Medical Reviewer, Claims Investigation Officer); the remaining part is asked as OQ-06a. OQ-04 and OQ-05 (baselines and targets) will be measured with your staff through the process study (`sme_process_study_guide.md`); only the data you already hold is asked here.

---

## Part A — Questionnaire

### A1. Sponsorship and measures

| ID | Question | Why we need it | Answer format | Example answer (illustrative) |
|---|---|---|---|---|
| OQ-02 | Who is the project sponsor, who approves requirements, and who accepts the System? | Nothing can be signed off without named approvers | Table: role · name · designation | Sponsor — [Name], Head of Claims |
| OQ-04 | Do you already record effort per claim, time to report or report return rate? If yes, please share the last 3 months. | Baselines; remaining measurement done in the process study | File (export) or "not recorded" | "Turnaround tracked in MIS; returns not tracked" |
| OQ-05 | Do you have target improvements in mind (time, returns, consistency)? | Acceptance criteria for benefits | Table: measure · target | Time to draft report: −30% |

### A2. Roles and workflow

| ID | Question | Why we need it | Answer format | Example answer |
|---|---|---|---|---|
| OQ-06a | For each first-wave role, how many people, which teams/locations, and can one person hold several roles (e.g. Processing Executive and Assessor)? | Role-based workflow and permissions | Table: role · headcount · teams · combined roles | R-CA — 12 — 2 teams — also acts as R-CPE on night shift |
| OQ-07 | Who approves each report type? Does the Medical Reviewer sign off separately? How many review levels? | Approval rules BR-004/BR-005 | Table: report type · reviewer role(s) · levels | Investigation Report — Senior Claims Manager — 1 level |
| OQ-08 | Do cashless and reimbursement claims differ in documents and process? | Checklists, workflow | Short text per claim type | "Cashless needs pre-auth form; otherwise same" |
| OQ-09 | What triggers referral for investigation? Which investigation types (I1–I10, survey §3.2) do you do in-house vs via empanelled agencies? Is there field work, and how is field evidence recorded? | Investigation workflow and report content | Table: trigger · type · in-house/agency · evidence form | "Early claim within 90 days of inception → I7, agency, signed statement + photos" |
| OQ-10 | May the System suggest a claim outcome or payable amount for a person to accept, or present findings only? | Boundary of human oversight (BR-001) | Choice + rationale | "Findings only" |
| OQ-11 | Should the System track information requests to hospitals/claimants/insurers? Draft them? Send them? | FR-035/036, BR-023 | Choice: track / track+draft / send | "Track and draft; we send by email" |
| OQ-12 | Must review and sign-off happen inside the System? | FR-044–048 | Yes/No | Yes |

### A3. Documents and data

| ID | Question | Why we need it | Answer format | Example answer |
|---|---|---|---|---|
| OQ-14 | How do claim documents arrive (email, portal, paper, existing system)? File formats and typical/maximum sizes? | Intake design, file limits | Table: channel · format · max size | Email — PDF — 25 MB |
| OQ-15 | Claims per day/month; documents and pages per claim (typical and maximum); claims referred for investigation per month | Capacity and performance | Table with numbers | 400/day; 12 docs, 60 pages typical, 400 max |
| OQ-16 | Share of documents that are scanned, photographed or handwritten? | Accuracy risk | Percentages | 50% scanned, 20% phone photos, 10% handwritten |
| OQ-17 | Languages in claim documents? | Language support | List with share | English 90%, Hindi 7%, Marathi 3% |
| OQ-18 | Required-document checklist per claim type (and per insurer where different) | Completeness check (BR-008) | **Template:** `config-templates/document_checklists.csv` | See sample file |
| OQ-19 | Which fields matter in each document type? Does "investigation reports" mean diagnostic reports, field investigation reports, or both? | Extraction scope | **Template:** `extraction_fields.csv` + one-line answer | "Diagnostic reports; agency reports are separate" |
| OQ-20 | Which cross-document checks do assessors perform today, and what tolerance do they accept? | Discrepancy checks | **Template:** `consistency_checks.csv` | "Bill total vs line items, ±₹1" |
| — | Do you use names for documents different from our list? | Classification labels | Fill `client_names` in `document_types.sample.json` | "IPD papers" = Indoor case papers |

### A4. Policy and rules

| ID | Question | Why we need it | Answer format | Example answer |
|---|---|---|---|---|
| OQ-21 | Which insurers and policy products come first? Can wordings be supplied? Which clause categories should be surfaced? | Policy review FR-031 | Table: insurer · product · version · effective dates; plus `policy_clause_categories.sample.json` reviewed | "Insurer 1, Product 1 v3, from 01-04-2025" |
| OQ-22 | How is the applicable policy version determined? Is the policy schedule supplied with each claim? | BR-013 | Short text | "Version at admission date; schedule always attached" |
| OQ-23 | What internal guidelines exist, in what form, how often do they change, who maintains them? | Reference library, PC-02 | Table: title · format · owner · update frequency | "Room-rent SOP — PDF — Claims QA — quarterly" |
| OQ-24 | Can a required document be waived? By whom? | BR-009 | Table: document/type · who may waive | "MLC — Senior Claims Manager only" |

### A5. Reports

| ID | Question | Why we need it | Answer format | Example answer |
|---|---|---|---|---|
| OQ-25 | Current formats of the Claim Assessment Note and Investigation Report? Do they differ by insurer? | Templates | Files + review of `report_templates.sample.json` (mark AI-draftable vs human-only sections) | "One format; Insurer 2 has its own IR format" |
| OQ-27 | Are those two reports the only outputs? Which of A1–A11 (survey §3.1) do you prepare and want drafted? | Scope | Tick list A1–A11 | "A5, A9, A10" |
| OQ-28 | How does report review work today; the usual reasons a report is returned? | Rework reduction | Top-5 list with rough frequency | "Missing evidence reference — 40%" |
| OQ-26 | Who receives final reports, in what file format, by what channel? | Export | Table | "Insurer, PDF, email" |
| OQ-29 | Can an approved report be changed? Who reopens a case? What happens to a report under review when new documents arrive? | BR-018, FR-011 | Short text per question | "Reopen by manager; review restarts" |

### A6. Integrations

| ID | Question | Why we need it | Answer format | Example answer |
|---|---|---|---|---|
| OQ-30 | Which systems are used in claim assessment today? Integration expected in release 1? | Scope, effort | Table: system · purpose · integration Y/N | "Claims core system — read claim header — later" |
| OQ-31 | Where does the claim reference originate? Can claim details be provided electronically? | BR-007 | Short text | "Core system; CSV export possible" |
| OQ-32 | Corporate identity provider / single sign-on to be used? | Authentication | Yes/No + name of mechanism | "Yes, existing corporate directory" |
| OQ-33 | Where are claim documents stored today? | Intake | Short text | "Shared drive per claim" |
| OQ-34 | Must approved reports be sent automatically to another system? | Output integration | Yes/No | No |

### A7. Security, privacy, compliance

| ID | Question | Why we need it | Answer format | Example answer |
|---|---|---|---|---|
| OQ-35 | Which legal/regulatory obligations apply (data protection, IRDAI, insurer contracts), including data residency? | Compliance | List + contact in your compliance team | "Data in India; DPDP Act; insurer SLA clause 7" |
| OQ-36 | Is processing claim data by third-party AI or document-reading services permitted? On what conditions? | Feasibility of the AI service | Yes/No + conditions | "Yes if hosted in India and no retention" |
| OQ-37 | Where must the System be hosted? | Infrastructure | Choice: your premises / your cloud / provider cloud | — |
| OQ-38 | Retention and disposal periods for claim documents, reports, audit records | NFR-012/018 | Table: record · period · disposal method | "Claim documents — 10 years — secure delete" |
| OQ-39 | Must case visibility be segregated by team, insurer or location? May administrators see claim content? | BR-014 | Short text | "By team; admins no content" |

### A8. Non-functional

| ID | Question | Why we need it | Answer format | Example answer |
|---|---|---|---|---|
| OQ-40 | Users per role, concurrent users, locations, working hours | Capacity, availability | Table | "40 users, 25 concurrent, 2 cities, 8:00–22:00" |
| OQ-41 | Required document-processing time, availability, turnaround commitments to insurers / regulatory timelines | NFR-006/009 | Table: commitment · limit | "Cashless final approval within N hours (per regulation)" |
| OQ-42 | Expected accuracy of extraction, classification, discrepancy detection? Who provides and verifies the validation set? | Acceptance (NFR-013) | Targets + named verifier | "Verifier: QA team lead" |

### A9. Project and delivery

| ID | Question | Why we need it | Answer format | Example answer |
|---|---|---|---|---|
| OQ-43 | Pilot or phased roll-out (team, insurer, claim type)? | Release planning | Short text | "Pilot with one team for 6 weeks" |
| OQ-44 | Budget, timeline and release expectations | Planning | Short text | — |
| OQ-45 | Who performs user acceptance testing; who is the acceptance authority? | Acceptance | Names/roles | — |
| OQ-46 | Training and post-go-live support expected? | Later-phase scope | Short text | — |

### A10. Pending decisions (please confirm or reject)

PC-01 information-request register · PC-02 guidelines in the reference library · PC-03 Administrator and Auditor roles · PC-04 operational metrics report · PC-05 event timeline and notifications · PC-06 in-system review and sign-off · PD-01 to PD-04 (see `open_questions.md` §11).

---

## Part B — Artefact Request

| # | Artefact | Quantity / scope | Format | Related |
|---|---|---|---|---|
| B-01 | **Redacted sample claim files** (complete files, all documents as received) | Minimum per claim type: 10 reimbursement-general, 10 cashless-general, 5 accident, 3 death, 5 other types you handle (maternity, day care, etc.). Include a spread of good and poor scans, handwritten pages, and at least 5 files with known discrepancies | Original file formats as received | OQ-14–20, OQ-42, A-07 |
| B-02 | Same files' **completed outputs** — Claim Assessment Notes and Investigation Reports that were approved | One per sample file where available; plus 5–10 extra completed Investigation Reports per investigation type you use | PDF / Word | OQ-25, OQ-28 |
| B-03 | **Blank report templates** currently used (assessment note, investigation report, any insurer-specific formats) | All in use | Word / Excel / PDF | OQ-25 |
| B-04 | **Checklists** — required documents, scrutiny checklists, investigation point lists | All in use | Any; ideally `document_checklists.csv` | OQ-18, OQ-09 |
| B-05 | **Policy wordings and schedules** for the first insurers/products | Current + previous version where claims still apply | PDF | OQ-21, OQ-22 |
| B-06 | **Internal guidelines / SOPs** (tariffs, room-rent, non-payables, investigation triggers) | All current | PDF / Word | OQ-23, OQ-09 |
| B-07 | Examples of **returned reports with reviewer comments** | 10 | Any | OQ-28 |
| B-08 | Existing **MIS / turnaround reports** | Last 3 months | Excel / CSV | OQ-04, OQ-15 |
| B-09 | Sample **query/deficiency letters** | 5 | Any | OQ-11 |

### Redaction rules for B-01, B-02, B-07, B-09

Apply before sharing; keep the document layout intact so the System can be tested on realistic pages.

| Data | Rule |
|---|---|
| Names (patient, insured, relatives, doctors, investigators) | Replace with a consistent pseudonym per file (e.g. "Patient A", "Doctor B") — keep the **same** pseudonym across all documents of one file so cross-document checks remain testable |
| Aadhaar, PAN, other ID numbers | Mask all but last 4 digits, or replace with `XXXX-XXXX-1234` |
| Phone numbers, email addresses | Mask fully |
| Addresses | Keep city/state only |
| Policy number, member/TPA ID, claim number | Replace with a consistent dummy per file (same value on every document) |
| Bank account / IFSC / cheque images | Mask fully |
| Photographs of persons | Blur faces |
| Dates, amounts, diagnoses, hospital names | **Keep** (needed for checks). If hospital names are sensitive, pseudonymise consistently |
| Deliberate discrepancies | If a file contains a real discrepancy, keep it and note it in a covering sheet (file id · discrepancy) — this becomes our validation set (OQ-42) |

Please confirm in writing that the shared data is redacted and that sharing is permitted under your obligations (OQ-35, OQ-36). Do not send unredacted data.
