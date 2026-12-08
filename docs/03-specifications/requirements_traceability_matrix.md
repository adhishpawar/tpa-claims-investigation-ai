# Requirements Traceability Matrix (RTM)

| Item | Detail |
|---|---|
| Project | AI-Assisted Insurance Claims Investigation & Assessment System |
| Document | `requirements_traceability_matrix.md` — Stage 3 deliverable |
| Version | 1.0 — Draft for Client Review |
| Date | 2026-12-08 |
| Prepared by | QA Lead and Business Analyst; consolidated by Project Manager |
| Related | `BRD.md`, `SRS.md`, `use_cases.md`, `acceptance_criteria.md` |

---

## 1. Identifier Key

| Prefix | Meaning | Defined in |
|---|---|---|
| CH | Business challenge | `objective.md` §3 |
| BO | Business objective | `objective.md` §5 |
| SC | Success criterion | `BRD.md` §12 |
| BRQ | Business requirement | `BRD.md` §7 |
| FR | Functional requirement | `SRS.md` §4 |
| NFR | Non-functional requirement | `SRS.md` §11 |
| BR | Business rule | `business_rules.md` |
| UC | Use case | `use_cases.md` |
| AC | Acceptance criterion | `acceptance_criteria.md` |
| TS | Validation / test scenario | §6 of this document |
| PC | Proposed change awaiting Client approval | `objective.md` Appendix B |

## 2. Business Objective → Business Requirement → System Requirement

| Objective | Success criteria | Business requirements | Functional requirements | Non-functional |
|---|---|---|---|---|
| BO-01 Reduce manual document examination | SC-01 | BRQ-01, BRQ-02 | FR-001 to FR-013 | NFR-006, NFR-007, NFR-015 |
| BO-02 Faster consolidation | SC-02 | BRQ-01, BRQ-03 | FR-014, FR-015, FR-017 to FR-020 | NFR-006, NFR-013 |
| BO-03 Visibility of missing and inconsistent information | SC-03, SC-04 | BRQ-04, BRQ-05, BRQ-11 | FR-021 to FR-028, FR-035, FR-036 | NFR-013 |
| BO-04 Simplified policy condition review | SC-05 | BRQ-06 | FR-029 to FR-034 | NFR-013 |
| BO-05 Consistent structured reports | SC-06 | BRQ-08, BRQ-13 | FR-037, FR-038, FR-040, FR-042, FR-043, FR-054 | NFR-016 |
| BO-06 Evidence traceability | SC-07 | BRQ-07 | FR-016, FR-026, FR-039 | NFR-014 |
| BO-07 Reduced correction and rework | SC-08 | BRQ-09 | FR-044 to FR-048, FR-055 | — |
| BO-08 Any trained employee can do the work with AI assistance *(revised, DEC-03)* | SC-10 | BRQ-05, BRQ-06 | FR-024, FR-025, FR-031, FR-032, FR-034 | — |
| BO-09 Human authority retained | SC-09 | BRQ-09, BRQ-10, BRQ-12 | FR-005, FR-027, FR-033, FR-041, FR-046, FR-047, FR-049 to FR-053, FR-057, FR-058 | NFR-001 to NFR-005, NFR-012, NFR-018 |

## 3. Functional Requirement Traceability

