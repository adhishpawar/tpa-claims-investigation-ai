# Survey: Claim Document Hierarchy, Assessment Categories and Investigation Report Structure

| Item | Detail |
|---|---|
| Project | AI-Assisted Insurance Claims Investigation & Assessment System |
| Document | `research/investigation_report_survey.md` — supporting research for OQ-18, OQ-19, OQ-25, OQ-27 |
| Version | 0.1 — Research draft |
| Date | 2026-12-09 |
| Prepared by | Business Analyst (desk research) |
| Status | **Not client-confirmed.** Use as a discussion starter for the requirements workshop |

Tags: **[S]** found in a public source (cited) · **[P]** common industry practice, from the team's domain knowledge, not verified by a source · **[R]** recommendation / proposed skeleton · **[Q]** must be confirmed by the Client.

---

## 1. What the Survey Found — and Did Not Find

| Looked for | Result |
|---|---|
| Public investigation-report template from an Indian TPA or insurer | **Not found.** No TPA or insurer publishes its investigator report format. The only lead was an unofficial Scribd upload described as a 2-page hospital investigation form for a Tamil Nadu government health scheme; its contents could not be read. [S] |
| Claim intimation format | Found — Health India TPA "CI Format" is a **Claim Intimation** form (not a "claim investigation" form). Its fields are listed in §4.1. [S] |
| Claim submission checklist | Found — Health India TPA checklist, 18 items, listed in §4.2. [S] |
| Claim form structure | Found — the IRDAI-standard claim form has **Part A** (insured/claimant) and **Part B** (hospital). [S] |
| Regulatory frame | IRDAI Master Circular on Health Insurance Business, 29 May 2024 (IRDAI/HLT/CIR/PRO/84/5/2024): consolidates claim-settlement rules for cashless and reimbursement; reported to require insurers/TPAs to collect documents from hospitals rather than the policyholder. IRDAI Insurance Fraud Monitoring Framework Guidelines (issued 9 Oct 2025, in force 1 Apr 2026) require a Fraud Monitoring Unit covering detection, investigation and reporting. Both known only from secondary coverage. [S] — full texts must be read before design |
| Samples of real submitted claim files / investigation reports | **None available publicly**, and none should be sought: they contain personal health data. Real samples must come from the Client under agreement (dependency D-02, A-07). |

**Conclusion:** the investigation report structure cannot be taken from a public standard. Sections 5–6 give a **proposed** skeleton built from the public document sets plus common practice. The Client's own formats (OQ-25) override it.

**Side finding that answers part of OQ-19:** in the public checklist, "investigation reports" means **diagnostic reports** (ECG, USG, CT, X-ray, blood reports). This supports assumption CF-07 in `requirements_analysis.md`. It is still to be confirmed for this Client.

## 2. Document Hierarchy

```
CLAIM FILE (one per claim / case)
│
├── 1. POLICY & MEMBERSHIP
│     ├── Policy schedule / certificate of insurance
│     ├── Policy wording (insurer · product · version)        → reference library
│     ├── Endorsements
│     ├── Member / e-card (TPA ID)
│     └── Previous policy copies (portability / continuity)  [P]
│
├── 2. INTIMATION & CLAIM FORMS
│     ├── Claim intimation (intimation form / mail copy)      [S]
│     ├── Pre-authorisation request (cashless)                [S]
│     ├── Claim Form Part A — insured / claimant              [S]
│     ├── Claim Form Part B — hospital                        [S]
│     └── Delay-condonation / clarification letter            [S]
│
├── 3. IDENTITY, KYC & PAYMENT
│     ├── Photo ID of patient; Aadhaar of patient             [S]
│     ├── KYC of patient and insured; contact details          [S]
│     └── Cancelled cheque with beneficiary name & IFSC        [S]
│
├── 4. HOSPITAL / MEDICAL RECORDS
│     ├── Discharge summary / transfer summary / death summary [S]
│     ├── Indoor case papers (ICP): admission notes, progress
│     │   notes, nursing chart, TPR chart, drug chart          [S] ICP · [P] contents
│     ├── Operation theatre notes / anaesthesia notes          [S]
│     ├── Treating doctor's certificate / referral slips       [S]
│     ├── First consultation papers (onset, history)           [P]
│     └── Hospital registration certificate (small hospitals)  [S]
│
├── 5. DIAGNOSTIC ("INVESTIGATION") REPORTS
│     ├── Lab / blood reports, histopathology (HPE)            [S]
│     ├── ECG, USG, X-ray, CT, MRI reports                     [S]
│     └── Imaging films, ECG strips, Doppler / angiogram CDs   [S]
│
├── 6. FINANCIAL
│     ├── Final hospital bill with break-up of all charges     [S]
│     ├── Payment receipts (deposit / final)                   [S]
│     ├── Pharmacy bills with supporting prescriptions         [S]
│     ├── Pre- and post-hospitalisation bills & prescriptions  [P]
│     └── Implant stickers / invoices                          [P]
│
├── 7. CLAIM-TYPE-SPECIFIC
│     ├── Accident: MLC / FIR                                  [S]
│     ├── Death: death certificate, post-mortem report         [S] PM · [P] certificate
│     └── Maternity / day care / OPD-type benefits            [P] — per product
│
├── 8. CORRESPONDENCE
│     ├── Deficiency / query letters and replies               [S] (checklist footnote) · [P]
│     └── Reminders, closure letters                           [P]
│
└── 9. OUTPUTS PREPARED BY THE TPA (see §3)
      ├── Assessment notes (pre-auth, enhancement, final)
      ├── Medical opinion
      ├── Investigation trigger note → Investigation Report(s)
      ├── Final Claim Assessment Note
      └── Quality / audit review note
```

