# SAEQE — Initial Architecture Direction

**Status:** PROPOSED / research required  
**Version:** 0.1.1

## Architecture objective
Build a modular, provider-neutral system for context continuity and human-directed AI work. Avoid premature commitment to a specific framework, database, model vendor, or hosting provider.

## Logical layers
1. Experience layer — chat/workspace, user settings, timeline, task, learning and memory inspection/correction views.
2. Identity & consent — user-controlled profile, permissions, scopes, consent receipts and global preference scope.
3. Context ingestion — connectors, imports, normalization, classification, deduplication and provenance capture.
4. Knowledge & memory — canonical typed ContextItems, source records, four logical memory scopes, indexes, retrieval, versioning, reconciliation, correction, export and deletion.
5. Orchestration — task routing, model adapters, tool registry, workflow state, retries, budgets and policy-scoped context assembly.
6. Capability services — coaching, tutoring, planning, execution, reflection and evaluation.
7. Governance — policy checks, approval gates, audit events, provenance, retention, privacy and safety controls.
8. Infrastructure — storage, queues, observability, backups, deployment and secrets management.

## Memory & Continuity subsystem
SAEQE Memory & Continuity is a cross-domain capability refined in SAEQE_MEMORY_CONTINUITY_ARCHITECTURE.md. Its four scopes are global profile, workspace/project, session, and knowledge/evidence. Evidence, policy and lifecycle controls apply across every scope.

A memory record is a typed, scoped ContextItem with provenance and epistemic status. It is not a second canonical record store. Context packets are versioned session handoffs that reference canonical records.

## Core entities (initial)
User, Workspace, Project, ContextItem, Source, Decision, Goal, Task, Session, ContextPacket, Agent, ModelProvider, Tool, WorkflowRun, ConsentGrant, Approval, AuditEvent, Evaluation.

## Design constraints
- Provider adapters must isolate vendor-specific APIs.
- Context records must retain provenance, scope and timestamps.
- Retrieval must distinguish source text from extracted claims and model-generated summaries.
- Memory updates require policy checks and user controls.
- Cross-project retrieval is denied unless explicitly authorized.
- High-impact actions require explicit approval.
- All actions must have traceable workflow and audit identifiers.
- Export and deletion must cover canonical records and derived indexes.
- Use least privilege and scoped credentials.
- No autonomous external side effects by default.

## Deployment direction
Self-hosting is a candidate direction, not yet a final decision. Compare local-first, self-hosted server, and managed hybrid options against cost, reliability, privacy, maintenance burden, and mobile access.

## MVP boundary proposal
A small demonstrator should prove:
1. Import a small set of user-provided notes/documents.
2. Attach source, project, date, scope and epistemic-status metadata.
3. Search/retrieve relevant context with source references and scope enforcement.
4. Create and revise a decision/task record.
5. Resume a task from a generated versioned context packet.
6. Export records in portable formats.
7. Show audit history and allow correction, supersession and deletion.

No autonomous multi-agent execution is required to validate this first value proposition.

## Quality attributes
Security, privacy, availability, portability, explainability, retrieval quality, task-resumption success, latency, cost per completed task, accessibility, maintainability, and graceful degradation.

## Unresolved engineering decisions
Authentication, authorization model, encryption/key management, database, full-text/vector index choice, event model, sync/conflict resolution, connector protocol, model routing, evaluation datasets, backup/restore, and deployment topology.
