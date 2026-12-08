# Integration Requirements

| Item | Detail |
|---|---|
| Project | AI-Assisted Insurance Claims Investigation & Assessment System |
| Document | `integration_requirements.md` — Stage 2 deliverable |
| Version | 1.0 — Draft for Client Review |
| Date | 2026-12-08 |
| Lead | Solution Architect, with Business Analyst |
| Related | `SRS.md` §10, `open_questions.md` |

Tags: **[C]** confirmed · **[A]** assumption · **[R]** recommendation · **[Q]** open question.

---

## 1. Position

**Neither source document mentions any existing system, interface, repository or third-party service.** No integration is therefore a confirmed requirement.

Working position for the first release [A]: the System operates stand-alone. Documents come in by user upload and reports go out by user export. Each integration below is a **candidate** that needs Client confirmation before it enters scope.

This position has a cost the Client should weigh: without integration, case details are typed into two systems and documents are handled twice (RK-11).

## 2. Candidate Integrations

| ID | Candidate | Direction | What it would do | Evidence | Status | Question |
|---|---|---|---|---|---|---|
| INT-01 | Client's core claim processing / TPA system | In | Supply claim reference, insurer, policy number and claimant details so they are not re-keyed | None — existence assumed | Requires confirmation | OQ-30, OQ-31 |
| INT-02 | Client's core claim system | Out | Receive the approved report or its status | None | Requires confirmation | OQ-34 |
| INT-03 | Document repository / document management system | In | Supply claim documents without manual upload | None | Requires confirmation | OQ-33 |
| INT-04 | Email / shared mailbox | In | Capture documents arriving by email | None | Requires confirmation | OQ-14 |
| INT-05 | Corporate identity provider (single sign-on) | In | Authenticate users with existing corporate credentials | None | Proposed [R] if the Client has one | OQ-32 |
| INT-06 | Insurer systems or portals | In / Out | Obtain policy data; deliver reports | None | Requires confirmation — assumed out of scope | OQ-26, OQ-30 |
| INT-07 | Hospital systems | In | Obtain medical records or bills directly | None | Assumed out of scope | — |
| INT-08 | Outbound email or messaging to hospitals and claimants | Out | Send information requests | None; excluded by BR-023 | Assumed out of scope | OQ-11 |
| INT-09 | Document reading / language-processing services (possibly third-party) | Internal dependency | Read scanned documents and analyse text | Implied by "AI-Assisted" | Technology not selected at this stage; permissibility must be confirmed | OQ-36 |
| INT-10 | Policy wording source | In | Keep the policy reference library current | None | Manual upload by administrator assumed [A] | OQ-21 |

## 3. Requirements That Hold Whatever Is Decided

| ID | Requirement | Reason |
|---|---|---|
| IR-01 | The System shall be usable with manual upload and manual export alone. | Keeps the first release independent of integration decisions |
| IR-02 | Every case shall carry the Client's own claim reference number as entered or received. | Allows cases to be matched to the existing claim system now and integrated later |
| IR-03 | Reports shall be exportable in a file format the Client can store and forward through its existing channels. | No outbound integration assumed |
| IR-04 | Any processing of claim data by a service outside the Client's control shall happen only under terms approved by the Client's compliance function. | C-02, NFR-005 |
| IR-05 | The design shall not prevent later addition of an inbound case-data interface and an outbound report interface. | Avoids rework if INT-01 to INT-03 are approved later |

IR-01 to IR-03 are covered by FR-006, FR-001 and FR-043. IR-04 is covered by NFR-005. IR-05 is a design constraint recorded in `SRS.md` §14 (SC-C4).

## 4. Feasibility Notes (Solution Architect)

- Stand-alone operation is feasible and carries the least delivery risk.
- Single sign-on is commonly available and low-risk if the Client has a standard identity provider; otherwise the System manages its own accounts (FR-050).
- INT-09 is the dependency with the greatest effect on feasibility. If third-party processing of personal health data is not allowed, document reading and analysis must run inside an environment the Client controls, which affects cost, capability and hosting (OQ-36, OQ-37).
- No interface specifications can be written until the systems are identified. None are attempted here.

## 5. Information Needed From the Client

| Ref | Needed |
|---|---|
| OQ-30 | Inventory of systems used in claim assessment today |
| OQ-31 | Where the claim reference originates; whether claim data can be provided electronically |
| OQ-32 | Identity provider and authentication standards |
| OQ-33 | Where claim documents are stored today |
| OQ-34 | Whether approved reports must be returned to another system |
| OQ-36 | Policy on third-party processing of claim data |
| OQ-37 | Hosting expectations |
