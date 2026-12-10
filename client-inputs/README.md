# Client Inputs Pack

Everything the team must obtain from the Client (one Indian health TPA) before and during design, in a form the Client can fill in and developers can load directly.

| File | What it is | Used by |
|---|---|---|
| `client_information_request.md` | Questionnaire (all still-open OQs) + artefact request list with redaction rules. Send to the Client. | Project Manager → Client |
| `sme_process_study_guide.md` | Guide for observing/interviewing SMEs of R-CPE, R-CA, R-MR, R-CIO; time-capture sheet for OQ-04 baselines; pain-point / AI-opportunity table mapped to approach steps S1–S4 | Business Analyst |
| `config-templates/*.schema.json` | JSON Schema (draft 2020-12) for each configuration file | Developers |
| `config-templates/*.sample.json` | Illustrative samples (`"_illustrative": true`, strings prefixed `ILLUS-`). Client replaces content; save final as `<name>.json` | Client + BA |
| `config-templates/*.csv` | Easier tabular entry for checklists, extraction fields, checks; BA converts to JSON | Client |
| `validate_config.py` | Structural validator (stdlib only). Run: `python -I validate_config.py [dir]`. Prefers `<name>.json` over `<name>.sample.json` | BA / Developers |

**Rules.** Nothing in the samples is a client fact. Project IDs (OQ-, FR-, BR-, IN-, OUT-, R-) are reused; config IDs use their own prefixes (DT-, CL-, CHK-, PCC-, TPL-, PF-, ST-, TR-) that do not clash with project IDs. No technology is chosen here.

## Order of Collection

1. **Governance & permission to share data** — OQ-02, OQ-35, OQ-36, OQ-37 (without these no samples can be received).
2. **Artefacts** — redacted sample files, templates, checklists, wordings, guidelines (Part B).
3. **SME process study** — per first-wave role; baselines OQ-04, targets OQ-05.
4. **Configuration content** — fill the config templates, validate, review with SMEs.
5. **Remaining questions** — integrations, NFRs, delivery (OQ-30–34, OQ-38–46).

## Status Tracker

Owners: PM = Project Manager · BA = Business Analyst · SA = Solution Architect · QA = QA Lead · CR = Client Representative.

| # | Item | Related OQ / dependency | Blocks FRs | Owner | Status |
|---|---|---|---|---|---|
| 1 | Named sponsor, approvers, acceptance authority | OQ-02, OQ-45, PD-04 | All (sign-off) | PM | Not requested |
| 2 | Legal/regulatory obligations; AI-processing permission; hosting | OQ-35, OQ-36, OQ-37 | FR-006–FR-034 (AI service), NFR-004 | PM / SA | Not requested |
| 3 | Redacted sample claim files + covering discrepancy sheet | B-01, OQ-42, A-07, D-02 | FR-008, FR-014, FR-024; NFR-013 | BA / QA | Not requested |
| 4 | Completed reports + returned reports with comments | B-02, B-07, OQ-25, OQ-28 | FR-037, FR-038, FR-045 | BA | Not requested |
| 5 | SME process study (R-CPE, R-CA, R-MR, R-CIO) + baselines | OQ-04, OQ-05, OQ-06a | FR-055; benefit acceptance | BA | Not requested |
| 6 | Document types (`document_types`) | OQ-18, OQ-19, IN-22 | FR-008, FR-021 | BA / CR | Not requested |
| 7 | Required-document checklists (`document_checklists`) | OQ-18, OQ-24, OQ-08, BR-008, BR-009 | FR-021, FR-023 | CR | Not requested |
| 8 | Extraction field lists (`extraction_fields`) | OQ-19, IN-23 | FR-014–FR-019, FR-022 | BA / CR | Not requested |
| 9 | Consistency-check catalogue (`consistency_checks`) | OQ-20, IN-24 | FR-024, FR-025, FR-032 | BA / CR | Not requested |
| 10 | Policy wordings + clause categories (`policy_clause_categories`) | OQ-21, OQ-22, IN-20 | FR-029–FR-033 | CR | Not requested |
| 11 | Internal guidelines | OQ-23, PC-02, IN-21 | FR-029, FR-034 | CR | Not requested |
| 12 | Report templates + section authoring flags (`report_templates`) | OQ-25, OQ-27, IN-25 | FR-037–FR-043 | BA / CR | Not requested |
| 13 | Roles, permissions, approvers (`roles_permissions`) | OQ-06a, OQ-07, OQ-39, OQ-40, PC-03 | FR-049–FR-051, FR-046, FR-047 | BA / CR | Not requested |
| 14 | Case statuses and transitions (`case_statuses`) | SRS §7.1, OQ-29, OQ-09 | FR-005, FR-011, FR-058 | BA | Not requested |
| 15 | Investigation referral triggers, types, field evidence | OQ-09 | FR-004, FR-038 | BA / CR | Not requested |
| 16 | Information-request handling | OQ-11, PC-01 | FR-035, FR-036 | CR | Not requested |
| 17 | Intake channels, formats, volumes, scan quality, languages | OQ-14–OQ-17, OQ-33 | FR-006–FR-010; NFR-006, NFR-017, NFR-019 | SA | Not requested |
| 18 | Integrations and identity | OQ-30–OQ-32, OQ-34 | FR-001, FR-050; integration reqs | SA | Not requested |
| 19 | Retention, segregation, users/locations, availability, accuracy | OQ-38–OQ-42 | NFR-009–NFR-013, NFR-018; FR-051 | SA / QA | Not requested |
| 20 | Suggest-outcome boundary; in-system sign-off; reopen rules | OQ-10, OQ-12, OQ-26, OQ-29, PC-06 | FR-041, FR-043–FR-048, FR-058 | PM | Not requested |
| 21 | Roll-out, budget, timeline, training | OQ-43, OQ-44, OQ-46 | Release planning | PM | Not requested |

Status values: Not requested → Requested → Received → Validated (config passes `validate_config.py` and SME review) → Accepted (Client sign-off).
