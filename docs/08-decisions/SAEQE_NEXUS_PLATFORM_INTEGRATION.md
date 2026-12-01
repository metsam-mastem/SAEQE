# SAEQE–NEXUS Platform Integration Decision

**Decision ID:** SAEQE-ADR-001  
**Date:** 2026-12-02  
**Status:** APPROVED — strategic direction; implementation pending  
**Decision class:** D3 strategic / D2 architecture  
**Approver:** Project owner, explicit decision in conversation on 2026-12-02

## Context

SAEQE is the Human–AI Growth & Continuity Ecosystem: a proposed user-controlled platform for continuity, context, knowledge, learning, orchestration, execution and governance. NEXUS has been explored as an agentic virtual-person system with persistent persona, memory, task execution and communication-channel capabilities. Those capabilities are specifications and hypotheses unless implementation evidence proves otherwise.

The project owner explicitly selected **platform** as the relationship. This supersedes the earlier unresolved product-form question and authorizes one integrated platform architecture. It does not authorize unrestricted access, automatic external actions, or a monolithic implementation.

## Decision

SAEQE and NEXUS shall be developed as **one integrated, modular platform** under the SAEQE repository and governance.

- **SAEQE is the platform and control plane:** human identity and consent, workspace/project scope, canonical context and memory, orchestration contracts, provider/tool adapters, capability registry, policy enforcement, approvals, provenance, audit, portability and data lifecycle.
- **NEXUS is the agent/persona runtime domain:** AI agent identity, persona configuration and disclosure, agent sessions, interaction behavior, execution lifecycle and channel-facing adapters.
- NEXUS is not a second platform, independent authority, or bypass around SAEQE governance.
- Integration is contract-driven and modular. Bounded contexts remain separately owned; “integrated” does not mean “monolithic” or “unrestricted shared data.”
- Historical NEXUS material may inform design, but repositories, code, assets, credentials and data are not silently copied or merged. Transfers require provenance, license, security and data review.
- This decision supersedes the prior assumption that SAEQE and NEXUS remain separate absent an integration decision. It does not erase historical records.

## Options considered

1. NEXUS as a standalone SAEQE product — rejected; duplicates product and governance boundaries.
2. NEXUS as reference implementation only — rejected; inconsistent with the owner's explicit decision.
3. Unified platform with bounded domains — selected; one governance/control plane with explicit ownership and data boundaries.

## Target architecture and ownership

| Domain | Owner | Responsibilities |
|---|---|---|
| Experience shell | SAEQE Platform | Unified workspace, chat, timeline, task and continuity views |
| Human identity, workspace, project, consent | SAEQE Core | Human account, membership, scope, consent receipts, grants and revocation |
| Agent identity and persona | NEXUS | Agent identifiers, persona profiles/versions, AI disclosure and behavior configuration |
| Context ingestion | SAEQE Core | Imports/connectors, normalization, classification, source metadata and deduplication |
| Knowledge and canonical memory | SAEQE Core | Source records, memory, retrieval, provenance, retention, correction, export and deletion |
| Agent runtime | NEXUS | Sessions, interaction state, execution lifecycle and bounded delegation |
| Orchestration/providers/tools | SAEQE Platform | Model/tool registry, routing, budgets, retries, workflow state and replaceable adapters |
| Capabilities | SAEQE Platform | Coaching, learning, planning, reflection, evaluation and reusable services |
| Channel adapters | NEXUS under SAEQE policy | Channel-specific transport and presentation |
| Policy, approvals and audit | SAEQE Governance | Authorization, risk checks, human approval, provenance and audit |
| Infrastructure | SAEQE Platform | Storage, queues, observability, deployment, secrets and backups |

### Dependency rules

- NEXUS consumes SAEQE services through versioned contracts.
- SAEQE Core must not depend on NEXUS-specific persona implementation.
- Shared contracts and canonical identifiers are platform-owned.
- No direct cross-domain database-table coupling; use APIs, events or explicitly owned read models.
- Channel adapters must pass through policy/approval checks before external side effects.
- Provider-specific code remains behind replaceable adapters.

## Data ownership and boundaries

| Data class | System of record | Required boundary |
|---|---|---|
| Human identity and consent | SAEQE Core | User-controlled, least privilege |
| Workspace/project context | SAEQE Core | Tenant/workspace/project scoped |
| Canonical memory and sources | SAEQE Core | Provenance, scope, retention and deletion metadata |
| Agent/persona configuration | NEXUS | Versioned; no human impersonation |
| Agent session/execution state | NEXUS | Minimum necessary context, references and expiry |
| Channel credentials | Secret manager/connector vault | Never source-controlled or stored as ordinary memory |
| Channel payloads | Adapter-scoped store under SAEQE policy | Purpose-limited, consented, retention-controlled |
| Approvals and audit | SAEQE Governance | Append-only application policy and integrity controls |
| Embeddings, caches and summaries | Derived from source owner | Inherit source scope, access, provenance and deletion obligations |

Mandatory invariants:

1. Enforce tenant/workspace/project authorization on every read, write, retrieval, event subscription and tool call.
2. No cross-user or cross-project retrieval by default. Cross-project access requires an explicit grant and recorded purpose.
3. Agent sessions receive only minimum necessary context and scoped capabilities.
4. A persona is not a human identity and does not inherit the user's unrestricted authority.
5. Every external action has workflow ID, actor/agent ID, capability, policy decision, approval reference where required, and audit event.
6. High autonomy means delegated operation within granted scopes, not unrestricted authority.
7. Correction, export, revocation and deletion must propagate to indexes, embeddings, caches, backups and connected processors according to a documented lifecycle. Do not promise immediate physical erasure from immutable backups.
8. No training on user content without separate, informed, revocable consent.
9. No secrets, private chat exports, personal customer data or access tokens in Git.

