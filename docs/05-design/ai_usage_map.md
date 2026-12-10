# Where AI and Agentic RAG Are Used

Date: 2026-12-10. Status: **agreed 2026-12-10**, input to the Step 4 HLD.

"Agentic RAG" here means the AI plans its own steps: it searches the case documents and policy wording more than once, compares what it finds, and cites the pages. "Other AI" means a single fixed task (reading, extracting, or writing from material already given to it).

| # | Functionality | Screens | Type | Searches | Person's control |
|---|---|---|---|---|---|
| F1 | Policy-condition and cross-document checks | runs after S06; shown on S12 | Agentic RAG | Case documents, policy wording, clause categories, date conditions | Accept / correct / reject each finding |
| F2 | Ask the case | S13 (inside S12, S17–19) | Agentic RAG | This case's documents and its policy only | An answer becomes a finding only if the user adds it |
| F3 | Suggest verification points | S17 | Agentic RAG | Referral findings, case documents, investigation-type checklist | Add or remove points |
| F4 | Map field evidence and find contradictions | S18, S19 | Agentic RAG | New evidence against claim documents | Accept / re-map / enter manually |
| F5 | Read scans, check tags, extract fields | S06, S08, S09 (S20 uploads) | Other AI | none | Confirm or correct flags |
| F6 | Draft request letter | S10 | Other AI | none (gap list) | Edit before sending |
| F7 | Claim summary | S07, S12 | Other AI | none (extracted data) | Accept / correct |
| F8 | Draft and section regeneration: Investigation Report, Assessment Note | S21 | Other AI | none: confirmed findings only (DD-13) | Edit; human-only sections |

No AI: S01–S04, S05 case form, S11, S14–S16, S22–S27.

Limits for every AI function: no claim approval or rejection (BR-001); a statement without a source is not shown as fact; one case's search never reaches another case's documents.

Why drafting is not agentic: letting it search freely could put unconfirmed material into a report, which DD-13 rules out.
