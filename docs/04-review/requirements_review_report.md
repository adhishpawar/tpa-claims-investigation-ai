# Requirements Review and Validation Report

| Item | Detail |
|---|---|
| Project | AI-Assisted Insurance Claims Investigation & Assessment System |
| Document | `requirements_review_report.md` — Stage 4 deliverable |
| Version | 1.0 |
| Date | 2026-12-08 |
| Chaired by | Project Manager |
| Participants | Client Representative, Business Analyst, Solution Architect, QA Lead (all simulated roles) |
| Documents reviewed | The 15 documents produced in Stages 1 to 3 |

---

## 1. Outcome

**The requirement set is internally consistent and complete to the limit of the information in the two source documents. It is ready for Client review. It is not ready for design.**

- All 9 business objectives are carried by business requirements, all 13 business requirements by functional requirements, and all 58 functional requirements by a use case, at least one acceptance criterion and a test scenario.
- 16 review findings were raised. 11 were corrected in the documents. 5 cannot be closed without the Client and are carried as open questions or pending decisions.
- Only two business rules (BR-001, BR-002) and eight of the nine objectives are confirmed by the Client's own documents. Role duties, the workflow sequence, 23 of 25 business rules, all checklists and all non-functional targets are assumptions or proposals.
- No Client confirmation has been invented. 46 questions remain open, 21 of them blocking.

## 2. What the Review Covered and Its Limits

| Aspect | How it was done |
|---|---|
| Cross-document identifier consistency | Checked mechanically: every identifier used in any document (FR, NFR, BR, BRQ, BO, UC, AC, TS, OQ, PC, A, C, D, RK, SC, IN, OUT, INT, CH, ST) was matched against its definition; coverage of FR → UC → AC → TS was computed; priorities and BRQ mappings were compared between `requirements_analysis.md`, `SRS.md` and the RTM |
| Content review | Each role read the set against its own concern: business relevance (Client Representative), scope and consistency (Project Manager), completeness of workflow and rules (Business Analyst), feasibility (Solution Architect), testability (QA Lead) |

**Limits the Client should know about:**

1. The "Client Representative" is a simulated role reasoning from the Problem Statement and Proposal. It is not the Client. Its agreement is not Client approval.
2. The review team is one drafting team reviewing its own work. An independent reading by Client subject-matter experts is still needed and is likely to find domain errors, particularly in the role and workflow assumptions.
3. Nothing was validated against real claim files, real policy wordings or the Client's real process, because none has been provided.

## 3. Consistency Check Results

| Check | Result after corrections |
|---|---|
| Identifiers used but not defined | None |
| Functional requirements defined in `SRS.md` | 58 (49 Must, 6 Should, 3 Could) — same in `requirements_analysis.md` |
| Functional requirements without a use case | 0 |
| Functional requirements without an acceptance criterion | 0 |
| Functional requirements without a test scenario | 0 |
| Functional acceptance criteria | 96, no duplicate identifiers |
| Non-functional requirements / acceptance criteria | 20 / 20 |
| Acceptance criteria referenced in the RTM but not defined, or defined but not in the RTM | 0 / 0 |
| Use-case index and RTM agree on which use case carries each requirement | Yes |
| BRQ mapping agrees between `requirements_analysis.md` and the RTM | Yes |
| Business rules defined / referenced in `SRS.md` | 25 / 25 |
| Open questions defined | 46 (21 blocking, 18 high, 7 medium) |
| Open questions not referenced from any other document | OQ-43 (pilot / phasing), OQ-46 (training and support) — project-level questions with no requirement attached; acceptable |

## 4. Review Findings

Severity: **High** — would mislead the Client or leave a requirement unverifiable · **Medium** — inconsistency or ambiguity · **Low** — editorial.

### 4.1 Findings corrected in the documents

