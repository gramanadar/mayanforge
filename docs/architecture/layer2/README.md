# Layer 2 reading guide

| Field | Value |
| --- | --- |
| Story | [MF-44](https://mayavan.atlassian.net/browse/MF-44) · capability `MF-L2-0037` |
| Revision | `MF-44-r1` · 2026-11-19 |
| Owner role | Layer 2 reviewer |
| Review status | Proposed |
| Approver | TBD |
| Sources | [Layer 2 v2.3](MayanForge_Layer2_Service_Architecture_v2_3.html), [source baseline](../source-baseline.yaml) |

This guide is an index. It does not replace Layer 2 v2.3, and it does not approve that document. Normative meaning stays in the linked section.

Layer 2 is a **proposed** Java 21 / Spring Boot modular monolith. It is not a running deployment. The paths, SQL, and HTTP examples in the source are illustrative. None of them are deployed endpoints.

The ticket proposed `architecture/l2/README.md`. This file is at `docs/architecture/layer2/README.md` because the Layer 2 source already lives in this directory. The ticket path was not created. That choice is recorded in the source baseline and is not an approval of the layout.

## Who owns what

| Concern | Authority | Where to read |
| --- | --- | --- |
| What the screen shows | Layer 1 displays a projection. It does not establish business or execution state. | [Three-layer architecture](MayanForge_Layer2_Service_Architecture_v2_3.html#s3) |
| Business records, versioned drafts, approvals, admission, projections, and audit | Layer 2 | [Scope](MayanForge_Layer2_Service_Architecture_v2_3.html#s2), [ownership](MayanForge_Layer2_Service_Architecture_v2_3.html#s5) |
| Workflow progression, agent execution, tool permission, and independent evidence | Layer 3 | [Build](MayanForge_Layer2_Service_Architecture_v2_3.html#s9), [contract alignment](MayanForge_Layer2_Service_Architecture_v2_3.html#s25) |

A business approval is a Layer 2 decision bound to an immutable subject digest. The waiting workflow for that decision lives in Layer 3. A Layer 2 approval does not grant tool rights. Read [Approval protocol](MayanForge_Layer2_Service_Architecture_v2_3.html#s14).

## Find a responsibility

Use this table first. The section title in the source is the authority. This guide only points at it.

| Need | Authoritative section |
| --- | --- |
| Modules and the one-process Spring Boot shape | [04 · Spring Boot modular-monolith design](MayanForge_Layer2_Service_Architecture_v2_3.html#s4) |
| Which module owns which record, and what it must never own | [31 · API ownership matrix](MayanForge_Layer2_Service_Architecture_v2_3.html#s31) |
| Proposed HTTP catalog | [12 · Public REST API design](MayanForge_Layer2_Service_Architecture_v2_3.html#s12) |
| Admission command sent to Layer 3 | [13 · Execution admission](MayanForge_Layer2_Service_Architecture_v2_3.html#s13) |
| Layer 2 versus Layer 3 contract split | [25 · Contract alignment](MayanForge_Layer2_Service_Architecture_v2_3.html#s25) |
| Worked request and error examples | [29 · API contracts, errors and examples](MayanForge_Layer2_Service_Architecture_v2_3.html#s29) |
| System of record for each aggregate | [05 · Ownership and consistency](MayanForge_Layer2_Service_Architecture_v2_3.html#s5) |
| Six stages and the business gate on each | [06 · Project and SDLC domain model](MayanForge_Layer2_Service_Architecture_v2_3.html#s6) |
| Illustrative relational schema | [16 · Relational schema](MayanForge_Layer2_Service_Architecture_v2_3.html#s16) and [30 · Data model extensions](MayanForge_Layer2_Service_Architecture_v2_3.html#s30) |
| Trust boundaries | [03 · Three-layer architecture](MayanForge_Layer2_Service_Architecture_v2_3.html#s3) |
| Identity, sessions, and tenant checks | [18 · Identity and tenant isolation](MayanForge_Layer2_Service_Architecture_v2_3.html#s18) and [27 · Authentication and session architecture](MayanForge_Layer2_Service_Architecture_v2_3.html#s27) |
| Membership and roles | [28 · Organization, membership, RBAC/ABAC](MayanForge_Layer2_Service_Architecture_v2_3.html#s28) |
| Failure behavior | [20 · Failure handling and correctness matrix](MayanForge_Layer2_Service_Architecture_v2_3.html#s20) |
| Human approval gates | [14 · Approval protocol](MayanForge_Layer2_Service_Architecture_v2_3.html#s14) |
| Milestone exit gates | [23 · Implementation roadmap](MayanForge_Layer2_Service_Architecture_v2_3.html#s23) and [31 · Acceptance gates](MayanForge_Layer2_Service_Architecture_v2_3.html#s31) |

## Every Layer 2 section

| Section | Title | Read it for |
| --- | --- | --- |
| [s1](MayanForge_Layer2_Service_Architecture_v2_3.html#s1) | 01 · Executive summary and reading guide | Design status and how the source says to read itself |
| [s2](MayanForge_Layer2_Service_Architecture_v2_3.html#s2) | 02 · Scope, invariants and non-goals | What Layer 2 owns and what it does not own |
| [s3](MayanForge_Layer2_Service_Architecture_v2_3.html#s3) | 03 · Three-layer architecture and trust boundaries | Layer 1, Layer 2, and Layer 3 boundaries |
| [s4](MayanForge_Layer2_Service_Architecture_v2_3.html#s4) | 04 · Spring Boot modular-monolith design | Proposed modules inside one Java 21 process |
| [s5](MayanForge_Layer2_Service_Architecture_v2_3.html#s5) | 05 · Ownership, consistency and aggregate boundaries | System of record for each kind of state |
| [s6](MayanForge_Layer2_Service_Architecture_v2_3.html#s6) | 06 · Project and SDLC domain model | Six stages and the gate required to advance |
| [s7](MayanForge_Layer2_Service_Architecture_v2_3.html#s7) | 07 · Requirements and traceability services | Requirement revisions and coverage |
| [s8](MayanForge_Layer2_Service_Architecture_v2_3.html#s8) | 08 · Architecture and System Design service | Proposals, selection, and baseline approval |
| [s9](MayanForge_Layer2_Service_Architecture_v2_3.html#s9) | 09 · Build service | Plan approval in Layer 2; scheduling in Layer 3 |
| [s10](MayanForge_Layer2_Service_Architecture_v2_3.html#s10) | 10 · Verification service | Human gates and displayed evidence |
| [s11](MayanForge_Layer2_Service_Architecture_v2_3.html#s11) | 11 · Agent, role and skill catalog APIs | Catalog display; Layer 3 resolves the skill lock |
| [s12](MayanForge_Layer2_Service_Architecture_v2_3.html#s12) | 12 · Public REST API design | Proposed endpoint catalog |
| [s13](MayanForge_Layer2_Service_Architecture_v2_3.html#s13) | 13 · Execution admission and Layer 3 command protocol | Proposed admission command |
| [s14](MayanForge_Layer2_Service_Architecture_v2_3.html#s14) | 14 · Approval protocol and human gates | Layer 2 decision bound to a digest |
| [s15](MayanForge_Layer2_Service_Architecture_v2_3.html#s15) | 15 · Event Router, inbox/outbox and projections | How Layer 2 stores and displays Layer 3 facts |
| [s16](MayanForge_Layer2_Service_Architecture_v2_3.html#s16) | 16 · Relational schema and constraints | Illustrative tables |
| [s17](MayanForge_Layer2_Service_Architecture_v2_3.html#s17) | 17 · Artifact and evidence access | Metadata and download grants |
| [s18](MayanForge_Layer2_Service_Architecture_v2_3.html#s18) | 18 · Identity, authorization and tenant isolation | Membership checks |
| [s19](MayanForge_Layer2_Service_Architecture_v2_3.html#s19) | 19 · Budgets, quotas and cost accounting | Reservation in Layer 2; live caps in Layer 3 |
| [s20](MayanForge_Layer2_Service_Architecture_v2_3.html#s20) | 20 · Failure handling and correctness matrix | Expected behavior when a step fails |
| [s21](MayanForge_Layer2_Service_Architecture_v2_3.html#s21) | 21 · Observability, audit and operational SLOs | Traces, audit, and suggested targets |
| [s22](MayanForge_Layer2_Service_Architecture_v2_3.html#s22) | 22 · Deployment, technology and operational boundaries | Proposed runtime, still not a deployment |
| [s23](MayanForge_Layer2_Service_Architecture_v2_3.html#s23) | 23 · Implementation roadmap and objective exit gates | Proposed build order and exit tests |
| [s24](MayanForge_Layer2_Service_Architecture_v2_3.html#s24) | 24 · Worked example: MF-001 | An example walkthrough, not a completed project |
| [s25](MayanForge_Layer2_Service_Architecture_v2_3.html#s25) | 25 · Layer 2 ↔ Layer 3 contract alignment | Which side owns each contract |
| [s26](MayanForge_Layer2_Service_Architecture_v2_3.html#s26) | 26 · Architecture decisions, open questions and traceability | Decisions the source still leaves open |
| [s27](MayanForge_Layer2_Service_Architecture_v2_3.html#s27) | 27 · Identity, authentication and session architecture | Proposed OIDC and BFF session |
| [s28](MayanForge_Layer2_Service_Architecture_v2_3.html#s28) | 28 · Organization, membership, RBAC/ABAC | Proposed roles and membership |
| [s29](MayanForge_Layer2_Service_Architecture_v2_3.html#s29) | 29 · API contracts, errors and end-to-end examples | Proposed request examples |
| [s30](MayanForge_Layer2_Service_Architecture_v2_3.html#s30) | 30 · Data model extensions and transactional consistency | Illustrative DDL |
| [s31](MayanForge_Layer2_Service_Architecture_v2_3.html#s31) | 31 · API ownership matrix, delivery plan and acceptance gates | Module ownership and proposed exit gates |

## Proposed, not deployed

Every HTTP path in sections 12, 13, and 29 is a **proposed** contract. Section 12 says the paths are illustrative and must be frozen in OpenAPI before they are an interface. Section 16 and section 30 SQL is a starting sketch, not a migration that has been applied. Section 22 names a recommended runtime. That recommendation is not evidence the process is running.

## Acceptance checks

Link and text check run on 2026-11-20 against the files in this checkout. Each row records that check only. Review status stays **Proposed**. An independent reviewer has not signed off.

| Criterion | Expected | Result |
| --- | --- | --- |
| A new reader can find the section for each Layer 2 responsibility | The tables above link to `s1`–`s31` | Passed. All 31 section anchors exist in Layer 2 v2.3, and the guide links each one. |
| A referenced endpoint is labeled proposed | Sections 12, 13, and 29 are labeled proposed in this guide and in the source | Passed. Section 12 says the catalog is not implemented endpoints. This guide labels sections 12, 13, and 29 as proposed. |
| A business approval traces to Layer 2 | Approval protocol section 14 | Passed. Section 14 says approval is a business decision in Layer 2. This guide links that section. |
| Workflow execution traces to Layer 3 | Build section 9 and contract alignment section 25 | Passed. Section 9 says task scheduling belongs to Layer 3. Section 25 assigns workflow execution to Layer 3. This guide links both. |
| Conflicting versions stay explicit | [Source baseline](../source-baseline.yaml) lists them | Passed. D1, D3, and D4 still match the checkout. D2 is resolved: the docs index points at the registry copy of the M0 story file. |