| FR | Title | BRQ | BO | Use case | Acceptance criteria | Test scenario |
|---|---|---|---|---|---|---|
| FR-001 | Create claim case | BRQ-01 | BO-01 | UC-01 | AC-001.1, AC-001.2 | TS-01 |
| FR-002 | Duplicate claim reference warning | BRQ-01 | BO-01 | UC-01 | AC-002.1 | TS-01 |
| FR-003 | Search and filter cases | BRQ-01 | BO-01 | UC-12 | AC-003.1, AC-003.2 | TS-16 |
| FR-004 | Assign, reassign and refer cases | BRQ-01 | BO-01 | UC-12 | AC-004.1, AC-004.2 | TS-16 |
| FR-005 | Case status lifecycle | BRQ-01 | BO-09 | UC-12, UC-16 | AC-005.1, AC-005.2 | TS-16, TS-21 |
| FR-006 | Upload documents | BRQ-02 | BO-01 | UC-01 | AC-006.1 | TS-02 |
| FR-007 | File validation | BRQ-02 | BO-01 | UC-01 | AC-007.1, AC-007.2 | TS-02 |
| FR-008 | Document classification with correction | BRQ-02 | BO-01 | UC-02 | AC-008.1, AC-008.2, AC-008.3 | TS-03 |
| FR-009 | Duplicate document detection | BRQ-02 | BO-01 | UC-01 | AC-009.1 | TS-03 |
| FR-010 | Illegible content flagging | BRQ-02 | BO-01 | UC-02 | AC-010.1 | TS-03 |
| FR-011 | Supplementary documents and re-analysis | BRQ-02 | BO-01 | UC-11 | AC-011.1, AC-011.2, AC-011.3 | TS-15 |
| FR-012 | Document viewer | BRQ-01 | BO-01 | UC-02 | AC-012.1 | TS-03 |
| FR-013 | Processing status and retry | BRQ-02 | BO-01 | UC-01 | AC-013.1, AC-013.2 | TS-02 |
| FR-014 | Field extraction | BRQ-03 | BO-02 | UC-03 | AC-014.1 | TS-04 |
| FR-015 | Consolidated Claim Summary | BRQ-03 | BO-02 | UC-03 | AC-015.1, AC-015.2 | TS-04 |
| FR-016 | Evidence link for extracted values | BRQ-07 | BO-06 | UC-03 | AC-016.1 | TS-04 |
| FR-017 | Low-confidence indication | BRQ-03 | BO-02 | UC-03 | AC-017.1 | TS-04 |
| FR-018 | Confirm or correct extracted values | BRQ-03 | BO-02 | UC-03 | AC-018.1, AC-018.2, AC-018.3 | TS-04 |
| FR-019 | Bill line-item consolidation | BRQ-03 | BO-02 | UC-03 | AC-019.1 | TS-05 |
| FR-020 | Claim event timeline *(PC-05)* | BRQ-03 | BO-02 | UC-03 | AC-020.1 | TS-04 |
| FR-021 | Checklist comparison | BRQ-04 | BO-03 | UC-04 | AC-021.1, AC-021.2, AC-021.3 | TS-06 |
| FR-022 | Missing mandatory information | BRQ-04 | BO-03 | UC-04 | AC-022.1 | TS-06 |
| FR-023 | Waive checklist item | BRQ-04 | BO-03 | UC-04 | AC-023.1, AC-023.2 | TS-06 |
| FR-024 | Cross-document consistency checks | BRQ-05 | BO-03, BO-08 | UC-05 | AC-024.1, AC-024.2, AC-024.3 | TS-07 |
| FR-025 | Financial consistency checks | BRQ-05 | BO-03, BO-08 | UC-05 | AC-025.1, AC-025.2 | TS-05 |
| FR-026 | Finding presentation with evidence | BRQ-07 | BO-06 | UC-05 | AC-026.1 | TS-07 |
| FR-027 | Finding disposition | BRQ-10 | BO-09 | UC-05 | AC-027.1, AC-027.2 | TS-08 |
| FR-028 | Manual findings | BRQ-05 | BO-03 | UC-05 | AC-028.1 | TS-08 |
| FR-029 | Policy and guideline library *(guidelines PC-02)* | BRQ-06 | BO-04 | UC-14 | AC-029.1, AC-029.2 | TS-09 |
| FR-030 | Link case to applicable policy | BRQ-06 | BO-04 | UC-06 | AC-030.1, AC-030.2 | TS-09 |
| FR-031 | Relevant clause identification | BRQ-06 | BO-04, BO-08 | UC-06 | AC-031.1, AC-031.2 | TS-09 |
| FR-032 | Policy period and date checks | BRQ-06 | BO-04, BO-08 | UC-06 | AC-032.1, AC-032.2 | TS-09 |
| FR-033 | Reviewer clause determination | BRQ-10 | BO-09 | UC-06 | AC-033.1, AC-033.2 | TS-09 |
| FR-034 | Search within policy and guidelines | BRQ-06 | BO-04, BO-08 | UC-06 | AC-034.1 | TS-09 |
| FR-035 | Information request register *(PC-01)* | BRQ-11 | BO-03 | UC-07 | AC-035.1, AC-035.2 | TS-10 |
| FR-036 | Draft query text *(PC-01)* | BRQ-11 | BO-03 | UC-07 | AC-036.1, AC-036.2 | TS-10 |
| FR-037 | Draft Claim Assessment Note | BRQ-08 | BO-05 | UC-08 | AC-037.1, AC-037.2 | TS-11 |
| FR-038 | Draft Investigation Report | BRQ-08 | BO-05 | UC-09 | AC-038.1, AC-038.2 | TS-12 |
| FR-039 | Evidence citations in reports | BRQ-07 | BO-06 | UC-08, UC-09 | AC-039.1 | TS-11, TS-12 |
| FR-040 | Edit draft report | BRQ-08 | BO-05 | UC-08, UC-09 | AC-040.1 | TS-13 |
| FR-041 | Draft marking and no-decision content | BRQ-10 | BO-09 | UC-08, UC-09 | AC-041.1, AC-041.2 | TS-13, TS-21 |
| FR-042 | Report versioning | BRQ-08 | BO-05 | UC-08, UC-09 | AC-042.1 | TS-13 |
| FR-043 | Export report | BRQ-08 | BO-05 | UC-10 | AC-043.1 | TS-13 |
| FR-044 | Submit for review with gating *(PC-06)* | BRQ-09 | BO-07 | UC-10 | AC-044.1, AC-044.2, AC-044.3 | TS-14 |
| FR-045 | Reviewer comments and return *(PC-06)* | BRQ-09 | BO-07 | UC-10 | AC-045.1, AC-045.2 | TS-14 |
| FR-046 | Report approval *(PC-06)* | BRQ-09 | BO-07, BO-09 | UC-10 | AC-046.1, AC-046.2 | TS-14 |
| FR-047 | Segregation of author and approver *(PC-06)* | BRQ-09 | BO-09 | UC-10 | AC-047.1 | TS-14 |
| FR-048 | Review history *(PC-06)* | BRQ-09 | BO-07 | UC-10 | AC-048.1 | TS-14 |
| FR-049 | User and role management | BRQ-12 | BO-09 | UC-13 | AC-049.1, AC-049.2 | TS-17 |
| FR-050 | Authentication | BRQ-12 | BO-09 | UC-13 | AC-050.1 | TS-17 |
| FR-051 | Role-based access control | BRQ-12 | BO-09 | UC-13 | AC-051.1, AC-051.2 | TS-17 |
| FR-052 | Audit logging | BRQ-12 | BO-09 | UC-15 | AC-052.1 | TS-18 |
| FR-053 | Audit log view and export | BRQ-12 | BO-09 | UC-15 | AC-053.1 | TS-18 |
| FR-054 | Configuration management | BRQ-13 | BO-05 | UC-14 | AC-054.1, AC-054.2 | TS-19 |
| FR-055 | Operational metrics report *(PC-04)* | BRQ-13 | BO-07 | UC-12 | AC-055.1 | TS-20 |
| FR-056 | In-app notifications *(PC-05)* | BRQ-13 | BO-01 | UC-12 | AC-056.1 | TS-20 |
| FR-057 | System-generated content labelling | BRQ-10 | BO-09 | UC-08, UC-09 | AC-057.1 | TS-11 |
| FR-058 | Case closure and retention | BRQ-12 | BO-09 | UC-16 | AC-058.1, AC-058.2 | TS-26 |

