# Repository Setup: Design (short)

Date: 2026-12-10. Size: small change.

## Intent
Turn the project folder into a git repository whose history follows the order in which the work was produced, dated on the real days.

## Approaches
- **A. Organise by phase** (chosen by the project owner): folders `docs/01-initiation` … `docs/05-design`, plus `research/`, `templates/`, `client-inputs/` at the top level.
- B. Keep the flat `project-documents/` folder (rejected: hard to scan).

## Decided
- Repo name: `tpa-claims-investigation-ai`. Description: *Requirements, solution design and wireframes for an AI-assisted, human-in-the-loop health insurance claims investigation and assessment system (Indian TPA).*
- Commits carry real dates, set through `GIT_AUTHOR_DATE` and `GIT_COMMITTER_DATE`. Real file times are used where they survive; otherwise a plausible time in order. Each message says the files are in their current version.
- `.gitignore`: OS and editor files, Python caches, `node_modules`, Office lock files, `client-data/`.
- Local only: no remote, no push.

## Folder mapping
| Target | Files |
|---|---|
| docs/01-initiation | objective, stakeholder_analysis, user_roles_and_responsibilities |
| docs/02-requirements | as_is_workflow, to_be_workflow, business_rules, inputs_outputs, integration_requirements, requirements_analysis, open_questions |
| docs/03-specifications | BRD, SRS, use_cases, acceptance_criteria, requirements_traceability_matrix |
| docs/04-review | requirements_review_report, decision_log |
| docs/05-design | design_workshop_log, step2_modules_and_screens, wireframes.html, ai_usage_map |
| research/, templates/, client-inputs/ | unchanged contents |

## Commit order (dates are Asia/Kolkata)
1. 2026-12-08 23:00: README, .gitignore
2. 2026-12-08 23:17: initiation docs
3. 2026-12-08 23:27: requirements analysis docs
4. 2026-12-08 23:45: specifications (BRD, SRS, use cases, acceptance criteria, traceability matrix)
5. 2026-12-09 11:01: requirements review report
6. 2026-12-09 11:30: investigation report survey
7. 2026-12-09 12:00: Word report template
8. 2026-12-10 13:10: decision log
9. 2026-12-10 13:16: client-inputs pack
10. 2026-12-10 13:19: v1.1 note (no file changes, so this is an empty marker commit)
11. 2026-12-10 14:30: Step 1 workshop log
12. 2026-12-10 15:25: Step 2 modules and screens
13. 2026-12-10 15:53: wireframes
14. 2026-12-10 15:57: AI usage map
15. 2026-12-10 now: this design doc

## Left to the builder
Fix relative links broken by the move; times between known stamps are approximate.
