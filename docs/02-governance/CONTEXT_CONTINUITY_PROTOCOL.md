# Context Continuity Protocol (CCP)

**Document ID:** SAEQE-GOV-001  
**Status:** PROPOSED BASELINE, updated for approved integration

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

## Memory record schema

Each memory item should contain:
- memory_id
- statement
- scope (project / product / user preference / task)
- status (confirmed / proposed / assumption / unknown / superseded)
- source (file, decision ID, or evidence reference)
- created_at, updated_at
- valid_from, optional valid_until
- confidence and limitations
- supersedes / superseded_by

## Anti-hallucination rules

- Never convert an inference into a user statement.
- Never invent a meeting, approval, requirement, metric, feature, test, or implementation.
- Distinguish “discussed,” “specified,” “implemented,” “tested,” and “released.”
- When evidence is absent, state UNKNOWN or NOT VERIFIED.
- Cite file paths, decision IDs, commit hashes, or test output for consequential claims.
- Ask one focused clarification when an unresolved ambiguity materially changes implementation.

## Project isolation and approved integration

- Every context packet must identify its project.
- Similar names or shared tools do not imply shared scope.
- SAEQE and NEXUS are an approved integrated platform direction under SAEQE-ADR-001 (docs/08-decisions/SAEQE_NEXUS_PLATFORM_INTEGRATION.md). SAEQE owns platform governance, human identity/consent, canonical context/memory, orchestration contracts, policy and audit. NEXUS owns agent/persona identity, sessions, execution state and channel adapter implementations under SAEQE policy.
- This approval is limited to the defined platform relationship. It does not authorize bulk copying of another repository, credentials, user data, brand assets, or unreviewed code. Any transfer requires provenance, license, security and data review.
- JARYAN, EKTA and other unrelated projects remain isolated unless separately approved by an explicit integration decision.
- When a boundary is unclear, stop and record the ambiguity rather than infer shared ownership.

## Forgetting, correction, and retention

Provide user-visible mechanisms to inspect, correct, export, and delete stored context. Define retention and deletion behavior before collecting personal data. Deletion must account for derived indexes, backups, logs, and connected systems; never promise deletion before verifying it.
