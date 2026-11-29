# Layer 3 role and workflow index

| Field | Value |
| --- | --- |
| Story | [MF-52](https://mayavan.atlassian.net/browse/MF-52) · capability `MF-L3-0103` |
| Revision | `MF-52-r1` · 2026-11-28 |
| Owner role | Layer 3 reviewer |
| Review status | Proposed |
| Approver | TBD |
| Sources | [Layer 3 v3.3 §09](MayanForge_Layer3_Architecture_v3_3.html#roles), [§06](MayanForge_Layer3_Architecture_v3_3.html#sdlc), [§18](MayanForge_Layer3_Architecture_v3_3.html#contracts), [reading guide](README.md) |

This index lists the role profiles and workflow kinds named in Layer 3 v3.3. It does not approve them, and it does not record a MayanForge run. Section 09 says the fifteen logical role profiles are instantiated on demand, not as fifteen permanent services. One shared Harness hosts them. A profile configures task kinds, skills, model policy, tool scope, context limits, sandbox image, evaluation contract, and cost ceiling. A profile does not itself grant credentials.

The names below are the source's labels. Layer 3 v3.3 names more than one UI version. The header says the v3.2/v3.3 reconciliation is with UI v6–v7. The footer says the proposal is reconciled with UI v7. Sections 01, 02, 06, 09, and 27 say UI v6. Section 27, ADR-015, says four UI v6 steps. The UI file in this checkout is UI v7, `mayanforge_UI_v7.html`. The source was not rewritten to v7. That conflict remains discrepancy D3.

## Role families

Each row is a Harness profile, not a required microservice.

| Role family | What section 09 assigns | Illustrative skill domains in the source |
| --- | --- | --- |
| Requirements & Product | FR/NFR and acceptance criteria | Discovery, specification, traceability |
| Software Architecture | ADRs, boundaries, and tradeoffs | Distributed systems, security, data design |
| Backend Engineering | Services, messaging, and persistence | Java, APIs, Kafka, transactions |
| Frontend & UX | UI, accessibility, and client contracts | React, accessibility, state |
| Mobile & Client | Native clients | Platform SDK, offline sync |
| Data Engineering | Pipelines and schemas | Streaming, ETL, quality |
| Analytics & BI | Metrics and dashboards | Modeling, reporting |
| Data Science & ML | Model and data work | Evaluation, features |
| AI & Agent Engineering | RAG, prompts, and agents | Retrieval, evaluation, LLM integration |
| QA & Test Engineering | Test cases and fixtures | Contract, E2E, regression |
| Security & Compliance | Threat analysis and scanning | SAST, IAM, privacy |
| DevOps & Platform | Build and deployment automation | CI, containers, IaC |
| SRE & Operations | Reliability and incidents | SLOs, observability |
| Documentation & DevEx | Docs and onboarding | API docs, tutorials |
| Integration & Specialized | CRM, n8n, and external adapters | API integration, workflow automation |

## Named UI agents

Section 09 says each named UI agent is a role profile inside one of those families, not a new family. The stage and task kinds are proposed labels from that section.

| UI agent name | Role family | Proposed stage or task kind |
| --- | --- | --- |
| Intake Analyst, Requirements Agent | Requirements & Product | `INTAKE_ANALYZE`; `REQUIREMENTS_DRAFT` |
| Architecture Agent | Software Architecture | `ARCHITECTURE_PROPOSALS`; `SYSTEM_DESIGN_GENERATE`; `CHANGE_IMPACT_ANALYZE` |
| Implementation Planning Agent | Software Architecture | `BUILD_PLAN`. The source says this profile cannot dispatch. |
| Backend / Frontend / AI-ML Engineer Agents | Backend Engineering · Frontend & UX · AI & Agent Engineering | Build tasks on task branches |
| Integration Engineer Agent | DevOps & Platform, with Integration & Specialized skills | Merge-conflict resolution and CI configuration. The source says this profile has no release authority. |
| Verification Planning Agent, QA Agent | QA & Test Engineering | `VERIFICATION_PLAN` |
| Release Assistant | DevOps & Platform | `RELEASE_NOTES`. The source says this profile never approves. |
| Stage assistants (Ask / Request changes) | Family of the stage | `STAGE_ASSISTANT_QUERY` or `STAGE_REVISION` |

The Independent Evaluation Engine is not in this table. Section 09 says it is a deterministic verification-plane component with its own identity. It is not a role profile, it is not driven by an agent loop, and the Harness cannot instantiate it.

## Workflow kinds

Section 18 lists these `workflow_kind` values. They are proposed contract labels. No MayanForge execution of any kind below is claimed. Section 24's MF-001 walkthrough is an example in the same sense: illustrative until implemented.

| Group in section 18 | Proposed workflow kind | What the source uses it for |
| --- | --- | --- |
| generation | `INTAKE_ANALYZE` | Intake manifest |
| generation | `REQUIREMENTS_DRAFT` | REQ/NFR and acceptance-criteria drafts |
| generation | `ARCHITECTURE_PROPOSALS` | Architecture options |
| generation | `SYSTEM_DESIGN_GENERATE` | Design for a selected proposal |
| generation | `BUILD_PLAN` | Work packages and task DAG |
| generation | `VERIFICATION_PLAN` | Coverage plan and proposed thresholds |
| generation | `CHANGE_IMPACT_ANALYZE` | Change impact |
| generation | `RELEASE_NOTES` | Release-note and handoff drafts |
| execution | `BUILD_EXECUTE` | Build execution |
| execution | `BUILD_REPAIR` | Human-triggered repair |
| execution | `VERIFICATION_RUN` | Independent verification run |
| assistant | `STAGE_ASSISTANT_QUERY` | Read-only stage assistant |
| assistant | `STAGE_REVISION` | Stage revision assistant |

Section 06 maps the six visible stages to human gates. Those gates are proposed. Examples from that section include intake scope approval, a requirements baseline, a combined architecture and system-design approval, human review of every Build task output before merge, verification sign-off of one candidate digest, and a separate release approval. Section 07's workflow states, including `RECEIVED`, `ADMITTED`, `RUNNING`, `CANDIDATE_FROZEN`, `WAITING_SIGNOFF`, `REPAIR_REQUIRED`, `FAILED`, and `CANCELLED`, are proposed state names, not observed states.

## Acceptance checks

The mechanical checks for this index are the same run as the [reading guide](README.md). Review status stays **Proposed**. The Layer 3 reviewer walkthrough is **Not run**.
