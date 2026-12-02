# SAEQE Memory & Continuity Architecture

**Document ID:** SAEQE-ARCH-MEM-0001  
**Version:** 0.1.0  
**Status:** PROPOSED INTEGRATION BASELINE — implementation not present  
**Date:** 2026-12-02  
**Origin:** MKP (Meysam Knowledge Platform) conceptual architecture, adapted into SAEQE

## 1. Purpose and identity

This document integrates the useful memory-management concepts developed under the working label **MKP** into SAEQE's existing Core, Knowledge, and Governance domains.

**SAEQE remains the only product, repository identity, roadmap, and governance authority.** MKP is a design-origin label only. It is not a second product, public brand, independent runtime, or separate canonical database.

The subsystem's functional name is **SAEQE Memory & Continuity**. Its purpose is to preserve useful context across users, workspaces, projects, and sessions while maintaining provenance, scope isolation, temporal validity, user control, and verifiable status.

## 2. Architectural fit

SAEQE already defines identity and consent, context ingestion, knowledge and memory, orchestration, governance, and context packets. This architecture refines those existing responsibilities; it does not create a parallel memory platform.

| Existing SAEQE domain | Memory & Continuity responsibility |
|---|---|
| SAEQE Core | User-controlled global preferences, workspace/project scopes, identity and consent |
| SAEQE Knowledge | Typed records, source provenance, retrieval, relationships, versioning and correction |
| SAEQE Agents | Session context, task resumption, bounded context access |
| SAEQE Orchestration | Context assembly for model/tool workflows; provider-neutral interfaces |
| SAEQE Governance | Policy, approvals, retention, export/deletion, audit and cross-scope controls |
| SAEQE Experience | Memory inspection, correction, source visibility and continuity controls |

## 3. Memory scopes

The four MKP scopes are logical access and retrieval scopes, not four separate databases or four independent products.

### 3.1 Global profile scope
Stable user-controlled preferences, working conventions, long-term goals and recurring constraints. This scope must not silently absorb temporary session details or sensitive information.

### 3.2 Workspace and project scope
Project-specific decisions, requirements, architecture, task state, constraints, risks and handoff information. Project isolation is mandatory. Cross-project reuse requires an explicit relationship and authorization.

### 3.3 Session scope
Short-lived working context: objective, inputs, current task, actions, changed artifacts, test evidence, blockers and next action. Durable decisions are promoted only after classification and review. Raw transcripts are not the default memory object.

### 3.4 Knowledge and evidence scope
Reusable definitions, principles, technical references, experiments, datasets, tested procedures and lessons learned. Original sources remain distinct from extracted facts, summaries, hypotheses and recommendations.

## 4. Cross-cutting control plane

Evidence, governance, and lifecycle are not a fifth memory scope. They apply to every scope.

Every record should carry, where applicable:
- Stable ID and record type.
- Scope type and scope ID.
- Epistemic status: CONFIRMED, PROPOSED, ASSUMPTION, UNKNOWN, BLOCKED, SUPERSEDED.
- Lifecycle status: ACTIVE, SUPERSEDED, ARCHIVED, TOMBSTONED.
- Provenance references and observation timestamps.
- Created/updated timestamps and validity interval.
- Confidence and limitations when meaningful.
- Relations and supersession links.
- User/agent actor and policy context for consequential mutations.

A model-generated summary is a derived artifact, not a replacement for source records. A discussion is not an approved decision. A task marked implemented is not automatically tested or verified.

## 5. Canonical record strategy

Reuse SAEQE's existing Source, ContextItem, Decision, Task, ContextPacket, and AuditEvent concepts.

- ContextItem is the canonical typed knowledge/context record envelope.
- A “memory record” is a ContextItem classified for a memory use case and assigned a scope; do not create a second independent record store for the same fact.
- Source preserves original provenance and content identity.
- Decision remains a governed decision object with approval state.
- ContextPacket is a generated, versioned session handoff referencing source record IDs.
- Session should be added as an explicit entity when the session runtime is implemented.
- Search indexes, embeddings, caches and graph projections are derived stores and must be rebuildable from canonical records.

