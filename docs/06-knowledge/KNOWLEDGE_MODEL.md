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
- Context packet: session handoff record.
- Asset: design, code, document, or media artifact.

## Required metadata (minimum)
- Stable ID
- Title
- Object type
- Project/workspace scope
- Status / epistemic label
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

## Future implementation
Consider JSON Schema for portable records and a relational store for transactional integrity. A graph index may be added only if relationship queries justify its operational cost.
