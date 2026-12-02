# Context Continuity Protocol (CCP)

**Document ID:** SAEQE-GOV-001  
**Status:** PROPOSED BASELINE  
**Revision:** 0.2.0

## Purpose
Prevent context loss, project contamination, false recall, and contradictory instructions across chats, models, agents, and contributors.

## Context hierarchy
1. Current explicit user instruction for the active task.
2. Approved project decisions and policies in this repository.
3. Current requirements, architecture, and task records.
4. Verified implementation and test evidence.
5. Historical notes and conversation summaries.
6. Proposals and assumptions.
7. Model inference (never authoritative).

If a higher-level source conflicts with a lower-level source, prefer the higher-level source and record the conflict when material. If two sources at the same authority level conflict, stop and request resolution.

## Mandatory context header
Before substantial work, agents should establish:
- Project: SAEQE
- Repository: metsam-mastem/SAEQE
- Version / branch / commit
- Task and expected outcome
- Relevant authoritative documents
- Approved decisions and constraints
- Known unknowns and risks
- Permissions and external side effects
- Acceptance criteria

## Context packet
At the end of each substantial work session, create or update a compact packet containing:
- Current project summary
- What changed and where
- Decisions (with IDs and status)
- Open questions and blockers
- Current work item and next action
- Tests and evidence
- Links to authoritative files and commit

Store durable project context in version-controlled documents. Do not store secrets or raw sensitive conversations.

## Memory record model
SAEQE Memory & Continuity uses four logical scopes: global profile, workspace/project, session, and knowledge/evidence. These are access and retrieval scopes, not separate products or databases.

The canonical portable envelope is the proposed [Memory Record JSON Schema v1.0](../03-architecture/schemas/memory-record-1.0.schema.json). The canonical architecture is [SAEQE Memory & Continuity Architecture](../03-architecture/SAEQE_MEMORY_CONTINUITY_ARCHITECTURE.md).

Each record should contain, as applicable:
- Stable record ID and record type.
- Scope kind and scope ID.
- Statement and optional body.
- Epistemic status and lifecycle status as separate fields.
- Provenance references and observation timestamps.
- Created/updated timestamps and validity interval.
- Confidence and limitations when meaningful.
- Relations and supersession references.
- Generated-content marker and input record IDs where applicable.

A memory record is a scoped, typed ContextItem. It is not a second canonical record store.

## Anti-hallucination rules
- Never convert an inference into a user statement.
- Never invent a meeting, approval, requirement, metric, feature, test, or implementation.
- Distinguish discussed, specified, implemented, tested, and released.
- When evidence is absent, state UNKNOWN or NOT VERIFIED.
- Cite file paths, decision IDs, commit hashes, or test output for consequential claims.
- Ask one focused clarification when an unresolved ambiguity materially changes implementation.
- Do not infer approval from a generated summary or a discussion alone.

## Project isolation
Every context packet must identify its project. Similar names or shared tools do not imply shared scope. Cross-project retrieval or reuse requires an explicit relationship, purpose, authorization and audit record.

## Forgetting, correction, and retention
Provide user-visible mechanisms to inspect, correct, export, supersede and delete stored context. Define retention and deletion behavior before collecting personal data. Deletion must account for primary records, derived indexes, embeddings, caches, backups, logs and connected processors. Never promise deletion before verifying the defined scope and outcome.