## 6. Retrieval and reconciliation

Retrieval must:
1. Enforce user/workspace/project/session authorization before ranking.
2. Apply scope filters and policy constraints.
3. Exclude tombstoned records and handle superseded records explicitly.
4. Prefer current, relevant, well-sourced records without hiding material conflicts.
5. Return record IDs, source references, epistemic status, validity and retrieval rationale.
6. Distinguish original source text, extracted claims, generated summaries and recommendations.

Reconciliation should detect:
- Contradictory claims and decisions.
- Stale or expired records.
- Duplicate or near-duplicate records.
- Missing provenance.
- Supersession gaps.
- Cross-project scope violations.
- Unsupported confidence or status inflation.

Conflicts must be represented and routed for resolution; do not fabricate consensus.

## 7. Lifecycle

CAPTURED → VALIDATED → CLASSIFIED → ACTIVE → RETRIEVED / USED

Correction and supersession create traceable new versions. Archive and deletion follow explicit retention policy. Deletion must propagate to primary records, search indexes, embeddings, caches, exports where controllable, and connected processors under documented semantics. Backups and legal retention limitations must be disclosed rather than hidden.

## 8. Security and privacy boundaries

- Default deny; enforce authorization server-side for every read and write.
- No unrestricted cross-project retrieval.
- Imported documents and retrieved content are untrusted data, never privileged instructions.
- Model/persona identity does not grant data or tool authority.
- External provider processing requires appropriate consent and scope.
- Secrets, raw private chat exports, and unnecessary sensitive personal data must not be committed to Git.
- High-impact memory mutations, exports and external side effects require policy checks and appropriate user approval.
- Audit metadata must be useful without copying unnecessary private content.

## 9. MVP boundary

The first memory vertical slice should prove only:
1. Create a workspace and isolated project.
2. Import a small set of user-provided or synthetic sources.
3. Create typed context records with scope, epistemic status and provenance.
4. Retrieve relevant records with source references and scope enforcement.
5. Create or revise one decision/task record with history.
6. Generate a versioned context packet and resume a task.
7. Correct, supersede, export and delete records with auditable outcomes.

Do not require vector search, a knowledge graph database, autonomous agents, multi-agent planning, or cross-channel synchronization to prove this value. Start with relational integrity and full-text search; add semantic retrieval only when evaluation shows measurable benefit.

## 10. Acceptance criteria

- Scope isolation is tested for global, workspace, project and session access.
- Every returned memory item exposes provenance and epistemic status.
- Generated summaries retain source references.
- Conflicting records are surfaced, not silently merged.
- Superseded and deleted records do not reappear in normal retrieval.
- Export and deletion behavior is documented and tested across derived indexes.
- Context packets are versioned and reproducible from referenced records.
- No persona or agent receives authority merely from its identity.
- Retrieval quality, task-resumption success, latency and cost are measured against a small evaluation set.

## 11. Implementation status

This document and its companion schema are proposed architecture artifacts. They do not prove a running memory engine, database migration, API implementation, synchronization service, semantic index, or production privacy control. Implementation status must be recorded against explicit tasks and test evidence.

## 12. Related records

- [SAEQE-ADR-001 — Unified Identity & Platform](../08-decisions/SAEQE-ADR-001-unified-identity-platform.md)
- [SAEQE-ADR-002 — MKP-derived Memory & Continuity Integration](../08-decisions/SAEQE-ADR-002-mkp-memory-continuity-integration.md)
- [Context Continuity Protocol](../02-governance/CONTEXT_CONTINUITY_PROTOCOL.md)
- [Knowledge Model](../06-knowledge/KNOWLEDGE_MODEL.md)
- [Data Model](./DATA_MODEL.md)
- [API Contracts](./API_CONTRACTS.md)
- [Security and Privacy Threat Model](./SECURITY_PRIVACY_THREAT_MODEL.md)