| # | Raised by | Type | Finding | Severity | Correction |
|---|---|---|---|---|---|
| RF-01 | QA Lead | Inconsistent | The RTM coverage summary stated 103 functional acceptance criteria; the actual number is 96 | Medium | RTM §7 corrected |
| RF-02 | Project Manager | Inconsistent | `open_questions.md` stated 19 blocking questions; the register contains 21 | Medium | Count corrected; H and M counts added |
| RF-03 | QA Lead | Inconsistent | RTM §8 stated that 11 non-functional criteria were not executable; `acceptance_criteria.md` shows 9, plus 1 partly | Medium | RTM §8 corrected |
| RF-04 | Project Manager | Inconsistent | RTM §8 said twelve functional requirements depend on unapproved changes; the list contains ten, plus part of FR-029 | Medium | RTM §8 corrected |
| RF-05 | Business Analyst | Incomplete | BR-018 (reopening after approval) listed FR-011 and FR-005 as enforcing requirements but omitted FR-058, which performs the reopening | Medium | `business_rules.md` and RTM §5 now list FR-058 |
| RF-06 | Project Manager | Inconsistent | `integration_requirements.md` pointed to `SRS.md` §13 for the design constraint; it is in §14 | Low | Reference corrected |
| RF-07 | Business Analyst | Incomplete | The status model let a case enter Awaiting Information only from Under Assessment, and always return to Under Assessment. A case under investigation could not wait for information without losing its status | Medium | `SRS.md` §7.1 amended: entry from either status, return to the status previously held |
| RF-08 | QA Lead | Inconsistent | `requirements_analysis.md` said eight non-functional requirements lacked a confirmed target, which matched neither the SRS nor the acceptance criteria | Low | Reworded to agree with `acceptance_criteria.md` §13 |
| RF-09 | Client Representative | Ambiguous | A case status named "Approved" would be read as approval of the claim | High | Named **Report Approved** in every document; `to_be_workflow.md` §3 and FR-005 state that no status represents a claim decision; AC-005.2 tests it |
| RF-10 | Solution Architect | Ambiguous / untestable | "Identify discrepancies" was unbounded: no system can be shown to find every discrepancy | High | FR-024 is bounded to a configured check catalogue; wording is "potential" throughout; detection quality moved to NFR-013 with a validation set |
| RF-11 | QA Lead | Ambiguous | Success-criterion identifiers (SC-01…) and system-constraint identifiers would have collided | Low | System constraints are numbered SC-C1 to SC-C7 in `SRS.md` §14 |

RF-09 to RF-11 were raised during drafting and settled before the documents were issued; they are recorded here because they shaped the requirements. RF-01 to RF-08 were found in the Stage 4 check and corrected afterwards.

### 4.2 Findings that remain open

| # | Raised by | Type | Finding | Severity | Carried as |
|---|---|---|---|---|---|
| RF-12 | QA Lead | Untestable until parameters agreed | Nine non-functional acceptance criteria (AC-NFR-004 to 009, 011, 013, 018) contain parameters only the Client can set. Accuracy (AC-NFR-013) is the most serious: without thresholds and a validation set, the central capability cannot be accepted or rejected | High | PD-02; OQ-15, OQ-35, OQ-36, OQ-38, OQ-40, OQ-41, OQ-42 |
| RF-13 | Client Representative | Scope | Ten functional requirements and part of an eleventh rest on six proposed changes that the Proposal does not contain. The largest is in-system review and sign-off (FR-044 to FR-048, all rated Must) | High | PC-01 to PC-06 |
| RF-14 | Business Analyst | Incomplete | BR-019 (escalation and investigation referral) has no content. The System therefore supports manual referral only | Medium | OQ-09 |
| RF-15 | Business Analyst | Incomplete | No rule exists for documents that arrive while a report is under review. FR-011 would re-analyse and reopen findings, but what happens to the report in review is undefined | Medium | OQ-29 (extended) |
| RF-16 | Client Representative | Objective without measure | BO-08 (less dependence on experienced staff) is inferred from a stated challenge, has no promised outcome in the Proposal and no agreed measure. The team cannot claim the System will achieve it | Medium | OQ-03 |

## 5. Validation Against Business Objectives

| Objective | Represented by | Reviewer judgement |
|---|---|---|
| BO-01 Reduce manual examination | BRQ-01, BRQ-02; FR-001 to FR-013 | Adequate. Benefit depends on document quality (RK-01) |
| BO-02 Faster consolidation | BRQ-03; FR-014 to FR-020 | Adequate. Field lists not yet supplied (OQ-19) |
| BO-03 Visibility of gaps and inconsistencies | BRQ-04, BRQ-05; FR-021 to FR-028 | Adequate in form. Checklists and checks not yet supplied (OQ-18, OQ-20) |
| BO-04 Policy condition review | BRQ-06; FR-029 to FR-034 | Adequate in form. Highest feasibility uncertainty (RK-05); no wordings supplied (OQ-21) |
| BO-05 Consistent reports | BRQ-08; FR-037 to FR-043 | Adequate. Templates not yet supplied (OQ-25) |
| BO-06 Evidence traceability | BRQ-07; FR-016, FR-026, FR-039; NFR-014 | Strong — testable at 100% |
| BO-07 Less rework | BRQ-09; FR-044 to FR-048 | Plausible, not demonstrated. The reasons reports are returned today are unknown (OQ-28); if they are matters of judgement, the System will change little |
| BO-08 Less dependence on experienced staff | BRQ-05, BRQ-06 | Weak — see RF-16 |
| BO-09 Human authority | BRQ-10; FR-027, FR-033, FR-041, FR-044, FR-046, FR-047 | Strong — enforced by gates and tested directly (TS-21) |

