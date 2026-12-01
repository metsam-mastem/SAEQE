# SAEQE — Integrated Platform Architecture

**Status:** APPROVED DIRECTION / implementation and detailed contracts pending  
**Version:** 0.2.0  
**Decision authority:** docs/08-decisions/SAEQE_NEXUS_PLATFORM_INTEGRATION.md

## 1. Architecture objective

Build SAEQE as a modular, provider-neutral Human–AI Growth & Continuity Platform. It provides continuity, identity and consent, knowledge/memory, orchestration, capabilities, governance and infrastructure. NEXUS is the platform's agent/persona runtime domain and user-facing agent experience, not a separate governance plane.

The platform is integrated at the product and governance level, while remaining modular at the bounded-context and deployment levels. Integrated does not mean monolithic or an unrestricted shared data pool.

## 2. Logical layers and domain ownership

| Layer / bounded context | Owner | Primary responsibility |
|---|---|---|
| Experience shell | SAEQE Platform | Unified workspace, chat, timeline, task and continuity views |
| User/workspace/project/consent | SAEQE Core | Human identity, memberships, project scope, grants and revocation |
| Agent identity/persona | NEXUS | Agent identity, disclosure, persona configuration and versions |
| Context ingestion | SAEQE Core | Imports, connectors, normalization, source metadata and deduplication |
| Knowledge and memory | SAEQE Core | Canonical records, retrieval, provenance, correction, export and deletion |
| Agent runtime | NEXUS | Sessions, interaction lifecycle, execution state and bounded delegation |
| Orchestration/providers/tools | SAEQE Platform | Routing, registries, budgets, retries, workflow state and adapters |
| Capabilities | SAEQE Platform | Coaching, learning, planning, reflection, evaluation and reusable services |
| Channel adapters | NEXUS under SAEQE policy | Channel-specific transport and presentation |
| Policy, approval and audit | SAEQE Governance | Authorization, risk checks, approvals, provenance and audit |
| Infrastructure | SAEQE Platform | Storage, queues, observability, deployment, secrets and backups |

## 3. Dependency and integration rules

- NEXUS consumes platform services through versioned contracts.
- SAEQE Core does not depend on NEXUS-specific persona implementation.
- Shared schemas and identifiers are platform-owned.
- No direct cross-domain database-table coupling; use APIs, events or owned read models.
- Channel adapters and model/tool adapters are replaceable modules.
- Inbound messages, retrieved documents, tool results and model output are untrusted data.
- Every action is scoped, attributable, policy-checked and auditable.

## 4. Canonical domain entities

**SAEQE-owned:** User, Workspace, Membership, Project, ConsentGrant, CapabilityGrant, Source, ContextItem, MemoryRecord, Decision, Goal, Task, ModelProvider, Tool, WorkflowRun, Approval, PolicyDecision, AuditEvent, Evaluation.

**NEXUS-owned:** AgentIdentity, PersonaVersion, AgentSession, InteractionTurn, AgentExecution, ChannelBinding, ChannelDeliveryAttempt.

Cross-domain references use stable opaque IDs and explicit scope. A NEXUS record may reference a SAEQE memory/context item; it does not become the owner of that item.

## 5. Data ownership and boundaries

| Data class | System of record | Boundary |
|---|---|---|
| Human account and consent | SAEQE Core | User-controlled; least privilege |
| Workspace/project context | SAEQE Core | Tenant/workspace/project scoped |
| Canonical memory and sources | SAEQE Core | Provenance, retention and deletion metadata required |
| Persona and agent identity | NEXUS | Versioned; no human impersonation |
| Agent session/execution state | NEXUS | Minimum necessary context; expiry and references |
| Channel credentials | Secret manager / connector vault | Never source-controlled or stored as ordinary memory |
| Channel payloads | Adapter-scoped store under SAEQE policy | Purpose-limited, consented, retention-controlled |
| Approvals and audit | SAEQE Governance | Append-only application policy and integrity controls |
| Embeddings, caches, summaries | Derived from source owner | Inherit scope, provenance, access and deletion rules |

Mandatory rules:
1. Enforce tenant and project authorization at every read, write, retrieval and tool invocation.
2. No cross-user or cross-project retrieval by default.
3. Agent sessions receive scoped references and minimum necessary context.
4. Derived data inherits the source's access and lifecycle rules.
5. Revocation, correction, export and deletion propagate to dependent indexes/caches/processors.
6. No model training on user data without separate informed consent.
7. No secrets, private chat exports or customer records in Git.

## 6. Autonomy and approval

Autonomy is action-scoped, not identity-scoped. The default agent can observe authorized context and draft. Internal task/record changes require explicit capability grants. External side effects require a policy decision and human approval unless a narrowly bounded, revocable pre-authorization is separately approved. Financial, legal, public, destructive, account/permission and bulk communication actions require fresh human confirmation.

NEXUS cannot elevate its own permissions, alter global policy, bypass approval, or rewrite audit history.

## 7. End-to-end flow

1. Authenticate human and resolve workspace/project.
2. Resolve consent, scope and capability grants in SAEQE.
3. Create a bounded NEXUS session with minimum necessary context.
4. Route model/tool work through SAEQE orchestration.
5. Evaluate policy, risk, budget and approval requirements.
6. Execute through a scoped adapter.
7. Persist results with provenance, workflow ID and audit references.
8. Apply user correction, revocation, export or deletion through SAEQE lifecycle services.

## 8. Security and operational requirements

- Server-side authorization, tenant isolation, least privilege and scoped credentials.
- Secret manager, encryption in transit/at rest, secure backup and tested restore.
- Consent receipts and revocation semantics.
- Prompt-injection defenses and typed capability interfaces.
- Clear AI disclosure in NEXUS identity and channel experiences.
- User-visible inspect/correct/export/delete controls.
- Defined retention, data residency, incident response and subprocessors before production.

## 9. MVP architecture boundary

The first vertical slice should prove only:
- One user and one workspace.
- One versioned NEXUS persona with explicit AI disclosure.
- One SAEQE memory/context source with provenance.
- One model adapter.
- One internal task capability.
- One policy gate and approval path.
- One auditable agent session and task lifecycle.
- Export/correction/deletion behavior for the test data.

Use synthetic or explicitly consented data. Do not include production channel integrations in the first slice.

## 10. Unresolved engineering decisions

Authentication provider, authorization implementation, database and schema layout, event transport, encryption/key management, vector index, sync/conflict resolution, adapter protocol, model routing, evaluation datasets, backup/restore, deployment topology, retention periods, data residency, and exact API schemas remain UNKNOWN pending technical design and threat modeling.

## 11. Authoritative decision

See SAEQE-ADR-001 — SAEQE–NEXUS Platform Integration Decision. If this overview conflicts with the decision record or governance policy, stop and resolve the conflict; do not silently select one.
