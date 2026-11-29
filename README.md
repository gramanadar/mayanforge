# MayanForge

Monorepo layout. Existing `contracts`, `docs`, `registry`, `scripts`, `tests`, and `reports` are unchanged.

| Path | Role |
|---|---|
| `apps/web` | Layer 1. Next.js application. |
| `services/control-plane` | Layer 2. Java 21 / Spring Boot control plane. |
| `execution/orchestrator` | Layer 3. Temporal workflows. |
| `execution/agent-harness` | Layer 3. Shared agent harness. |
| `execution/runners` | Isolated repository, build, and verification workers. |
| `packages/api-client` | Shared API client. |
| `packages/shared-types` | Shared types. |
| `infra` | Docker, Temporal, PostgreSQL, and deployment files. |

Java modules are registered in `settings.gradle.kts`. The control plane is the only Java module with a build file so far. The root `package.json` workspace is `apps/web`. `packages/api-client` and `packages/shared-types` are folders only, until each has its own `package.json`.