## 6. Scope Validation

| Question | Finding |
|---|---|
| Is anything in the Proposal missing from the requirements? | No |
| Is anything in the requirements beyond the Proposal? | Yes — PC-01 to PC-06, each flagged in every document where it appears |
| Does any requirement take or recommend a claim decision? | No. FR-041 forbids it and AC-041.2 and TS-21 test for it |
| Are there features included for technical interest alone? | FR-020 (timeline) and FR-056 (notifications) solve none of the eight stated challenges. They are rated Could and isolated as PC-05. The Client Representative role's position is that they should be dropped unless the Client asks for them |
| Were excluded items kept out? | Yes — no fraud scoring, external access, outbound messaging, payment or integration requirement appears |

## 7. Duplicate and Overlap Check

| Pair examined | Judgement |
|---|---|
| FR-021 (missing documents) / FR-022 (missing fields) | Distinct subjects; kept separate |
| FR-024 (consistency checks) / FR-025 (financial checks) / FR-032 (date checks) | Distinct check families producing the same kind of finding; kept separate for testability |
| FR-005 (status lifecycle) / FR-058 (close and reopen) | FR-058 is the user action; FR-005 is the rule; no conflict |
| FR-041 (draft marking) / BR-016 | Requirement implements the rule; not a duplicate |
| FR-016, FR-026, FR-039 (evidence links) | Same principle applied to values, findings and report statements; each needs its own test |
| BR-014 / BR-021 (access) | BR-014 is the mechanism, BR-021 the principle; both retained |

No duplicate requirement was found.

## 8. Testability Verdict

| Category | Count | Verdict |
|---|---|---|
| Functional acceptance criteria | 96 | All are observable pass/fail statements. All can be executed on prepared test data. Sixteen apply only if the related proposed change is approved (7 under PC-01, PC-04 and PC-05; 9 under PC-06) |
| Non-functional criteria executable now | 10 | Executable, three of them using proposed parameter values |
| Non-functional criteria partly executable | 1 | AC-NFR-015 — needs the browser list |
| Non-functional criteria not executable | 9 | Need Client parameters (RF-12) |
| Business success criteria | 10 | SC-06, SC-07 and SC-09 are testable at acceptance. SC-02, SC-03 and SC-04 are testable once targets are set. SC-01, SC-05, SC-08 and SC-10 need baselines and live use |

## 9. Outstanding Client Approvals

| # | Approval needed | Reference |
|---|---|---|
| 1 | Name the sponsor, the requirement approvers and the acceptance authority | OQ-02, OQ-45 |
| 2 | Confirm single-client scope | OQ-01 |
| 3 | Decide whether the System may suggest outcomes or amounts | OQ-10 |
| 4 | Accept or reject each proposed change | PC-01 to PC-06 |
| 5 | Confirm role duties and approval authority | OQ-06, OQ-07 |
| 6 | Confirm the assumed and recommended business rules | PD-03 |
| 7 | Confirm requirement priorities | PD-01 |
| 8 | Set non-functional targets and accuracy thresholds | PD-02 |
| 9 | State the compliance, hosting and third-party-processing position | OQ-35, OQ-36, OQ-37 |
| 10 | Supply sample claim files, checklists, policy wordings, guidelines and report formats | D-02 to D-04 |
| 11 | Supply baselines and expected improvements | OQ-04, OQ-05 |
| 12 | State the integration position | OQ-30 |
| 13 | Sign off `BRD.md` and `SRS.md` | PD-04 |

## 10. Recommendation

1. Issue the document set to the Client with `open_questions.md` §12 as the agenda for a requirements workshop.
2. Hold a process walkthrough with at least one person from each of the five user roles to replace the assumed As-Is workflow and role duties with observed ones.
3. Obtain sample claim files and the compliance position **before** any design work. Both can change what is feasible.
4. Re-issue the BRD and SRS as version 1.1 after the workshop, with tags updated from [A] to [C] where confirmed, and repeat this review.
5. Do not begin technical architecture, planning or development until items 1 to 4 of §9 are settled.

## 11. Review Sign-off

| Role | Position |
|---|---|
| Project Manager | Documents are consistent and may be issued for Client review |
| Business Analyst | Requirements reflect the source documents; role and workflow assumptions need validation |
| Solution Architect | No requirement is infeasible in principle; policy clause identification and handwritten content carry the most risk; OQ-36 and OQ-37 gate feasibility |
| QA Lead | Functional requirements are testable; nine non-functional criteria are not executable until parameters are agreed |
| Client Representative (simulated) | Objectives match the source documents; proposed changes PC-01 to PC-06 and all assumptions await the real Client's decision |
