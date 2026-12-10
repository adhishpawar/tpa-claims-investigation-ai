# Decision Log

| Item | Detail |
|---|---|
| Project | AI-Assisted Insurance Claims Investigation & Assessment System |
| Document | `decision_log.md` |
| Owner | Project Manager |
| Related | `open_questions.md`, `objective.md`, `user_roles_and_responsibilities.md`, `to_be_workflow.md` |

Decisions below were given by the **project owner** on 2026-12-10. They are tagged **[PO]**. Where a decision states a fact about the Client's own operations, it still needs to be confirmed with the Client during the SME process study. Those decisions are marked "Client to confirm".

---

## DEC-01 — Single client (OQ-01)

The System is built for one TPA. It is not a multi-customer product. Assumption A-01 is now a decision and X-9 stays out of scope. Risk RK-13 is closed.

## DEC-02 — No named sponsor (OQ-02)

No sponsor or separate approver has been named. Until one is, the project owner gives decisions. Client-side sign-off of the BRD, the SRS and acceptance (PD-04, OQ-45) is **still open**.

## DEC-03 — Objective: interactive, human-in-the-loop AI assistance (OQ-03)

BO-08 is replaced by:

> **BO-08 (revised):** Enable any trained employee, not only the most experienced, to complete assessment and investigation work with less effort by using AI assistance. The work is done through an interactive workflow. It is not a one-click application.

- The System is an **interactive workflow application**. A human stays in the loop from the start of a case until the report is finalised.
- No single action takes a claim from documents to a finished report.

## DEC-04 — Delivery approach and AI role (OQ-04 direction; OQ-10 reaffirmed)

The aim is to minimise the effort of building the report and of gathering the information it needs. The approach has four steps:

| Step | Description |
|---|---|
| 1. Digitise the current process | Model the Client's process as it runs today inside the System, before changing it |
| 2. Identify AI opportunities | Find the steps that AI can automate or make faster |
| 3. AI prepares, employee uses | AI gathers and arranges everything the employee needs: documents, extracted facts, gaps, discrepancies, policy clauses, evidence |
| 4. Joint final walkthrough | The employee and the AI go through the case together. The employee finalises every comment and conclusion. AI then formats the reviewed draft into the template |

- **Decision authority:** the final comment is always made by the employee. This confirms BR-001 and BR-002, and the answer to OQ-10 is "findings and drafting only".
- **Baselines (OQ-04) and targets (OQ-05):** these will be set from a study of how the Client's SMEs actually work. They stay open until that study is done. The study guide is in `client-inputs/sme_process_study_guide.md`.

## DEC-05 — Targets follow the Client's workflow (OQ-05)

Targets will be defined from the Client's working flow after the SME study (see DEC-04). OQ-05 stays open.

## DEC-06 — All health claims from the start (OQ-13)

Every health claim goes through the System, with no subset or pilot filter. This affects volume (OQ-15) and capacity (NFR-008). Client to confirm volumes.

## DEC-07 — Role-based workflows, RBAC and role phasing (OQ-06 partial)

- The System has **role-based workflows** together with **role-based access control**.
- **Wave 1 roles:**

  | Role | Focus |
  |---|---|
  | R-CPE, R-CA, R-MR | Handle documents, verify them and identify gaps. Then produce the Claim Assessment Note with AI in the loop |
  | **R-CIO (primary AI role)** | Investigate referred claims and write the Investigation Report. This role makes the heaviest use of AI, because all findings and documents are already up to date in the case by the time it reaches the investigator |

- **Deferred roles:** R-SCM, R-ADM and R-AUD are administrative or oversight roles. They will be revisited later.
  - The review and sign-off steps (FR-044 to FR-048) and administration (FR-049, FR-054) need some role to perform them. Until R-SCM, R-ADM and R-AUD are designed, those functions stay specified but their actor is unconfirmed.
- Exact duties and hand-offs within wave 1 still come from the SME study. Client to confirm.

## DEC-08 — Solution shape (direction, not design)

The solution has three parts: a user interface, a backend and an AI service. No technology has been chosen. Detailed architecture is still outside this phase.

## DEC-09 — Working assumptions accepted

The project owner agrees with the working assumptions in `open_questions.md` and with A-01 to A-14. These are now the **project baseline**. Every assumption that states a fact about the Client must still be confirmed through `client-inputs/client_information_request.md`.

## DEC-10 — Senior Claims Manager joins wave 1 (resolves OI-01)

Decided 2026-12-10. **R-SCM is a wave 1 role.** It owns these functions:

- Case assignment and referral for investigation (FR-004)
- Report review, return and approval (FR-044 to FR-048, BR-005)
- Waivers reserved to the manager (FR-023)
- Closing and reopening cases (FR-058)
- Operational metrics (FR-055)

R-ADM and R-AUD remain deferred.

---

## Effect on Open Questions

| OQ | New status |
|---|---|
| OQ-01 | **Closed** — DEC-01 |
| OQ-02 | Partly answered. No sponsor; the project owner decides. Acceptance authority is still open |
| OQ-03 | **Closed** — DEC-03 |
| OQ-04 | Open. Method decided (SME study) — DEC-04 |
| OQ-05 | Open. Method decided — DEC-05 |
| OQ-06 | Partly answered. Role phasing and RBAC decided; duties still from the SME study — DEC-07 |
| OQ-10 | **Closed** — findings and drafting only; the employee finalises — DEC-04 |
| OQ-13 | **Closed** — all health claims — DEC-06 |
| All others | Open. The working assumption is accepted as the baseline (DEC-09) and will be requested from the Client |

---

## Open Items Raised by the Client-Inputs Pack Review (2026-12-10)

| # | Item | Status |
|---|---|---|
| OI-01 | **No wave-1 owner for oversight functions.** With R-SCM deferred, nobody in wave 1 can approve a report (BR-005), refer a case for investigation, waive items reserved to the manager, or close and reopen cases (FR-058). | **Resolved — DEC-10:** R-SCM is brought into wave 1 |
| OI-02 | Referred cases need two reports. The status model only allowed one approval per case. | **Fixed.** `SRS.md` §7.1 now has a transition from Report Approved (Investigation Report) to Under Assessment |
| OI-03 | Medical Reviewer commenting. The permission matrix lets R-MR comment on reports, but FR-045 names only "the reviewer". | Open. Tied to OQ-07 |
| OI-04 | FR-054 and NFR-016 list five configurable items. Policy clause categories and date conditions (FR-031, FR-032) are configured too but are not listed. | **Fixed** in SRS v1.1 (FR-054, NFR-016; AC-NFR-016 updated) |
| OI-05 | No path back from drafting the assessment note to investigation when the assessor finds an issue. | Open. To be confirmed in the SME study |
| OI-06 | The investigation report template's note named the wrong human-only sections (8 and 9). | **Fixed.** The note now names sections 9 and 10, and the template was regenerated. The skeleton in survey §5 keeps its own numbering |
