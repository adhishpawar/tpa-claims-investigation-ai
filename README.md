# tpa-claims-investigation-ai

**AI-assisted, human-in-the-loop claims investigation and assessment for an Indian health-insurance TPA.**
Requirements, solution design and clickable wireframes. There is no application code yet.

> **Core principle:** the AI prepares, checks, searches and drafts. People confirm every finding, write the observations and conclusions, and make every decision. The system never approves, rejects or repudiates a claim (BR-001).

---

## Where the project stands

```mermaid
flowchart LR
  A["Requirements<br/>BRD / SRS v1.1"]:::done --> B["Step 1<br/>User journey"]:::done --> C["Step 2<br/>Modules and screens"]:::done --> D["Step 3<br/>Wireframes"]:::done --> E["Step 4<br/>HLD v0.1<br/>awaiting review"]:::now --> F["Step 5<br/>LLD"]:::todo --> G["Build"]:::todo
  classDef done fill:#dcfce7,stroke:#16a34a,color:#14532d
  classDef now fill:#fef3c7,stroke:#f59e0b,color:#78350f
  classDef todo fill:#f3f4f6,stroke:#9ca3af,color:#374151
```

| Phase | State |
|---|---|
| Initiation, requirements, specifications (BRD/SRS v1.1) | Done; not yet signed off by the client |
| Steps 1 to 3: journey, modules and screens, wireframes | Agreed with the project owner |
| Step 4: HLD | Draft v0.1 written; decisions HD-01 to HD-08 recorded |
| Step 5: LLD, then build | Not started |

---

## High-level design

![High-level design: users, web UI, backend, AI service and stores](docs/05-design/images/hld_overview.svg)

Full text: [`docs/05-design/hld.md`](docs/05-design/hld.md). No products or frameworks are chosen yet.

## One case, start to end

```mermaid
flowchart LR
  N["Create case<br/>and upload"] --> P["AI prepares<br/>read, extract, index"] --> DC["Document check<br/>flags, letter, waivers"] --> AS["Assessment<br/>policy checks, ask the case"] --> RF["Referral<br/>CA recommends, SCM decides"] --> INV["Field investigation<br/>plan, evidence, mapping"] --> RP["Report draft<br/>and review"] --> CL["Export<br/>and close"]
  classDef human fill:#f3f4f6,stroke:#9ca3af,color:#374151
  classDef rag fill:#f3e8ff,stroke:#8b5cf6,color:#4c1d95
  classDef oai fill:#e0f2fe,stroke:#38bdf8,color:#0c4a6e
  class N,RF,CL human
  class P,DC,RP oai
  class AS,INV rag
```

Grey: people only. Blue: single-step AI. Purple: **Agentic RAG**, where an agent plans several searches over the case and the policy wording, then cites the pages it used.

Open [`docs/05-design/case_lifecycle_ai_flow.html`](docs/05-design/case_lifecycle_ai_flow.html) in a browser for the full walkthrough: five roles across twelve stages, with the AI steps and a sample agent loop.

## Where AI is used

| | Function | Kind | A person then |
|---|---|---|---|
| F1 | Policy and cross-document checks | Agentic RAG | accepts, corrects or rejects each finding |
| F2 | Ask the case | Agentic RAG | adds the answer as a finding if wanted |
| F3 | Suggest verification points | Agentic RAG | adds or removes points |
| F4 | Map field evidence, find contradictions | Agentic RAG | accepts, re-maps or enters manually |
| F5 | Read scans, check tags, extract fields | Other AI | confirms or corrects flags |
| F6 | Draft request-for-information letter | Other AI | edits before sending |
| F7 | Claim summary | Other AI | accepts or corrects |
| F8 | Draft report and Assessment Note | Other AI, confirmed findings only | edits; some sections are human-only |

Details: [`docs/05-design/ai_usage_map.md`](docs/05-design/ai_usage_map.md).

---

## Repository layout

```
docs/
  01-initiation/       objective, stakeholders, roles
  02-requirements/     as-is / to-be workflows, business rules, inputs and outputs,
                       integrations, analysis, open questions
  03-specifications/   BRD, SRS, use cases, acceptance criteria, traceability matrix
  04-review/           requirements review report, decision log
  05-design/           workshop log, HLD, modules and screens, wireframes.html,
                       AI usage map, case lifecycle flow, images/
research/              survey of investigation report structures
templates/             Investigation Report template (.docx)
client-inputs/         information request, SME study guide, config templates, validator
```

## Where to start

1. [`docs/01-initiation/objective.md`](docs/01-initiation/objective.md)
2. [`docs/03-specifications/BRD.md`](docs/03-specifications/BRD.md), then [`SRS.md`](docs/03-specifications/SRS.md)
3. [`docs/04-review/decision_log.md`](docs/04-review/decision_log.md)
4. [`docs/05-design/design_workshop_log.md`](docs/05-design/design_workshop_log.md): every design decision, in order
5. [`docs/05-design/hld.md`](docs/05-design/hld.md)
6. Open `docs/05-design/wireframes.html` in a browser and use the "Acting as" role switch.

To check the config templates: `python client-inputs/validate_config.py` (standard library only).

## Data

All examples and wireframe data are fictitious. Never commit real claim documents or personal data. The `client-data/` folder is ignored for that reason.