Mapping to the System: groups 1–8 are the **input document types** for FR-008 classification and the BR-008 checklists; group 9 are **outputs** (FR-037, FR-038 and any new report types the Client confirms).

## 3. Categories of Assessments and Reports the TPA Prepares

All rows are **[P]** unless marked — they describe typical Indian TPA practice and must be validated against the Client's process (OQ-06, OQ-27).

### 3.1 By claim stage

| # | Stage | Assessment / report | Typical author | Feeds |
|---|---|---|---|---|
| A1 | Cashless — admission | **Pre-authorisation assessment** (admissibility on intimation, initial amount) | Medical officer / assessor | Authorisation letter |
| A2 | Cashless — during stay | **Enhancement assessment** | Medical officer / assessor | Enhanced authorisation |
| A3 | Cashless — discharge | **Final bill / discharge assessment** | Assessor | Final authorisation |
| A4 | Reimbursement | **Document scrutiny & deficiency assessment** | Processing executive | Query / deficiency letter |
| A5 | Both | **Medical scrutiny / medical opinion** | Medical reviewer | Assessment note |
| A6 | Both | **Billing / tariff assessment** (non-payables, room-rent proportionate deduction, package/tariff check) | Assessor / billing team | Assessment note |
| A7 | Both | **Policy-condition assessment** (cover, waiting periods, PED, exclusions, sub-limits, co-pay) | Assessor | Assessment note |
| A8 | Both | **Investigation trigger note** (why investigation is needed, what to verify) | Assessor / manager | Investigation mandate |
| A9 | Both | **Investigation Report(s)** — see §3.2 | Investigation officer / empanelled agency | Final assessment |
| A10 | Both | **Final Claim Assessment Note** (facts, findings, policy observations, computation, recommendation to the authorised approver) | Assessor | Insurer / approver |
| A11 | After decision | **Quality / audit review note** (sampled files) | QC / senior manager | Internal |

> **Scope warning.** A10 in practice usually contains a computation and recommendation. Under BR-001 and the open question OQ-10, the System must **not** draft that recommendation; the author writes it. A6's payable computation is likewise outside current scope (X-2) unless the Client decides otherwise.

### 3.2 Investigation report categories

| # | Investigation type | Purpose (what is verified) | Typical trigger |
|---|---|---|---|
| I1 | **Live / admission verification** (cashless, patient in hospital) | Patient physically admitted; identity matches; condition matches the request | Suspicious pre-auth; unknown hospital |
| I2 | **Hospital verification** (post-discharge) | ICP, registers, OT/lab records, bills match the claim; hospital exists and is equipped | Mismatched dates/bills; small or unregistered hospital |
| I3 | **Insured / claimant verification** | Identity, address, occupation, history of illness, statement of events | Identity doubts; PED suspicion |
| I4 | **Treating doctor verification** | Treatment actually given; doctor's statement | Inconsistent clinical record |
| I5 | **Pharmacy / chemist verification** | Pharmacy bills genuine, dispensed against prescription | High or unusual pharmacy bills |
| I6 | **Diagnostic centre / lab verification** | Reports genuine, test actually done | Suspect reports |
| I7 | **Past-history / PED verification** | Earlier consultations, records at other hospitals/doctors | Early claim in policy life; chronic condition |
| I8 | **Accident / MLC verification** | Police / MLC records, circumstances | Accident claims without MLC/FIR |
| I9 | **Death claim verification** | Cause and circumstances of death | Death during hospitalisation / PA benefit |
| I10 | **Document authenticity check** (desk) | Tampering, forged stamps, duplicate claims | Any anomaly found at scrutiny |

