# Context Continuity Protocol (CCP)

**Document ID:** SAEQE-GOV-001  
**Status:** PROPOSED GOVERNANCE BASELINE · local memory slice implemented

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
SAEQE Memory & Continuity uses global, workspace, project, session and knowledge scopes. Workspace and project are distinct authorization partitions. A memory record is a typed ContextItem, not a second canonical record store.

The portable contract is [Memory Record JSON Schema v1.0](../03-architecture/schemas/memory-record-1.0.schema.json). Required fields include record ID/type, exact scope, statement, epistemic status, lifecycle status, provenance, and timestamps. Optional fields capture validity, confidence, limitations, typed relations, supersession and generated-content lineage.

Epistemic status (confirmed/proposed/assumption/unknown/blocked/superseded) is separate from lifecycle status (active/superseded/archived/tombstoned). Never collapse these dimensions into one status field.

The local library enforces exact-scope grants for read/write/search/export/delete and does not provide authentication. A caller-supplied grant is not proof of identity; production callers must obtain grants from a trusted Core authorization layer.

## Anti-hallucination rules
- Never convert an inference into a user statement.
- Never invent a meeting, approval, requirement, metric, feature, test, or implementation.
- Distinguish “discussed,” “specified,” “implemented,” “tested,” and “released.”
- When evidence is absent, state UNKNOWN or NOT VERIFIED.
- Cite file paths, decision IDs, commit hashes, or test output for consequential claims.
- Ask one focused clarification when an unresolved ambiguity materially changes implementation.

## Project isolation
Every context packet must identify its project and exact source scopes. Similar names or shared tools do not imply shared scope. Cross-project retrieval requires explicit authorization and must not be inferred from a relationship edge, shared user, or reusable-knowledge label. SAEQE remains a federated system-of-systems host; constituent repositories retain their own source-of-truth and release lifecycles.

## Forgetting, correction, and retention
Provide user-visible mechanisms to inspect, correct, export, and delete stored context. Define retention and deletion behavior before collecting personal data. Deletion must account for derived indexes, backups, logs, and connected systems; never promise deletion before verifying it.
