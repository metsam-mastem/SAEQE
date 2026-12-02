# SAEQE Memory & Continuity Integration Decision

**Decision ID:** SAEQE-ADR-002  
**Date:** 2026-12-02  
**Status:** OWNER-DIRECTED INTEGRATION — architecture baseline proposed; implementation pending  
**Scope:** Integrate MKP-derived memory architecture into SAEQE

## Context

SAEQE already defines a unified human–AI continuity platform with Core, Knowledge, Agents, Orchestration, Experience and Governance domains. A separate conceptual architecture named MKP (Meysam Knowledge Platform) was subsequently developed around global, project, session and reusable-knowledge memory scopes, with provenance, evidence, reconciliation and lifecycle controls.

A separate MKP product or repository would duplicate SAEQE's existing mission and create competing sources of truth.

## Decision

Integrate the useful MKP concepts as the **SAEQE Memory & Continuity** subsystem, owned jointly by SAEQE Core, SAEQE Knowledge and SAEQE Governance.

SAEQE remains the sole product identity, repository, roadmap and governance authority. “MKP” is retained only as design provenance in this decision and related migration notes. It is not approved as a public brand, separate product, independent database, or runtime.

## Accepted architecture

1. Four logical scopes: global profile; workspace/project; session; knowledge/evidence.
2. A cross-cutting evidence and governance control plane applies to every scope.
3. Reuse SAEQE's canonical Source, ContextItem, Decision, Task, ContextPacket and AuditEvent concepts.
4. Treat a memory record as a scoped and typed ContextItem, not as a duplicate independent store.
5. Keep source material distinct from extracted claims, generated summaries, hypotheses and recommendations.
6. Require provenance, epistemic status, temporal validity, version/supersession links and explicit lifecycle semantics.
7. Enforce project isolation, consent, least privilege, correction, export and deletion.
8. Build a minimal vertical slice before adopting vector databases, graph databases or autonomous multi-agent execution.

## Explicit non-goals

- Creating a second product or repository named MKP.
- Renaming SAEQE or changing its canonical identity.
- Importing all personal chat history or sensitive user data into Git.
- Treating model-generated content as verified truth.
- Creating four independent databases for four logical scopes.
- Claiming a production runtime, automated memory synchronization or tested deletion before implementation.

## Consequences

**Positive**
- Removes duplicated product direction and competing memory stores.
- Strengthens SAEQE's differentiator around trustworthy context continuity.
- Makes project handoffs and task resumption auditable.
- Provides a clear path from documentation to a small, testable product slice.
- Preserves provider neutrality and future local-first/hybrid deployment options.

**Costs and risks**
- Requires reconciliation of overlapping terms in the current data and architecture documents.
- Adds schema, retrieval, retention, authorization and evaluation work.
- Poorly designed global memory could leak information across projects.
- Overbuilding semantic retrieval or agent autonomy could delay the first commercial proof.

## Ownership and boundaries

- SAEQE Core owns identity, consent, workspace and project scopes.
- SAEQE Knowledge owns canonical records, sources, provenance, indexing and retrieval.
- SAEQE Agents owns session context and task-resumption interfaces.
- SAEQE Governance owns policy, approvals, audit, retention, export and deletion controls.
- SAEQE Experience owns user inspection, correction and consent surfaces.
- Orchestration may request context only through scoped, versioned interfaces.

No domain may bypass another domain's authorization or directly mutate another domain's owned data store.

## Delivery gates

- **G0 — Architecture:** reconcile terminology and approve the memory scope/record model.
- **G1 — Contract:** publish a versioned memory record schema and contract tests.
- **G2 — Persistence:** implement scoped relational records and provenance.
- **G3 — Retrieval:** implement authorized full-text retrieval and source-visible results.
- **G4 — Continuity:** generate versioned context packets and resume one task.
- **G5 — Lifecycle:** test correction, supersession, export and deletion propagation.
- **G6 — Pilot:** validate task-resumption value, retrieval quality, user trust, latency and cost.

## Approval boundary

The user explicitly requested the combination of MKP and SAEQE on 2026-12-02. This authorizes this scoped architecture integration and its documentation. It does not authorize destructive repository operations, import of private data, licensing assumptions, external account connections, or claims of production implementation.

## Acceptance

- [x] SAEQE identified as the canonical host product and repository.
- [x] MKP positioned as design provenance, not a parallel product.
- [x] Logical memory scopes and cross-cutting governance defined.
- [x] Existing SAEQE data concepts mapped to the memory subsystem.
- [ ] Owner review of this exact architecture baseline.
- [ ] Schema and contract tests implemented.
- [ ] Runtime, retrieval and lifecycle controls implemented and verified.
- [ ] MVP value validated with target users.

## Provenance

Derived from the MKP conceptual architecture drafted in conversation on 2026-12-02 and reconciled against SAEQE README, Project Charter, ADR-001, Architecture, Data Model, API Contracts, Context Continuity Protocol, Knowledge Model, Governance and Task Register.