Each I-type produces one report; a case may have several. The Client must confirm which types it handles in-house vs. through empanelled agencies (OQ-09).

## 4. Public Samples Examined

### 4.1 Claim intimation form — field skeleton (Health India TPA "CI Format") [S]

| Block | Fields |
|---|---|
| Policy information | Insurance company; policy number; policy start/end date; policy holder; phone / mobile |
| Hospitalisation information | Patient name; TPA ID; age; sex; diagnosis; date & time of admission; probable discharge date; line of treatment; hospital name, address, city, state, contact; bed number |
| Doctors | Treating doctor name, address, contact; family physician name, address, contact |
| Other | Estimated expense; other relevant information; additional documents attached; intimation submitted by (insured / patient / relative / agent) |
| Declarations | Authorisation to obtain medical records from hospital, doctors, diagnostic centres, medical shops; photo-ID requirements; late intimation may result in "no claim" |
| Sign-off | Signature / thumb impression; name; date |

### 4.2 Claim submission checklist (Health India TPA) [S]

Claim form (IRDA format) · discharge / transfer / death summary · final bill with break-up · paid receipts · investigation (diagnostic) reports · imaging films, ECG strips, CDs · pharmacy bills with prescriptions · hospital registration certificate (small hospitals) · other original claim documents · MLC/FIR for accidents · copy of intimation mail · contact details of insured and patient · photo ID of patient · delay-clarification letter · KYC of patient and insured · indoor case papers · Aadhaar of patient · cancelled cheque with IFSC.

The source notes that the TPA will communicate any deficiency — supporting the information-request feature (PC-01).

## 5. Proposed Skeleton — Investigation Report (generic) [R]

Common shell for all I-types; each type adds the section in §6.

```
INVESTIGATION REPORT
0. Header
   Claim ref · TPA ID · Insurer · Policy no. · Claim type (cashless/reimbursement)
   Investigation type (I1–I10) · Investigator / agency · Date assigned · Date of visit(s) · Date of report
   Report version · Status: DRAFT — pending human review
1. Mandate
   Trigger note reference (A8) · Points to be verified (numbered list)
2. Claim Snapshot
   Patient (name, age, sex) · Hospital · Admission/discharge dates · Diagnosis · Procedure
   Amount claimed · Policy period · Policy inception (first) date
3. Documents Reviewed
   Table: document · source · date · page refs · authenticity remark
4. Verification Activities
   Table: date · place visited / person met · method (visit, call, records) · outcome
5. Point-wise Findings          ← one row per mandate point
   Point · Evidence observed (with citation) · Finding: Verified / Not verified / Discrepancy / Could not verify
6. Discrepancies Summary
   Discrepancy · documents in conflict · evidence citations · significance (investigator's view)
7. Statements Obtained
   Person · role · date · summary · attachment ref (signed statement)
8. Investigator's Observations   ← human-written only
9. Conclusion of Investigation   ← human-written only
   (facts established; NOT a claim decision)
10. Attachments
   Photos, signed statements, register extracts, copies of records — each with ID
11. Sign-off
   Investigator declaration · signature · date
   Reviewer (Senior Claims Manager) · approval · date
```

Fit with the SRS: sections 0–7 and 10 are draft-able by the System from case data and evidence (FR-038, FR-039); sections 8–9 are author-only (FR-041, BR-001); section 11 is the review workflow (FR-044–FR-048).

## 6. Type-Specific Sections [R]

| Type | Additional section(s) |
|---|---|
| I1 Live verification | Patient seen in bed (Y/N) · identity check result · clinical condition observed · bed/ward no. · photos |
| I2 Hospital verification | Hospital infrastructure (beds, OT, ICU, lab, pharmacy) · registration certificate · ICP / admission register / OT register / lab register extracts vs. claim · billing vs. hospital tariff |
| I3 Insured verification | Address and identity confirmation · occupation · family details · history of illness as narrated · statement |
| I4 Doctor verification | Doctor's registration no. · treatment confirmation · doctor's statement |
| I5 / I6 Pharmacy / lab | Bill / report numbers in register · dispensing / testing confirmed · stock or register evidence |
| I7 Past history / PED | Prior consultations found · dates vs. policy inception · relevant records |
| I8 Accident | MLC/FIR status · police station · circumstances · alcohol/intoxication remark (if in records) |
| I9 Death | Cause of death per records · death certificate / PM · circumstances |
| I10 Document authenticity | Document · anomaly type (alteration, mismatch, duplicate) · method of check |

