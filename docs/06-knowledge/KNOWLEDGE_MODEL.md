# SAEQE Knowledge Model — Initial Taxonomy

**Status:** PROPOSED

## Knowledge object classes
- Principle: durable rule or value.
- Definition: agreed meaning of a term.
- Requirement: verifiable product or system need.
- Decision: approved choice with rationale.
- Hypothesis: claim awaiting validation.
- Source: external or user-provided evidence.
- Note: unstructured working information.
- Goal: intended outcome.
- Task: actionable unit of work.
- Risk: uncertain event with potential impact.
- Experiment: test designed to reduce uncertainty.
- Context packet: versioned session handoff record with source record IDs and next action.
- Memory ContextItem: typed, scoped record selected for continuity retrieval; not a second canonical entity.
- Asset: design, code, document, or media artifact.

## Required metadata (minimum)
- Stable ID
- Title
- Object type
- Project/workspace scope
- Exact scope kind and scope ID
- Separate epistemic and lifecycle labels
- Created and updated timestamps
- Source/provenance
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
- A generated summary must link to its source records.
- A decision must not be inferred from a discussion alone.
- A hypothesis must not become a requirement without an explicit decision.
- Deleted and superseded records must not silently reappear in retrieval.
- Cross-project relationships require explicit authorization.
- Conflicting sources should be represented, not flattened into a fabricated consensus.

## Memory & Continuity implementation baseline
The portable contract is [Memory Record JSON Schema v1.0](../03-architecture/schemas/memory-record-1.0.schema.json). The local Python slice uses SQLite, exact-scope grants, provenance, active-record text search, export, delete, audit metadata and context-packet assembly. A memory record is a scoped ContextItem; do not create a second canonical record store.

## Future implementation
Add authenticated Core authorization, API contracts, persistent context packets, source ingestion, correction/supersession workflows, retention, encryption, backup/restore and deletion propagation. A graph or vector index may be added only if measured evaluation justifies its operational cost.
