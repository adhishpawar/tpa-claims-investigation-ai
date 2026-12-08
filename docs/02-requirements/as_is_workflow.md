# Existing Business Workflow (As-Is)

| Item | Detail |
|---|---|
| Project | AI-Assisted Insurance Claims Investigation & Assessment System |
| Document | `as_is_workflow.md` — Stage 2 deliverable |
| Version | 1.0 — Draft for Client Review |
| Date | 2026-12-08 |
| Lead | Business Analyst, with Client Representative |
| Related | `to_be_workflow.md`, `objective.md` §3 |

Tags: **[C]** confirmed · **[A]** assumption · **[R]** recommendation · **[Q]** open question.

> **Reliability of this document.** The source documents describe the current process in a few sentences. Activities tagged [C] come from them. The sequence, the role performing each step and the tools used are the team's reconstruction [A] and have **not** been observed or confirmed. A walkthrough with Client staff is needed before this workflow is treated as a baseline.

---

## 1. Scope of the As-Is Process

From receipt of a health insurance claim and its documents by the TPA, to a claim assessment note or investigation report being ready for further review. [C]

Claim decision, communication of the decision and payment follow, but are outside the process examined here.

## 2. Current Workflow

| Step | Activity | Performed by | Status |
|---|---|---|---|
| AS-1 | A claim is received from an insurance company's policyholder or a hospital, with supporting documents | TPA intake | [C] that claims with multiple documents are received; channel is [Q] (OQ-14) |
| AS-2 | The claim is registered in the Client's existing claim system and allotted to an employee | Processing Executive | [A] — OQ-30, OQ-31 |
| AS-3 | Each document is opened and read individually to find out what it is and what it contains | Processing Executive / Assessor | [C] "reviewing multiple documents individually" |
| AS-4 | The employee checks whether the documents needed for the claim are all present | Processing Executive / Assessor | [C] "identify missing information" |
| AS-5 | Medical information is understood: diagnosis, treatment, duration of stay, investigations | Assessor / Medical Reviewer | [C] |
| AS-6 | Financial information is understood: bill items, totals, amount claimed | Assessor | [C] |
| AS-7 | The relevant policy document is located and read to find the conditions that apply to this claim | Assessor | [C] "verify applicable policy conditions"; "referring to different policy documents" |
| AS-8 | Internal guidelines are consulted | Assessor | [C] |
| AS-9 | Information is compared across documents to detect inconsistencies | Assessor / Medical Reviewer | [C] |
| AS-10 | Where information is missing or unclear, the hospital or claimant is contacted and a response awaited | Assessor / Processing Executive | [C] "coordinating with hospitals and claimants for additional information"; channel is [Q] (OQ-11) |
| AS-11 | Where the claim requires it, the claim is referred for investigation | Assessor / Manager | [A] — trigger is [Q] (OQ-09) |
| AS-12 | A claim assessment note is written | Assessor | [C] |
| AS-13 | A detailed investigation report is written | Investigation Officer | [C] |
| AS-14 | The note or report goes for further review | Senior Claims Manager | [C] "structured reports for further review" |
| AS-15 | The reviewer asks for corrections or clarifications; the author revises and resubmits | Manager / author | [C] "repeated corrections and clarifications during report review" |
| AS-16 | The reviewed report is used to decide the claim | Authorised employees / insurer | [A] |

```
Claim + documents received
        │
        ▼
Register / allot ──► Read each document ──► Check completeness ──┐
                                                                │ missing?
                                              ┌─────────────────┤
                                              ▼                 ▼
                                   Contact hospital /     Understand medical
                                   claimant, wait         and financial facts
                                              │                 │
                                              └────────►────────┤
                                                                ▼
                                             Find policy conditions + guidelines
                                                                │
                                                                ▼
                                              Compare across documents
                                                                │
                                       ┌────────────────────────┤
                                       ▼                        ▼
                             Refer for investigation     Write assessment note
                                       │                        │
                                       ▼                        │
                             Write investigation report         │
                                       └───────────►────────────┤
                                                                ▼
                                                   Review ◄──► Corrections
                                                                │
                                                                ▼
                                                   Used for claim decision
```

## 3. Manual Activities

| Activity | Why it is costly |
|---|---|
| Opening and reading each document | Many documents per claim; same facts repeated in different places |
| Identifying which document is which | Mixed scans, inconsistent naming |
| Re-keying facts into notes and reports | Same data typed several times |
| Locating the applicable policy clause | Different wordings for each insurer and product |
| Comparing values across documents | Depends on memory and attention; easy to miss |
| Writing reports from scratch | Structure and depth vary by author |
| Chasing missing information | Open items tracked informally [A] |

## 4. Existing Systems and Tools

Nothing is stated in the source documents. [Q]

| Likely tool | Status |
|---|---|
| Core claim processing / TPA system | [A] — OQ-30 |
| Shared folders or a document management system | [A] — OQ-33 |
| Email for receiving documents and contacting hospitals and claimants | [A] — OQ-14 |
| Word-processing or spreadsheet templates for reports | [A] — OQ-25 |
| Insurer portals | [A] — OQ-30 |

## 5. Documents and Information Used

| Document | Used for | Status |
|---|---|---|
| Insurance policy | Cover, period, conditions, limits | [C] |
| Claim form | Claimant, patient, claim details | [C] |
| Hospital bills | Charges claimed | [C] |
| Discharge summary | Diagnosis, treatment, dates | [C] |
| Medical reports | Clinical evidence | [C] |
| Prescriptions | Treatment evidence | [C] |
| Investigation reports | Diagnostic test results (assumed meaning; could also mean field investigation reports — OQ-19) | [C] |
| Other supporting evidence | Varies | [C] — contents [Q] |
| Internal guidelines | How to assess | [C] |

## 6. Bottlenecks and Challenges

| Challenge (from Proposal) | Where it occurs |
|---|---|
| CH-1 Manual examination of multiple documents | AS-3, AS-5, AS-6 |
| CH-2 Information spread across documents | AS-5 to AS-9 |
| CH-3 Repeated verification across documents | AS-9, AS-15 |
| CH-4 Time-consuming policy clause identification | AS-7, AS-8 |
| CH-5 Manual identification of missing information and inconsistencies | AS-4, AS-9 |
| CH-6 Dependency on experienced employees | AS-7, AS-9, AS-11, AS-13 |
| CH-7 Manual preparation of structured reports | AS-12, AS-13 |
| CH-8 Repeated corrections during review | AS-15 |

## 7. Operational Dependencies

- Timely response from hospitals and claimants to requests for information. [C]
- Availability of the correct policy wording for the claim. [A]
- Availability of experienced staff for complex claims. [C]
- Turnaround commitments to insurers and regulatory timelines for claim handling. [A] — not mentioned in the source documents; OQ-41.

## 8. What Is Not Known About the Current Process

| Gap | Question |
|---|---|
| How documents arrive and in what form | OQ-14, OQ-16 |
| Volumes and time taken per claim today | OQ-04, OQ-15 |
| Who does which step | OQ-06 |
| What triggers an investigation | OQ-09 |
| How review works and why reports are returned | OQ-28 |
| Which systems are used | OQ-30 to OQ-34 |
| Whether every claim goes through the full process | OQ-13 |