## 7. Proposed Skeleton — Claim Assessment Note (outline) [R]

```
0. Header (claim ref, insurer, policy, claim type, stage A1–A3/A10, version, DRAFT marking)
1. Claim Summary (patient, hospital, dates, diagnosis, procedure, amount claimed)
2. Document Completeness (present / missing / waived, with reasons)
3. Medical Summary & Medical Opinion (A5 — Medical Reviewer's input)
4. Billing Summary (bill table, totals, arithmetic findings)
5. Policy Conditions Reviewed (clause · reference · determination · remarks)
6. Findings & Dispositions (confirmed / dismissed with reasons / needs clarification)
7. Investigation Reference (I-type reports, summary of established facts)
8. Open Information Requests
9. Assessor's Observations and Recommendation   ← human-written only
10. Sign-off (author, reviewer/approver, dates)
```

## 8. Impact on the Requirement Set

| Item | Impact | Action |
|---|---|---|
| OQ-19 | Public evidence that "investigation reports" = diagnostic reports | Keep assumption; ask Client to confirm |
| OQ-25 / OQ-27 | Up to 11 assessment/report categories (A1–A11) and 10 investigation types (I1–I10) may exist, not the two assumed (A-14) | Ask Client which they produce and want drafted; may be a scope change → would need a new PC entry |
| FR-038 | One "Investigation Report" may need to be several type-specific templates | Covered by configurable templates (FR-054) if the Client confirms |
| FR-008 / BR-008 | §2 hierarchy gives a candidate document-type list and checklist grouping | Use as starting configuration, subject to OQ-18 |
| PC-01 | Deficiency/query letters confirmed as normal practice | Supports PC-01 |
| C-02 / OQ-35 | 2024 Master Circular and 2025/2026 Fraud Monitoring Guidelines are relevant | Client compliance to confirm obligations; read primary texts |
| Cashless stages (A1–A3) | Tight cashless timelines reported in the 2024 circular | If cashless is in scope (OQ-08), NFR-006 targets become critical |

## 9. Questions to Add to the Workshop

1. Which of A1–A11 does the Client prepare today, and which should the System draft?
2. Which investigation types (I1–I10) are done in-house, and which by empanelled agencies? Do agency reports arrive in their own formats?
3. Can the Client share its current investigation-report and assessment-note templates, plus 5–10 redacted completed examples per type?
4. Does any insurer prescribe its own report format?
5. What is the Client's fraud-reporting obligation to insurers under the 2025 framework, and does it touch the investigation report?

## Sources

- [Health India TPA — Claim Intimation format (CI_Format.pdf)](https://www.healthindiatpa.com/Downloads/CI_Format.pdf)
- [Health India TPA — Checklist for Claim Submission](https://www.healthindiatpa.com/Downloads/ChecklistForClaimSubmission.pdf)
- [New India Assurance — Claim Form](https://newindia.co.in/assets/docs/know-more/health/Claim_Form.pdf)
- [OneAssure — Standardised claim form guide (Part A / Part B)](https://www.oneassure.in/insurance/health-insurance-guides/standardized-health-insurance-claim-form-guide)
- [Aditya Birla Health — Reimbursement claim checklist](https://adityabirlacapital.com/healthinsurance/assets/pdf/checklist-reimbursement-claim.pdf)
- [IISc — Claim submission checklist](https://www.IISc.ac.in/wp-content/uploads/2022/10/ClaimSubmissionCheckList.pdf)
- [IIT Kanpur — Annexure B document list](https://www.iitk.ac.in/dosa/data/Annexure-B-25-04-24.pdf)
- [Paramount TPA — Pre-authorisation request form](https://www.paramounttpa.com/Home/ClaimForms/Kotak/Pre-Authorisation_Request_Form.pdf)
- [Scribd — "Investigation Format" (unofficial upload; contents not readable)](https://www.scribd.com/document/549921821/Investigation-Format)
- [The Week — IRDAI master circular, May 2024](https://www.theweek.in/news/india/2024/05/30/irdai-issues-new-master-circular-to-make-health-insurance-claims-process-more-seamless.html)
- [Legistify — IRDAI Insurance Fraud Monitoring Framework Guidelines](https://legistify.com/learn/?p=27024)
- [CAG — Report No. 1 of 2022 on TPAs](https://cag.gov.in/webroot/uploads/download_audit_report/2022/Report%20No.%201%20of%202022_TPA_English_PDF-A-062ed04af719210.03574372.pdf)