## Data flow

1. Human authenticates to SAEQE and selects workspace/project.
2. SAEQE resolves consent, scope and permissions.
3. NEXUS receives a bounded agent session with permitted data references.
4. NEXUS requests model/tool execution through SAEQE orchestration.
5. SAEQE policy evaluates action, scope, risk, budget and approval requirement.
6. A scoped adapter performs approved execution.
7. Results, provenance and audit references return to SAEQE/NEXUS records.
8. User correction, revocation, export or deletion is handled by SAEQE lifecycle services and propagated to dependent stores.

## Autonomy and approval

- **A0 Observe:** read only explicitly authorized context.
- **A1 Draft:** prepare content/plans; no external side effect.
- **A2 Internal execute:** create/update internal records within granted scope.
- **A3 External execute with approval:** send, publish, book, purchase or modify external systems only after action-specific human approval.
- **A4 Pre-authorized bounded automation:** only narrowly defined, revocable workflows with limits, monitoring, expiry and emergency stop.

No default A3/A4 grants. Financial transactions, legal commitments, public publishing, bulk messaging, destructive actions, account/identity changes and permission changes require fresh human confirmation unless a separately approved policy defines a narrow exception. Channel availability does not imply account connection or authorization.

NEXUS cannot elevate its own permissions, alter global policy, bypass approval, or rewrite audit history. The project owner retains final authority over strategic direction, access, data policy, external commitments and releases.

## Security and privacy requirements

- Server-side authorization on every operation; tenant isolation and least privilege.
- Scoped credentials, secret manager, encryption in transit/at rest, secure backup and tested restore.
- Consent purpose, scope, timestamp, source and revocation.
- Treat inbound channel content, retrieved documents, tool outputs and model responses as untrusted.
- Defend against prompt injection and confused-deputy behavior; tools receive narrow typed capabilities, not ambient credentials.
- Clear AI disclosure in NEXUS profiles and channel experiences; no impersonation or misrepresentation of legal identity.
- User-visible inspect/correct/export/delete controls and traceable audit.
- Define incident response, retention, residency and subprocessors before production.

## Contracts to define next

These are required design artifacts, not claims of implemented APIs: User/Workspace/Project Context; Consent and Capability Grant; Agent Identity and Persona; Agent Session and Execution State Machine; Memory/Context Retrieval with provenance; Tool/Model Invocation; Policy Decision and Approval; Audit Event; Channel Adapter and webhook security; Export, Correction, Revocation and Deletion.

Contracts require versioning, schema validation, authorization semantics, idempotency where applicable, error semantics, observability and tests.

## Delivery sequence

1. Update charter, architecture, roadmap, glossary and decision index.
2. Define identifiers, tenant scope, consent, persona, session, policy and audit contracts.
3. Threat-model trust boundaries, prompt injection, channel abuse, secrets, retention and deletion.
4. Build one vertical slice: one user/workspace, one NEXUS persona, one model adapter, one internal task capability, scoped memory retrieval, policy gate and auditable session. Use synthetic or explicitly consented data.
5. Add one channel adapter only after consent, secret management, webhook verification, approval and audit gates pass.
6. Expand agents/providers/channels only after evidence from the vertical slice.

## Consequences and risks

**Benefits:** one coherent governance model; less duplication across identity, memory, orchestration, policy and audit; NEXUS validates the platform through an agent-runtime domain; provider/channel independence remains possible.

**Risks:** larger initial scope; temptation to couple the platform to one persona; increased privacy/operational risk from multi-tenant memory and channels; premature breadth from the word “platform.”

**Mitigations:** bounded contexts, versioned contracts, one primary milestone, contract tests, threat modeling, synthetic data, least privilege and no production channel integration before security gates.

## Acceptance criteria

- [x] Owner's platform decision captured with date and status.
- [x] SAEQE/NEXUS ownership and domain boundaries stated.
- [x] Data classes, scope and lifecycle invariants stated.
- [x] Autonomy and approval model stated.
- [x] Delivery sequence and implementation gates stated.
- [ ] Architecture and roadmap cross-reference this record in reviewed branch.
- [ ] Contract schemas and threat model created and reviewed.
- [ ] Vertical-slice implementation and tests completed.

## Evidence and status

- **CONFIRMED:** Project owner selected platform on 2026-12-02.
- **CONFIRMED:** Repository governance requires explicit integration records for cross-project reuse.
- **APPROVED DIRECTION:** Architecture and ownership model in this record.
- **NOT IMPLEMENTED:** APIs, database boundaries, policy engine, channel adapters, agent runtime and deployment.
- **NOT RUN:** Software tests; this change is documentation and architecture only.
- **UNKNOWN:** NEXUS repository contents, licenses, data inventory, credential locations and any pre-existing implementation not inspected in this task.

## Related records

AGENTS.md; docs/01-foundation/PROJECT_CHARTER.md; docs/01-foundation/GOVERNANCE.md; docs/02-governance/CONTEXT_CONTINUITY_PROTOCOL.md; docs/03-architecture/ARCHITECTURE.md; docs/07-delivery/ROADMAP.md; CHANGELOG.md.
