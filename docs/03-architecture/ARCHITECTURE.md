# SAEQE — Initial Architecture Direction

**Status:** PROPOSED / research required  
**Version:** 0.1.0

## Architecture objective
Build a modular, provider-neutral system for context continuity and human-directed AI work. Avoid premature commitment to a specific framework, database, model vendor, or hosting provider.

## Logical layers
1. Experience layer — chat/workspace, user settings, timeline, task and learning views.
2. Identity & consent — user-controlled profile, permissions, scopes, consent receipts.
3. Context ingestion — connectors, imports, normalization, classification, deduplication.
4. Knowledge & memory — source records, metadata, indexes, retrieval, versioning, correction and deletion.
5. Orchestration — task routing, model adapters, tool registry, workflow state, retries and budgets.
6. Capability services — coaching, tutoring, planning, execution, reflection and evaluation.
7. Governance — policy checks, approval gates, audit events, provenance and safety controls.
8. Infrastructure — storage, queues, observability, backups, deployment and secrets management.

## Core entities (initial)
User, Workspace, Project, ContextItem, Source, MemoryRecord, Decision, Goal, Task, Agent, ModelProvider, Tool, WorkflowRun, ConsentGrant, Approval, AuditEvent, Evaluation.

## Design constraints
- Provider adapters must isolate vendor-specific APIs.
- Context records must retain provenance and timestamps.
- Retrieval must distinguish source text from model-generated summaries.
- Memory updates require policy checks and user controls.
- High-impact actions require explicit approval.
- All actions must have traceable workflow and audit identifiers.
- Export and deletion must be designed into the data model.
- Use least privilege and scoped credentials.
- No autonomous external side effects by default.

## Deployment direction
Self-hosting is a candidate direction, not yet a final decision. Compare local-first, self-hosted server, and managed hybrid options against cost, reliability, privacy, maintenance burden, and mobile access.

## MVP boundary proposal
A small demonstrator should prove:
1. Import a small set of user-provided notes/documents.
2. Attach source, project, date, and status metadata.
3. Search/retrieve relevant context with source references.
4. Create and revise a decision/task record.
5. Resume a task from a generated context packet.
6. Export records in portable formats.
7. Show audit history and allow correction/deletion.

No autonomous multi-agent execution is required to validate this first value proposition.

## Quality attributes
Security, privacy, availability, portability, explainability, retrieval quality, latency, cost per completed task, accessibility, maintainability, and graceful degradation.

## Unresolved engineering decisions
Authentication, authorization model, encryption/key management, database, vector index, event model, sync/conflict resolution, connector protocol, model routing, evaluation datasets, backup/restore, and deployment topology.


## Memory & Continuity implementation baseline

SAEQE Memory & Continuity is a cross-domain capability owned by Core (identity/consent/scope grants), Knowledge (canonical ContextItems, provenance and retrieval), Agents (session references and task resumption), Governance (policy/audit/lifecycle) and Experience (inspection/correction/export controls). MKP is provenance only, not a separate product or database.

The logical scopes are global, workspace, project, session and knowledge. They are authorization partitions, not independent stores. The portable contract is Memory Record JSON Schema v1.0. The current local Python implementation uses SQLite and exact-scope grants for CRUD, search, export, delete, audit metadata, persistent context-packet snapshots and atomic supersession. Source mutation invalidates affected local packets. It does not provide authentication, HTTP API, encryption, multi-user tenancy, sync or backup-aware deletion. See [SAEQE Memory & Continuity Architecture](SAEQE_MEMORY_CONTINUITY_ARCHITECTURE.md) and [SAEQE-ADR-004](../08-decisions/SAEQE-ADR-004-memory-continuity-integration.md).
