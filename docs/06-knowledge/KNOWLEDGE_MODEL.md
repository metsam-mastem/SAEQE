# SAEQE Knowledge Model — Initial Taxonomy

**Status:** PROPOSED  
**Revision:** 0.2.0

## Knowledge object classes
- Principle: durable rule or value.
- Definition: agreed meaning of a term.
- Requirement: verifiable product or system need.
- Decision: approved choice with rationale.
- Hypothesis: claim awaiting validation.
- Source: external or user-provided evidence.
- Fact: claim supported by traceable evidence and a defined validity context.
- Preference: user-controlled stable preference, subject to consent and privacy policy.
- Note: unstructured working information.
- Goal: intended outcome.
- Task: actionable unit of work.
- Risk: uncertain event with potential impact.
- Experiment: test designed to reduce uncertainty.
- Context packet: versioned session handoff record.
- Asset: design, code, document, or media artifact.

## Logical memory scopes
- Global: user-controlled preferences and stable working context.
- Workspace: shared context explicitly authorized within a workspace.
- Project: project-specific decisions, requirements, architecture and task state.
- Session: bounded working context and task-resumption state.
- Knowledge/evidence: reusable references, tested procedures and lessons.

These are logical scopes and authorization boundaries, not separate product databases. Evidence, provenance and lifecycle controls apply to all scopes.

## Required metadata (minimum)
- Stable ID
- Title
- Object type / record type
- Workspace/project/session scope and scope identifier
- Epistemic status: confirmed, proposed, assumption, unknown, blocked or superseded
- Lifecycle status: active, superseded, archived or tombstoned
- Created and updated timestamps
- Source/provenance references and observation timestamps
- Validity interval where time-sensitive
- Confidence and limitations where meaningful
- Owner or responsible actor where applicable
- Related object IDs
- Version or supersession reference

## Relationship vocabulary
- supports
- contradicts
- depends_on
- derived_from
- implements
- validates
- supersedes
- belongs_to
- blocks
- relates_to

## Integrity constraints
- A generated summary must link to its source records and identify itself as generated.
- A decision must not be inferred from a discussion alone.
- A hypothesis must not become a requirement without an explicit decision.
- Deleted and superseded records must not silently reappear in retrieval.
- Cross-project relationships and retrieval require explicit authorization.
- Conflicting sources should be represented, not flattened into a fabricated consensus.
- User-confirmed records and independently verified records must remain distinguishable.
- Confidence scores must have documented semantics; they are not substitutes for provenance.

## Canonical representation
Use the SAEQE ContextItem as the canonical typed record envelope. A memory record is a scoped ContextItem selected for continuity/retrieval use, not a duplicate data entity. Sources remain separate, and ContextPackets reference the records used to assemble a session handoff.

## Future implementation
Use the proposed [Memory Record JSON Schema v1.0](../03-architecture/schemas/memory-record-1.0.schema.json) as a portable contract candidate. Consider a relational store for transactional integrity and full-text search first. Add vector or graph indexes only if measured retrieval needs justify their operational cost.
