# Layer 3 reading guide

| Field | Value |
| --- | --- |
| Story | [MF-52](https://mayavan.atlassian.net/browse/MF-52) · capability `MF-L3-0103` |
| Revision | `MF-52-r1` · 2026-11-28 |
| Owner role | Layer 3 reviewer |
| Review status | Proposed |
| Approver | TBD |
| Sources | [Layer 3 v3.3](MayanForge_Layer3_Architecture_v3_3.html) (16 November 2026), [role and workflow index](role-workflow-index.md), [source baseline](../source-baseline.yaml) |

This guide is an index. It does not replace Layer 3 v3.3, and it does not approve that document. Normative meaning stays in the linked section.

Layer 3 v3.3 is a **proposed** durable execution design. The source says it is not a description of a running production system. No workflow in this guide has been executed in MayanForge, and nothing here is a deployment.

The ticket proposed `architecture/l3/README.md` and `architecture/l3/role-workflow-index.md`. These files are under `docs/architecture/layer3/` because the Layer 3 source already lives in this directory. The ticket paths were not created. That choice is recorded in the source baseline and is not an approval of the layout.

Layer 3 v3.3 names more than one UI version. The header says the v3.2/v3.3 reconciliation is with UI v6–v7. The footer says the proposal is reconciled with UI v7. Sections 01, 02, 06, 09, and 27 say UI v6. Section 27, ADR-015, says four UI v6 steps. The UI file in this checkout is UI v7, `mayanforge_UI_v7.html`. The source was not rewritten to v7. That conflict is discrepancy D3 in the source baseline. This guide does not resolve it.

`docs/decisions/` is absent. Layer 3 section 27 lists decisions inside the architecture HTML. Those entries are not the shared MF-48/MF-57 ADR index, and this guide does not assign them new status.

## Three planes

Section 03 describes three logical planes inside one proposed execution system, not a requirement to deploy a service per component. Section 05 names the components. Section 08 says one shared Harness hosts every role profile.

| Plane | What the source assigns | Where to read |
| --- | --- | --- |
| Control | Durable workflow scheduler, Event Router, admission adapter, approval waits, DAG and retry coordination | [03 · Deployment boundaries](MayanForge_Layer3_Architecture_v3_3.html#architecture), [07 · Orchestrator](MayanForge_Layer3_Architecture_v3_3.html#orchestrator) |
| Execution | One shared trusted Harness, role-configured sessions, isolated tool and build sandboxes | [08 · Harness](MayanForge_Layer3_Architecture_v3_3.html#harness), [09 · Role profiles](MayanForge_Layer3_Architecture_v3_3.html#roles) |
| Verification | Independent test runners, evaluation, evidence integrity, and quality-gate adjudication | [16 · Independent Verification](MayanForge_Layer3_Architecture_v3_3.html#verification) |

A role family is a Harness profile. It is not a required microservice. The fifteen families, the named UI agents, and the proposed workflow kinds are in the [role and workflow index](role-workflow-index.md).

## Find a component

Use this table first. Every row links the ownership section and a contract section. The topic section is additional.

Source gap: section 04 has no owner row for the Event Router, Execution admission, Stage-specific evaluation, the Sandbox Manager, or the Watchdog. Section 04 gives the quality verdict to the Independent Evaluation Engine, which section 10 keeps separate from stage evaluation. Those five rows still link section 04 so the missing row is visible, and they link sections 18 and 19 for the contract.

| Component | Ownership | Contract |
| --- | --- | --- |
| Event Router / Inbox | [04 · Ownership](MayanForge_Layer3_Architecture_v3_3.html#ownership) | [18 · Contracts](MayanForge_Layer3_Architecture_v3_3.html#contracts), [19 · Interface ownership](MayanForge_Layer3_Architecture_v3_3.html#api), [14 · Event Router](MayanForge_Layer3_Architecture_v3_3.html#events) |
| Workflow Orchestrator and DAG | [04 · Ownership](MayanForge_Layer3_Architecture_v3_3.html#ownership) | [18 · Contracts](MayanForge_Layer3_Architecture_v3_3.html#contracts), [19 · Interface ownership](MayanForge_Layer3_Architecture_v3_3.html#api), [07 · Orchestrator](MayanForge_Layer3_Architecture_v3_3.html#orchestrator) |
| Execution admission | [04 · Ownership](MayanForge_Layer3_Architecture_v3_3.html#ownership) | [18 · Contracts](MayanForge_Layer3_Architecture_v3_3.html#contracts), [19 · Interface ownership](MayanForge_Layer3_Architecture_v3_3.html#api). Layer 2's proposed admission section is [Layer 2 §13](../layer2/MayanForge_Layer2_Service_Architecture_v2_3.html#s13). |
| Harness Controller | [04 · Ownership](MayanForge_Layer3_Architecture_v3_3.html#ownership) | [18 · Contracts](MayanForge_Layer3_Architecture_v3_3.html#contracts), [19 · Interface ownership](MayanForge_Layer3_Architecture_v3_3.html#api), [08 · Harness lifecycle](MayanForge_Layer3_Architecture_v3_3.html#harness) |
| Role profiles and skills | [04 · Ownership](MayanForge_Layer3_Architecture_v3_3.html#ownership) | [18 · Contracts](MayanForge_Layer3_Architecture_v3_3.html#contracts), [19 · Interface ownership](MayanForge_Layer3_Architecture_v3_3.html#api), [09 · Role profiles](MayanForge_Layer3_Architecture_v3_3.html#roles), [11 · Skill registry](MayanForge_Layer3_Architecture_v3_3.html#skills) |
| Tool Gateway | [04 · Ownership](MayanForge_Layer3_Architecture_v3_3.html#ownership) | [18 · Contracts](MayanForge_Layer3_Architecture_v3_3.html#contracts), [19 · Interface ownership](MayanForge_Layer3_Architecture_v3_3.html#api), [13 · Tool Gateway](MayanForge_Layer3_Architecture_v3_3.html#tool) |
| Sandbox Manager | [04 · Ownership](MayanForge_Layer3_Architecture_v3_3.html#ownership) | [18 · Contracts](MayanForge_Layer3_Architecture_v3_3.html#contracts), [19 · Interface ownership](MayanForge_Layer3_Architecture_v3_3.html#api), [08 · Harness lifecycle](MayanForge_Layer3_Architecture_v3_3.html#harness) |
| Stage-specific evaluation | [04 · Ownership](MayanForge_Layer3_Architecture_v3_3.html#ownership) | [18 · Contracts](MayanForge_Layer3_Architecture_v3_3.html#contracts), [19 · Interface ownership](MayanForge_Layer3_Architecture_v3_3.html#api), [10 · Stage evaluation profiles](MayanForge_Layer3_Architecture_v3_3.html#stage-evaluation) |
| Independent Evaluation and test runners | [04 · Ownership](MayanForge_Layer3_Architecture_v3_3.html#ownership) | [18 · Contracts](MayanForge_Layer3_Architecture_v3_3.html#contracts), [19 · Interface ownership](MayanForge_Layer3_Architecture_v3_3.html#api), [16 · Independent Verification](MayanForge_Layer3_Architecture_v3_3.html#verification) |
| Evidence / Artifact Service | [04 · Ownership](MayanForge_Layer3_Architecture_v3_3.html#ownership) | [18 · Contracts](MayanForge_Layer3_Architecture_v3_3.html#contracts), [19 · Interface ownership](MayanForge_Layer3_Architecture_v3_3.html#api), [16 · Independent Verification](MayanForge_Layer3_Architecture_v3_3.html#verification) |
| Progress-Aware Watchdog | [04 · Ownership](MayanForge_Layer3_Architecture_v3_3.html#ownership) | [18 · Contracts](MayanForge_Layer3_Architecture_v3_3.html#contracts), [19 · Interface ownership](MayanForge_Layer3_Architecture_v3_3.html#api), [15 · Watchdog](MayanForge_Layer3_Architecture_v3_3.html#watchdog) |
| Release approval | [04 · Ownership](MayanForge_Layer3_Architecture_v3_3.html#ownership) | [18 · Contracts](MayanForge_Layer3_Architecture_v3_3.html#contracts), [19 · Interface ownership](MayanForge_Layer3_Architecture_v3_3.html#api), [17 · Approval and release](MayanForge_Layer3_Architecture_v3_3.html#release). The business approval record stays in [Layer 2 §14](../layer2/MayanForge_Layer2_Service_Architecture_v2_3.html#s14). |

Business records, approvals, and admission remain Layer 2 concerns. Workflow progression, tool permission, and independent evidence remain Layer 3 concerns. Read [Layer 2 §05](../layer2/MayanForge_Layer2_Service_Architecture_v2_3.html#s5), [Layer 2 §09](../layer2/MayanForge_Layer2_Service_Architecture_v2_3.html#s9), and [Layer 2 §25](../layer2/MayanForge_Layer2_Service_Architecture_v2_3.html#s25). The public HTTP catalog in [Layer 2 §12](../layer2/MayanForge_Layer2_Service_Architecture_v2_3.html#s12) is a proposed catalog.

## Stage evaluation is not independent verification

Section 10 says one shared Harness runs stage-specific evaluation profiles. Those profiles assess the output of a stage. Section 10 also says the Watchdog monitors progress and cannot approve artifacts, mutate code, bypass policy, or override a gate. Only the Independent Evaluation Engine issues release-quality verdicts.

Section 08 says a stage-evaluation PASS on a Build task moves that task to review. It does not merge the task.

Section 16 says Verification plans and runs tests on the exact pinned candidate and issues evidence-backed gates. Passing Build tests does not substitute for independent Verification. A verification sign-off does not carry over to a new candidate digest. Section 17 separates that sign-off from release approval.

The verdict words in section 10 are proposed: PASS, FAIL, INCONCLUSIVE, and BLOCKED. Missing evidence is INCONCLUSIVE. This guide does not treat any of those words as a result from a MayanForge run.

## A quality claim needs independent evidence

Section 08 says artifact validation does not self-certify quality. Section 16 says the verification environment has no access to Build agents or their claims, and that gate results are PASS, FAIL, or INCONCLUSIVE rather than a manufactured pass. A quality claim in this design is not established by the agent that produced the output.

## Proposed, not executed

Every workflow kind, state name, and worked example is illustrative until an implementation exists. The catalog and the example walkthrough are in the [role and workflow index](role-workflow-index.md) and in [24 · Worked example](MayanForge_Layer3_Architecture_v3_3.html#scenario). [Section 01](MayanForge_Layer3_Architecture_v3_3.html#executive) says “Normative” means a proposed MayanForge design rule. [Section 26](MayanForge_Layer3_Architecture_v3_3.html#roadmap) names OpenAPI/JSON schemas as roadmap slice 0, which is still an exit gate. [Section 18](MayanForge_Layer3_Architecture_v3_3.html#contracts) lists command and event fields. That list is not evidence of a run.

Blueprint v1.2 is a design proposal. Its milestone sequence is [M0–M10](../../governance/MayanForge_Incremental_Implementation_Blueprint_v1_2.html#milestones), its contract freeze is [Contracts](../../governance/MayanForge_Incremental_Implementation_Blueprint_v1_2.html#contracts), and its release gates are [Release gates](../../governance/MayanForge_Incremental_Implementation_Blueprint_v1_2.html#quality). Those gates are not evidence that a gate has been passed.

## Every Layer 3 section

| Section | Title | Read it for |
| --- | --- | --- |
| [01](MayanForge_Layer3_Architecture_v3_3.html#executive) | Executive summary and reading guide | Design status, terminology, and how the source says to read itself |
| [02](MayanForge_Layer3_Architecture_v3_3.html#source) | Source reconciliation and scope | What v3.3 says it retains and what it changes |
| [03](MayanForge_Layer3_Architecture_v3_3.html#architecture) | Three-layer architecture and deployment boundaries | Control, execution, and verification planes |
| [04](MayanForge_Layer3_Architecture_v3_3.html#ownership) | Authority, state ownership and trust boundaries | Which layer owns which state |
| [05](MayanForge_Layer3_Architecture_v3_3.html#planes) | Detailed component map | Orchestrator, Harness, gateway, sandbox, evaluation, evidence, Watchdog |
| [06](MayanForge_Layer3_Architecture_v3_3.html#sdlc) | Mapping UI v6 to durable workflows | Proposed stage-to-workflow map |
| [07](MayanForge_Layer3_Architecture_v3_3.html#orchestrator) | Durable Orchestrator and DAG engine | Proposed workflow progression |
| [08](MayanForge_Layer3_Architecture_v3_3.html#harness) | Agent Harness lifecycle | Shared supervisor and attempt pins |
| [09](MayanForge_Layer3_Architecture_v3_3.html#roles) | 15 agent roles and Harness profiles | Logical profiles, not permanent services |
| [10](MayanForge_Layer3_Architecture_v3_3.html#stage-evaluation) | Stage-specific Harness evaluation | Stage profiles versus release-quality verdicts |
| [11](MayanForge_Layer3_Architecture_v3_3.html#skills) | Skill registry and supply-chain trust | Proposed skill lock |
| [12](MayanForge_Layer3_Architecture_v3_3.html#context) | Context engineering and session continuity | Proposed context slices |
| [13](MayanForge_Layer3_Architecture_v3_3.html#tool) | Tool Gateway, policy, credentials and isolation | Proposed tool authorization |
| [14](MayanForge_Layer3_Architecture_v3_3.html#events) | Event Router, signals and triggers | Proposed event intake |
| [15](MayanForge_Layer3_Architecture_v3_3.html#watchdog) | Progress-Aware Watchdog | Observation and recommendation, not approval |
| [16](MayanForge_Layer3_Architecture_v3_3.html#verification) | Independent Verification | Evidence, human gates, and defects |
| [17](MayanForge_Layer3_Architecture_v3_3.html#release) | Approval, release and non-MVP deployment | Sign-off versus release approval |
| [18](MayanForge_Layer3_Architecture_v3_3.html#contracts) | Normative cross-layer execution contracts | Proposed command and event shapes |
| [19](MayanForge_Layer3_Architecture_v3_3.html#api) | Layer 2 ↔ Layer 3 integration APIs and events | Proposed interface ownership |
| [20](MayanForge_Layer3_Architecture_v3_3.html#storage) | Data architecture and SQL starting point | Illustrative storage split |
| [21](MayanForge_Layer3_Architecture_v3_3.html#failure) | Failure recovery and correctness tests | Proposed failure behavior |
| [22](MayanForge_Layer3_Architecture_v3_3.html#observability) | Observability, audit, SLOs and cost | Proposed signals |
| [23](MayanForge_Layer3_Architecture_v3_3.html#stack) | Java-first technology selection | Candidates, not a proven spike |
| [24](MayanForge_Layer3_Architecture_v3_3.html#scenario) | Worked example: MF-001 | An example walkthrough, not a completed project |
| [25](MayanForge_Layer3_Architecture_v3_3.html#feedback) | Continuous improvement | Human-governed publication |
| [26](MayanForge_Layer3_Architecture_v3_3.html#roadmap) | Implementation roadmap and exit gates | Proposed slices and exit tests |
| [27](MayanForge_Layer3_Architecture_v3_3.html#adr) | Architecture decisions and unresolved questions | Decisions the source still leaves open |
| [28](MayanForge_Layer3_Architecture_v3_3.html#references) | Reference links and verification status | External references, not MayanForge validation |

## Acceptance checks

Link and text check for MF-52-r1. Each mechanical row records that check only. Review status stays **Proposed**. An independent Layer 3 reviewer has not signed off. That walkthrough is **Not run**.

| Criterion | Expected | Result |
| --- | --- | --- |
| A new reader can find the contract and ownership section for each execution component | Every component row links §04 (`#ownership`) and a contract section (§18 `#contracts` and/or §19 `#api`). The guide records that §04 has no owner row for the Event Router, Execution admission, Stage-specific evaluation, the Sandbox Manager, or the Watchdog. | Passed for that ownership-and-contract check on 2026-11-28. `python3 scripts/check_mf52_layer3_index.py` exited 0. |
| A role family is a Harness profile, not a required microservice | The role index says so for each family, matching section 09 | Passed for the text check on 2026-11-28. The same command exited 0. |
| A quality claim requires independent evidence | This guide and section 16 say Build output does not certify itself | Passed for the text check on 2026-11-28. The same command exited 0. |
| A workflow example is marked illustrative until implemented | The role index marks every workflow kind as proposed and unexecuted | Passed for the text check on 2026-11-28. The same command exited 0. |
| The indexed revision is explicit | This header states `MF-52-r1` and Layer 3 v3.3 | Passed for the text check on 2026-11-28. The same command exited 0. |
| Layer 3 reviewer walkthrough | A reviewer confirms the links, versions, and independent-verification wording | Not run. |