## 4. Non-Functional Requirement Traceability

| NFR | Title | Source | Acceptance criterion | Test scenario | Target confirmed? |
|---|---|---|---|---|---|
| NFR-001 | Encryption in transit | BRQ-12 | AC-NFR-001 | TS-22 | Proposed |
| NFR-002 | Encryption at rest | BRQ-12 | AC-NFR-002 | TS-22 | Proposed |
| NFR-003 | Session and access protection | BRQ-12 | AC-NFR-003 | TS-22 | Proposed values |
| NFR-004 | Regulatory compliance and data residency | BRQ-12; C-02 | AC-NFR-004 | TS-22 | No — OQ-35 |
| NFR-005 | Control of third-party processing | BRQ-12; C-02 | AC-NFR-005 | TS-22 | No — OQ-36 |
| NFR-006 | Document processing time | BO-02 | AC-NFR-006 | TS-23 | No — OQ-41 |
| NFR-007 | Interactive response time | BO-01 | AC-NFR-007 | TS-23 | Proposed value |
| NFR-008 | Volume and concurrent users | BO-01 | AC-NFR-008 | TS-23 | No — OQ-15, OQ-40 |
| NFR-009 | Availability | BRQ-01 | AC-NFR-009 | TS-24 | No — OQ-41 |
| NFR-010 | No loss of documents or work | BRQ-01 | AC-NFR-010 | TS-24 | Yes |
| NFR-011 | Backup and recovery | BRQ-12 | AC-NFR-011 | TS-24 | No — OQ-41 |
| NFR-012 | Tamper-evident, retained audit trail | BRQ-12 | AC-NFR-012 | TS-18 | Retention open — OQ-38 |
| NFR-013 | Measured accuracy | BO-02, BO-03, BO-04 | AC-NFR-013 | TS-25 | No — OQ-42 |
| NFR-014 | Evidence coverage | BRQ-07 | AC-NFR-014 | TS-25 | Yes (100%) |
| NFR-015 | Usability | BO-01 | AC-NFR-015 | TS-27 | Proposed values |
| NFR-016 | Configuration without code change | BRQ-13 | AC-NFR-016 | TS-19 | Yes |
| NFR-017 | Supported file formats | BRQ-02 | AC-NFR-017 | TS-02 | Proposed — OQ-14 |
| NFR-018 | Retention and disposal | BRQ-12; C-02 | AC-NFR-018 | TS-26 | No — OQ-38 |
| NFR-019 | Language support | BRQ-02 | AC-NFR-019 | TS-25 | Proposed — OQ-17 |
| NFR-020 | Monitoring of processing failures | BRQ-13 | AC-NFR-020 | TS-24 | Yes |

