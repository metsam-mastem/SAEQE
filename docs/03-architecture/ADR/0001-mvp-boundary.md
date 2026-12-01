# ADR-0001: Keep the First MVP Focused on Context Continuity

- **Status:** PROPOSED
- **Date:** 2026-12-02
- **Decision owner:** Project owner
- **Scope:** Initial product slice

## Context
SAEQE's vision includes memory, coaching, learning, multi-agent orchestration, integrations, and execution. Implementing all domains at once would create a broad, costly, difficult-to-validate system.

## Options
1. Build the full ecosystem immediately.
2. Build a context capture, retrieval, decision, and handoff workflow first.
3. Build a branded AI persona/chat experience first.

## Recommendation
Option 2: validate a narrow context-continuity workflow before expanding to coaching, agents, and external integrations.

## Rationale
- Tests the central differentiation hypothesis.
- Can be evaluated with synthetic data.
- Requires fewer integrations and less operational complexity.
- Produces measurable retrieval and task-resumption outcomes.
- Establishes data/provenance foundations needed by later capabilities.

## Consequences
- The first MVP will not represent the entire SAEQE vision.
- Character, advanced orchestration, and broad integrations remain deferred.
- Product discovery must still validate that context loss is a sufficiently valuable problem.

## Approval
Not approved until the project owner explicitly ratifies this ADR.
