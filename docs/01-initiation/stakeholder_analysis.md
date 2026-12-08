# Stakeholder Analysis

| Item | Detail |
|---|---|
| Project | AI-Assisted Insurance Claims Investigation & Assessment System |
| Document | `stakeholder_analysis.md` — Stage 2 deliverable |
| Version | 1.0 — Draft for Client Review |
| Date | 2026-12-08 |
| Lead | Business Analyst, with Client Representative and Project Manager |
| Related | `objective.md`, `user_roles_and_responsibilities.md`, `open_questions.md` |

Tags: **[C]** confirmed in source documents · **[A]** assumption · **[R]** recommendation · **[Q]** open question.

---

## 1. Purpose

To identify who uses, administers, reviews, approves and is affected by the System, and what each party needs from the project.

## 2. Stakeholder Register

### 2.1 Client — system users

| ID | Stakeholder | Interest in the System | Influence | Status |
|---|---|---|---|---|
| ST-01 | Claims Processing Executives | Less time spent sorting and reading documents; clear list of what is missing | Medium | [C] named as primary user |
| ST-02 | Claims Assessors | Consolidated view of the claim; discrepancies and policy conditions surfaced; draft assessment note | High | [C] |
| ST-03 | Medical Reviewers | Medical information in one place with source evidence | High | [C] |
| ST-04 | Claims Investigation Officers | Evidence and findings organised; draft investigation report | High | [C] |
| ST-05 | Senior Claims Managers | Consistent reports needing fewer corrections; visibility of workload | High | [C] |
| ST-06 | System Administrator | Ability to manage users, templates and checklists without vendor help | Medium | [R] — PC-03 |
| ST-07 | Auditor / Compliance reviewer (read-only) | Ability to see who did what on a case | Medium | [R] — PC-03 |

### 2.2 Client — non-user stakeholders

| ID | Stakeholder | Interest | Influence | Status |
|---|---|---|---|---|
| ST-08 | Project Sponsor / Head of Claims | Productivity, capacity for growing claim volume, return on investment | Very high | [Q] — not identified (OQ-02) |
| ST-09 | Compliance / Legal | Lawful handling of personal health data; regulator expectations; defensible audit trail | Very high | [A] |
| ST-10 | Information Security | Access control, data protection, hosting approval | High | [A] |
| ST-11 | Client IT | Hosting, devices, network, existing systems, support | High | [A] |
| ST-12 | Training / Operations leads | Onboarding of users, process change | Medium | [A] |

### 2.3 External parties

| ID | Stakeholder | Relationship | System access | Status |
|---|---|---|---|---|
| ST-13 | Insurance companies | Send claims and policies to the TPA; are the TPA's principals | None [A] | [C] as claim source. Whether they receive the reports is [Q] (OQ-26) |
| ST-14 | Hospitals | Issue bills, discharge summaries, medical records; answer queries | None [A] | [C] |
| ST-15 | Claimants / insured persons | Submit claims and documents; answer queries; are the data subjects | None [A] | [C] |
| ST-16 | Regulator (IRDAI) and data-protection authority | Set obligations the Client must meet | None | [A] — obligations to be confirmed (OQ-35) |

### 2.4 Service Provider

| ID | Role | Responsibility |
|---|---|---|
| ST-17 | Project Manager | Scope, plan, risks, decisions, consistency of deliverables |
| ST-18 | Business Analyst | Elicitation, workflows, requirements |
| ST-19 | Solution Architect / Technical Lead | Feasibility, constraints, integration needs |
| ST-20 | QA / Testing Lead | Testability, acceptance criteria, validation approach |

## 3. Answers to the Key Stakeholder Questions

| Question | Answer | Status |
|---|---|---|
| Who will use the System? | Claims Processing Executives, Claims Assessors, Medical Reviewers, Claims Investigation Officers, Senior Claims Managers | [C] |
| What are their responsibilities? | Described at a general level only. Detailed division of duties is assumed in `user_roles_and_responsibilities.md` | [A] — OQ-06 |
| Who will administer the System? | A System Administrator role at the Client | [R] — who holds it is [Q] |
| Who will review and approve its outputs? | "Authorized employees" per the Proposal. Assumed to be Senior Claims Managers, with Medical Reviewers confirming medical content | [C] principle; [A] role mapping — OQ-07 |
| Who are the decision-makers on claims? | Authorised employees of the Client (and, ultimately, the insurer). Never the System | [C] |
| Who are the decision-makers on the project? | Project sponsor and nominated approvers | [Q] — OQ-02 |

## 4. Influence / Interest Grid

| | Low interest | High interest |
|---|---|---|
| **High influence** | Client IT (ST-11) | Sponsor (ST-08), Senior Claims Managers (ST-05), Compliance / Legal (ST-09), Information Security (ST-10) |
| **Low influence** | Hospitals (ST-14), Claimants (ST-15) | Assessors (ST-02), Medical Reviewers (ST-03), Investigation Officers (ST-04), Processing Executives (ST-01), Administrator (ST-06) |

**Engagement approach [R]:**
- High influence, high interest — involve in every decision and every document approval.
- Low influence, high interest — involve in workflow validation, sample review and user acceptance testing. These are the people whose daily work changes.
- High influence, low interest — consult early on hosting, access and security so that their constraints are known before design.
- External parties — not engaged directly; their needs are represented by the Client.

## 5. Stakeholder Needs and Concerns

| Stakeholder | Need | Likely concern | How requirements respond |
|---|---|---|---|
| Processing Executives | Faster intake and sorting | Extra data entry on top of the existing system | Upload-driven intake; integration questions raised (OQ-30, OQ-31) |
| Assessors | One view of the claim | Being held responsible for the System's mistakes | Evidence beside every value; corrections recorded; nothing final without human confirmation |
| Medical Reviewers | Medical facts with sources | System drawing clinical conclusions | The System extracts and presents; it gives no clinical opinion |
| Investigation Officers | Organised evidence and a report draft | Loss of control over report wording | Draft is fully editable |
| Senior Claims Managers | Consistent reports, less rework | Loss of oversight | Review, return and sign-off steps; audit trail |
| Compliance | Lawful processing | Personal health data exposed to third parties | Privacy and security requirements (NFR-001 to NFR-005); OQ-35, OQ-36 |
| Sponsor | Demonstrable benefit | Benefit cannot be shown | Success measures defined; baselines requested (OQ-04) |

## 6. Communication and Approval Matrix (proposed) [R]

| Deliverable | Prepared by | Reviewed by | Approved by |
|---|---|---|---|
| `objective.md` | Project Manager | All team roles | Sponsor [Q] |
| Workflows, roles, business rules | Business Analyst | Senior Claims Manager, user representatives | Head of Claims [Q] |
| `BRD.md` | Business Analyst / Project Manager | Senior Claims Manager, Compliance | Sponsor [Q] |
| `SRS.md`, `use_cases.md` | Business Analyst / Solution Architect | User representatives, Client IT, Information Security | Sponsor or delegate [Q] |
| `acceptance_criteria.md`, RTM | QA Lead | User representatives | Acceptance authority [Q] — OQ-45 |

## 7. Gaps

- No individual stakeholders are named in the source documents. All names and approval authorities are open (OQ-02).
- Insurers are stakeholders whose format and content expectations may shape the reports, yet nothing is known about them (OQ-25, OQ-26).
- The relationship between Medical Reviewer sign-off and Senior Claims Manager sign-off is unknown (OQ-07).
