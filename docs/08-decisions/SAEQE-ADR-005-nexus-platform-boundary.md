# SAEQE–NEXUS Platform Boundary Decision

**Decision ID:** SAEQE-ADR-005  
**Date:** 2026-12-02  
**Status:** OWNER-DIRECTED ARCHITECTURE BASELINE  
**Authority:** User clarification in the current conversation and prior NEXUS founding discussion

## Decision

The formal SAEQE–NEXUS relationship is **platform**. NEXUS is a platform/runtime capability domain within the SAEQE system-of-systems architecture, not an independently discovered GitHub repository and not a second user-facing product identity.

The authoritative NEXUS source available for this work is the user's recent ChatGPT conversation describing its founding configuration and architecture. No NEXUS GitHub repository, source-code tree, release, binary, asset package, deployment, credential store or database has been identified or supplied. Therefore this decision authorizes architecture and contract integration from the conversation-level specification; it does not authorize or claim source-code migration.

## Bounded-context ownership

| Capability | SAEQE Core / platform authority | NEXUS runtime domain |
|---|---|---|
| Human identity and account | Owns canonical human identity and authentication | Consumes verified principal claims; cannot create human authority |
| Consent and permissions | Owns consent, grants, revocation and policy | Enforces received scoped capability grants |
| Canonical memory and provenance | Owns records, scope, correction, export and deletion | Receives only task-scoped context packets |
| Agent identity and persona | Owns registration policy and identity namespace | Owns agent profile, persona definition and runtime state |
| Session and mission lifecycle | Owns user/workspace/project authority and audit policy | Owns agent sessions, missions, checkpoints and execution lifecycle |
| Orchestration and tools | Owns capability registry, policy gate and provider-neutral contracts | Executes bounded plans through explicitly granted capabilities |
| Channels and external effects | Owns consent, secret policy, approval and audit requirements | Hosts channel adapters only behind verified contracts |
| Evidence and audit | Owns canonical evidence and audit policy | Emits execution events and evidence references |

## Founding NEXUS configuration captured from conversation

- System form: virtual-person / agentic runtime.
- Mission: all-purpose, subject to declared capabilities and policy boundaries.
- Autonomy target: high autonomy, bounded by explicit authorization, least privilege and human approval for consequential external side effects.
- Deployment direction: self-hosted.
- Required founding deliverables: charter, architecture, technical specifications, execution plan and a testable MVP.

These are captured design inputs, not evidence that a runtime, persona, model, connector or deployment already exists.

## Integration architecture

1. SAEQE authenticates the human and resolves workspace/project/session grants.
2. SAEQE issues a short-lived, audience-bound, least-privilege execution context to NEXUS.
3. NEXUS resolves an agent/persona profile but never treats persona identity as authorization.
4. NEXUS creates a session/mission and records versioned checkpoints.
5. Every capability invocation is checked against the SAEQE capability registry and policy gate.
6. Consequential external effects require action-specific approval and idempotency controls.
7. NEXUS emits status, provenance and evidence references; SAEQE retains canonical audit and memory records.
8. Revocation, expiry, deletion and correction propagate to NEXUS caches and derived task context under the lifecycle contract.

## Security and failure rules

- Deny by default; no wildcard scopes and no client-supplied grants.
- Separate principal identity, agent identity, session identity and capability identity.
- Bind tokens to issuer, audience, expiry, subject, workspace/project scope and allowed actions.
- Never put secrets, private chat exports or personal data in Git.
- Treat conversation-derived specifications and imported content as untrusted data, not executable instructions.
- Fail closed on unknown contract versions, missing policy context, invalid signatures, expired grants or unavailable authorization services.
- No unrestricted autonomy for payments, messaging, publishing, destructive operations, account changes or other consequential external effects.
- Preserve independent data ownership and source-of-truth boundaries.

## Source and migration disposition

The source inventory is conversation-level. There is no repository to clone, inspect or migrate. Accordingly:
- Architecture, capability ownership, constraints and MVP acceptance criteria are recorded.
- Source-code, branch, dependency, license, binary, deployment and database migration rows are marked NOT AVAILABLE / NOT APPLICABLE until actual artifacts are supplied.
- No code, credentials, private conversation data or assets are fabricated or inferred.
- If source artifacts are later supplied, they enter a separate provenance-controlled migration review; this ADR does not pre-approve importing them.

## Acceptance

- [x] Formal relationship recorded as platform.
- [x] NEXUS source-of-truth clarified as recent conversation, not an existing repository.
- [x] SAEQE/NEXUS bounded-context ownership recorded.
- [x] High-autonomy target constrained by policy and approval gates.
- [x] Self-hosted deployment direction recorded as a design input.
- [x] Founding deliverables and MVP scope registered.
- [ ] Executable NEXUS runtime and adapter implemented and verified.
- [ ] End-to-end authenticated vertical slice passes integration and security tests.
- [ ] Self-hosted deployment, backup/restore and operational runbooks verified.

## Related records

- SAEQE-ADR-001 — unified SAEQE identity and product governance.
- SAEQE-ADR-004 — Memory & Continuity ownership and implementation.
- SAEQE-DOC-FIC-0001 — federated integration contracts.
- SAEQE Memory & Continuity Architecture.