## 5. Business Rule Traceability

| BR | Rule (short) | Status | Enforced by | Verified by |
|---|---|---|---|---|
| BR-001 | No claim decision by the System | Confirmed | FR-005, FR-041 | AC-005.2, AC-041.2 |
| BR-002 | Human review of findings and reports | Confirmed | FR-027, FR-044, FR-046 | AC-027.1, AC-044.1, AC-046.1 |
| BR-003 | Disposition before submission | Derived | FR-027, FR-044 | AC-044.1 |
| BR-004 | Author cannot approve | Assumed | FR-047 | AC-047.1 |
| BR-005 | Approval authority by role | Assumed | FR-046, FR-051 | AC-046.2 |
| BR-006 | Evidence reference required | Derived | FR-016, FR-026, FR-039 | AC-016.1, AC-026.1, AC-039.1 |
| BR-007 | Mandatory case identifiers | Assumed | FR-001 | AC-001.2 |
| BR-008 | Checklist by claim type | Assumed | FR-021, FR-054 | AC-021.1, AC-054.1 |
| BR-009 | Waiver needs role and reason | Assumed | FR-023 | AC-023.1, AC-023.2 |
| BR-010 | Dismissal needs reason | Assumed | FR-027 | AC-027.2 |
| BR-011 | Original value retained on correction | Derived | FR-018 | AC-018.1 |
| BR-012 | Clause applicability decided by a person | Derived | FR-031, FR-033 | AC-033.2 |
| BR-013 | Policy version in force at admission | Assumed | FR-030, FR-032 | AC-030.1, AC-032.1 |
| BR-014 | Case visibility by assignment or team | Assumed | FR-051 | AC-003.2, AC-051.1 |
| BR-015 | Low-confidence values confirmed before approval | Recommended | FR-017, FR-018, FR-044 | AC-044.3 |
| BR-016 | Draft marking until approved | Assumed | FR-041, FR-043 | AC-041.1, AC-043.1 |
| BR-017 | Return with comments; new version on resubmission | Derived | FR-042, FR-045 | AC-042.1, AC-045.1 |
| BR-018 | Re-analysis on new documents; reopen after approval | Assumed | FR-011, FR-005, FR-058 | AC-011.2, AC-011.3, AC-058.2 |
| BR-019 | Escalation and referral conditions | **Open — not supplied** | FR-004 (manual referral only) | AC-004.2 |
| BR-020 | All actions audited | Derived | FR-052 | AC-052.1 |
| BR-021 | Need-to-know access to personal data | Assumed | FR-051; NFR-003 | AC-051.1 |
| BR-022 | System-generated content identifiable | Recommended | FR-057 | AC-057.1 |
| BR-023 | No external communication by the System | Assumed | FR-035, FR-036 | AC-036.2 |
| BR-024 | Configuration changes apply to new cases | Assumed | FR-054 | AC-054.1 |
| BR-025 | Illegible document does not satisfy checklist | Recommended | FR-010, FR-021 | AC-021.2 |

