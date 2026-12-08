# tpa-claims-investigation-ai

Requirements, solution design and wireframes for an AI-assisted, human-in-the-loop health insurance claims investigation and assessment system (Indian TPA).

## Status

| Phase | State |
|---|---|
| Initiation, requirements, specifications (BRD/SRS v1.1) | Done; not yet signed off by the client |
| Solution design: Step 1 journey, Step 2 modules & screens, Step 3 wireframes | Agreed with the project owner |
| Step 4 HLD | Started; paused |
| Step 5 LLD, build | Not started |

There is no application code yet.

## Core principle

The AI prepares, checks, searches and drafts. People confirm every finding, write the observations and conclusions, and make every decision. The system never approves, rejects or repudiates a claim (BR-001).

## Layout

```
docs/
  01-initiation/       objective, stakeholders, roles
  02-requirements/     as-is / to-be workflows, business rules, inputs & outputs,
                       integrations, analysis, open questions
  03-specifications/   BRD, SRS, use cases, acceptance criteria, traceability matrix
  04-review/           requirements review report, decision log
  05-design/           workshop log, modules & screens, wireframes.html, AI usage map
research/              survey of investigation report structures
templates/             Investigation Report template (.docx)
client-inputs/         information request, SME study guide, config templates, validator
```

## Where to start

1. `docs/01-initiation/objective.md`
2. `docs/03-specifications/BRD.md`, then `SRS.md`
3. `docs/04-review/decision_log.md`
4. `docs/05-design/design_workshop_log.md`
5. Open `docs/05-design/wireframes.html` in a browser and use the "Acting as" role switch.

To check the config templates: `python client-inputs/validate_config.py` (standard library only).

## Data

All examples and wireframe data are fictitious. Never commit real claim documents or personal data. The `client-data/` folder is ignored for that reason.
