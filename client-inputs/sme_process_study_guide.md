# SME Process Study Guide

| Item | Detail |
|---|---|
| Document | `client-inputs/sme_process_study_guide.md` |
| Version | 0.1 |
| Date | 2026-12-10 |
| Purpose | Observe and interview the Client's SMEs to (1) digitise today's process as-is, (2) find steps AI can automate or speed up, (3) define what AI must prepare for the employee, (4) define the final employee–AI walkthrough and template formatting. Produces baselines for OQ-04 and inputs for OQ-05. |
| Roles studied | R-CPE, R-CA, R-MR, R-CIO, R-SCM (first wave; R-SCM added by DEC-10, so review, approval and assignment practice should also be observed) |
| Related | `as_is_workflow.md`, `to_be_workflow.md`, `user_roles_and_responsibilities.md`, `client_information_request.md` |

**Ground rules.** Observe real (or redacted) claims, not descriptions. Record what is done, not what should be done. Do not copy personal data into notes — use the claim's dummy reference. Ask permission before timing anyone; times are for process baselines, not individual performance.

---

## 1. Session Plan (per role)

| Step | Duration | Activity | Output |
|---|---|---|---|
| 1 | 10 min | Introductions; purpose; consent to observe and time | — |
| 2 | 20 min | Interview: role overview (§2 questions) | Role profile notes |
| 3 | 60–90 min | Observe 2–3 live/redacted claims end to end, think-aloud | Step list (§3), time sheet (§4) |
| 4 | 20 min | Walk back through the steps: pain points, workarounds | Pain-point table (§5) |
| 5 | 15 min | "If an assistant had prepared everything, what would you want on your screen?" | AI-opportunity rows (§5) |
| 6 | 5 min | Confirm artefacts to collect (checklists, templates used) | Artefact list → `client_information_request.md` Part B |

Aim: 2 sessions per role, with at least 2 different SMEs per role (novice and experienced), across both cashless and reimbursement claims.

## 2. Interview Questions (all roles)

1. What starts your work on a claim? How do you know it is yours (assignment)?
2. Which systems, folders, spreadsheets, emails do you open? In what order?
3. Which documents do you look at first, and why? What do you look for in each?
4. What do you compare between documents? What tolerance do you accept? (→ `consistency_checks.csv`)
5. Which checklists, guidelines, policy clauses do you consult? Where are they kept?
6. What do you write, where, and in what format? Do you copy text from documents?
7. Who do you hand over to, how, and what do they receive?
8. What makes a claim hard or slow? What makes a report get returned?
9. What decisions do you make that you would never delegate to a system?
10. How many claims do you handle per day? How long does a typical / difficult one take?

## 3. Role-Specific Step Capture

Record each observed step as a row: `step no · action · tool/system · documents used · decision made · output · hand-off`. Prompts per role:

| Role | Steps to capture | Specific questions |
|---|---|---|
| **R-CPE** | Receiving files; registering the claim; naming/sorting documents; completeness check; deficiency follow-up | How do you identify document types? What is missed most? How are deficiency letters raised and tracked (OQ-11)? Which fields do you key in (OQ-31)? |
| **R-CA** | Reading the file; building a mental summary; verifying policy conditions; finding inconsistencies; billing review; writing the Assessment Note | What is your reading order? Which checks are done every time? How do you cite evidence? Which sections of the note do you write from scratch vs copy? When do you involve R-MR or request investigation (OQ-09)? |
| **R-MR** | Reviewing diagnosis, treatment, investigations; medical consistency; recording opinion | Which medical documents matter? What medical red flags do you look for? Where does your opinion go and in what wording? Do you sign off separately (OQ-07)? |
| **R-CIO** | See §6 | — |

## 4. Time-Capture Sheet (baselines for OQ-04)

One row per claim observed. Use a stopwatch; record active work time, not waiting time (record waiting separately).

| Claim ref (dummy) | Role | Claim type | Docs / pages | Step | Start | End | Active min | Waiting min (reason) | Rework? (Y/N, why) |
|---|---|---|---|---|---|---|---|---|---|
| ILLUS-C-001 | R-CA | Reimbursement | 14 / 62 | Read & summarise file | 10:05 | 10:32 | 27 | 0 | N |

Summarise per role: median and range of total active minutes per claim, per step; share of time on reading/searching vs writing vs deciding. Also collect from records (where available): time from case creation to report submission, time to approval, return rate (OQ-04). Proposed targets (OQ-05) are agreed with the Client after this summary.

## 5. Pain Point / AI Opportunity Capture

Map each observation to the delivery approach: **S1** digitise as-is · **S2** AI automates/speeds up a step · **S3** AI prepares/arranges material for the employee · **S4** final employee–AI walkthrough and formatting into the template.

| # | Role | Step | Pain point (observed) | Frequency | Time impact (min/claim) | Approach step | AI opportunity (what AI prepares) | Human decision retained | Related FR | Priority (H/M/L) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | R-CA | Billing review | ILLUSTRATIVE: retypes bill lines into Excel | Every claim | 10 | S2 | Extract bill line items into a table with totals | Judge non-payables | FR-019, FR-025 | H |
| 2 | R-CIO | Report writing | ILLUSTRATIVE: copies claim facts into report by hand | Every case | 15 | S4 | Draft sections 0–3, 6, 11 with citations | Observations, conclusion | FR-038, FR-039 | H |

Rule: a row whose "Human decision retained" is empty is not complete — every AI opportunity must name the decision the employee keeps (BR-001, BR-002).

## 6. Investigation Process (R-CIO) — What to Observe

| Area | Observe / ask | Feeds |
|---|---|---|
| Referral | Who refers, on what trigger, with what mandate note? Is the mandate a list of points to verify? | OQ-09, report §1 |
| Investigation types | Which of I1–I10 occur; share of each; in-house vs agency | OQ-09, OQ-27 |
| Preparation | What does the CIO read before going out? Time spent preparing? What would a pre-prepared brief contain? | S3 opportunity |
| Field work | Visits, calls, records checked; how evidence is captured (photos, signed statements, register extracts), on what device, how it reaches the file | Document types G9; OQ-09 |
| Agency reports | Format, arrival channel, how the CIO reviews them | OQ-25 |
| Point-wise verification | How each mandate point is closed (verified / not verified / could not verify) and evidenced | Report §5 |
| Writing | Which sections are written from scratch; how evidence is cited; typical length; time to write | Report template authoring flags |
| Conclusion | How the conclusion is worded; what it must not say (claim decision) | FR-041, OQ-10 |
| Review | What the reviewer checks; common return reasons | OQ-28 |
| Timing | Referral → visit → report → approval elapsed days; active hours per case | OQ-04, OQ-41 |

Validate `config-templates/report_templates.sample.json` (TPL-IR-GENERIC) section by section with the CIO: confirm each section exists and whether it is `ai_draftable`, `ai_assisted`, `human_only` or `workflow`.

## 7. After the Sessions

1. Consolidate step lists into an as-is flow per role (S1); compare with `as_is_workflow.md` and note differences.
2. Produce the baseline summary (§4) and send to the Client for confirmation → closes OQ-04; agree targets → OQ-05.
3. Rank the §5 table; feed confirmed checks, fields and checklists into `config-templates/`.
4. Record new open items as questions — do not assume answers.