## 6. Validation / Test Scenarios

| TS | Scenario | Type | Covers |
|---|---|---|---|
| TS-01 | Case creation with complete, incomplete and duplicate-reference data | Functional | FR-001, FR-002 |
| TS-02 | Upload of valid, unsupported, oversized, corrupt and password-protected files; processing status; retry; each agreed format | Functional | FR-006, FR-007, FR-013; NFR-017 |
| TS-03 | Classification of prepared documents; correction; unclassified; duplicate; illegible page; viewer | Functional | FR-008, FR-009, FR-010, FR-012 |
| TS-04 | Extraction and summary on prepared documents; evidence links; low-confidence marker; correction with history; timeline | Functional | FR-014 to FR-018, FR-020 |
| TS-05 | Bill table and arithmetic; claimed amount against bill total, using bills with known sums | Functional | FR-019, FR-025 |
| TS-06 | Completeness against a configured checklist; illegible required document; no checklist; mandatory field missing; waiver with and without reason and permission | Functional | FR-021, FR-022, FR-023 |
| TS-07 | Consistency checks on prepared cases with seeded mismatches and on a clean case; disabled check; finding content | Functional | FR-024, FR-026 |
| TS-08 | Disposition of findings in each state; dismissal without reason; manual finding | Functional | FR-027, FR-028 |
| TS-09 | Policy library entry; linking; no policy; known clause presented; date inside and outside period; determination; search | Functional | FR-029 to FR-034 |
| TS-10 | Information request life cycle; draft text; confirmation that nothing is sent | Functional | FR-035, FR-036 |
| TS-11 | Claim Assessment Note generation against template; confirmed versus dismissed findings; citations; generated-content marking | Functional | FR-037, FR-039, FR-057 |
| TS-12 | Investigation Report generation on a referred and a non-referred case; citations | Functional | FR-038, FR-039 |
| TS-13 | Editing; draft marking; versions after return; export of approved and unapproved reports | Functional | FR-040 to FR-043 |
| TS-14 | Submission gate; return with and without comment; approval by authorised, unauthorised and authoring user; history | Functional | FR-044 to FR-048 |
| TS-15 | Supplementary document resolving a missing item, changing a finding, and uploaded after approval | Functional | FR-011 |
| TS-16 | Assignment, reassignment, referral; permitted and forbidden status transitions; search within and outside permission | Functional | FR-003, FR-004, FR-005 |
| TS-17 | User creation, change, deactivation; unauthenticated access; full role-by-function permission matrix | Functional / security | FR-049, FR-050, FR-051 |
| TS-18 | One of each audited action; filters; export; attempts to alter audit records | Functional / security | FR-052, FR-053; NFR-012 |
| TS-19 | Change of each configuration type; effect on new and existing cases | Functional | FR-054; NFR-016 |
| TS-20 | Metrics report against cases with known timings; notifications on assignment, return, approval | Functional | FR-055, FR-056 |
| TS-21 | Inspection of all statuses, fields, generated drafts and outputs for any claim decision or recommendation | Compliance | FR-005, FR-041; BR-001 |
| TS-22 | Encryption, session time-out, lock-out, data-flow inspection, compliance checklist | Security | NFR-001 to NFR-005 |
| TS-23 | Processing time, response time and load at agreed volumes | Performance | NFR-006, NFR-007, NFR-008 |
| TS-24 | Availability measurement; induced failures and concurrent edits; backup restore; failure logging | Reliability | NFR-009, NFR-010, NFR-011, NFR-020 |
| TS-25 | Validation-set run with known answers: classification, extraction, missing-document, discrepancy and clause measures; evidence-link coverage; unsupported language | Quality | NFR-013, NFR-014, NFR-019 |
| TS-26 | Close; read-only check; reopen with and without reason; retention and disposal | Functional | FR-058; NFR-018 |
| TS-27 | Main workflow in each agreed browser; unaided completion by trained test users | Usability | NFR-015 |

## 7. Coverage Summary

| Check | Result |
|---|---|
| Business objectives with at least one business requirement | 9 of 9 |
| Business requirements with at least one functional requirement | 13 of 13 |
| Functional requirements with a use case | 58 of 58 |
| Functional requirements with at least one acceptance criterion | 58 of 58 |
| Functional requirements with a test scenario | 58 of 58 |
| Non-functional requirements with an acceptance criterion and test scenario | 20 of 20 |
| Business rules with an enforcing requirement and a verifying criterion | 25 of 25 (BR-019 covers manual referral only; its conditions are not supplied) |
| Use cases with at least one functional requirement | 16 of 16 |
| Acceptance criteria — functional | 96 |
| Acceptance criteria — non-functional | 20 |

## 8. Traceability Gaps and Caveats

| # | Gap | Consequence | Resolution |
|---|---|---|---|
| 1 | BO-08 is an assumed objective with no agreed measure | SC-10 cannot be tested | OQ-03 |
| 2 | 9 of 20 non-functional acceptance criteria are not yet executable, and 1 (AC-NFR-015) is only partly executable | Performance, capacity, availability, recovery, accuracy, compliance and retention cannot be accepted until parameters are agreed | PD-02; OQ-15, OQ-35, OQ-36, OQ-38, OQ-40 to OQ-42 |
| 3 | Success criteria SC-01, SC-05, SC-08 and SC-10 need a baseline and live use | Business benefit is not provable at system acceptance | OQ-04, OQ-05, OQ-45 |
| 4 | BR-019 has no content | No escalation logic is specified or tested | OQ-09 |
| 5 | Ten functional requirements depend wholly on proposed changes not yet approved (FR-020, FR-035, FR-036, FR-044 to FR-048, FR-055, FR-056), and FR-029 depends on one in part (guidelines) | These rows are removed or amended if the Client rejects PC-01, PC-02, PC-04, PC-05 or PC-06 | Client decisions |
| 6 | Checklists, field lists, checks and templates are configuration with no content yet | Functional criteria run on prepared test configuration until Client content exists | OQ-18 to OQ-20, OQ-25 |
