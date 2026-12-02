# SAEQE-ADR-004 — Memory & Continuity Integration

**Date:** 2026-12-02  
**Status:** ACCEPTED FOR IMPLEMENTATION · production deployment gates remain open  
**Decision owner:** Repository owner  
**Supersedes:** Proposed integration recorded in historical PR #19; that PR is not the canonical merge path.

## Context

SAEQE's current main branch now includes the System-of-Systems baseline (ADR-002/PR #20) and the controlled semantic architecture (ADR-003). The earlier MKP-derived memory PR #19 was based on an older main and became non-mergeable. Its architecture must be reconciled with current SAEQE boundaries rather than merged wholesale.

## Decision

Adopt **SAEQE Memory & Continuity** as a cross-domain capability within SAEQE. SAEQE remains the only product identity, repository, roadmap and governance authority. MKP is design provenance only: no parallel product, repository or independent database is created.

## Architecture

1. Four logical memory scopes: global, workspace/project, session, and reusable knowledge/evidence. Workspace and project remain distinct authorization scopes in the implementation.
2. Cross-cutting provenance, epistemic status, lifecycle, policy, audit and data lifecycle controls apply to all scopes.
3. Reuse ContextItem as the canonical typed envelope. A memory record is a ContextItem selected for continuity use, not a second canonical record store.
4. Preserve source material separately from extracted claims, summaries, hypotheses and generated content.
5. Use exact-scope authorization; no wildcard access and no implicit cross-project sharing.
6. Keep provider adapters replaceable. Start with SQLite and literal search; introduce vector/graph infrastructure only after evaluation proves value.
7. Deliver a testable local vertical slice before HTTP API, multi-user tenancy or autonomous agent execution.

## Implemented in this change set

- Portable Memory Record JSON Schema v1.0 and fixture.
- Python SQLite library with create/read/update, exact-scope search, export, delete and content-minimized audit events.
- Persistent context-packet snapshots with exact-scope retrieval and invalidation on source update/delete.
- Atomic supersession preserving old records and linking replacements through provenance and typed relations.
- MemoryPrincipal, ScopeAuthorizer protocol and MemoryService facade for trusted scope resolution; authentication/token verification remains host-owned.
- Positive and negative tests for validation, cross-project isolation, scope immutability and lifecycle operations.
- CI checks for Python unit tests, JSON Schema validity/format assertions, Markdown links and SVG XML.

## Explicit non-goals

- No separate MKP product or data store.
- No import of private chat history, credentials or sensitive personal data.
- No claim of production-grade authentication, encryption, multi-tenancy, HTTP API, backup/restore or deletion propagation.
- No autonomous external side effects or tool execution.
- No semantic/vector/graph index before evaluation.

## Consequences

**Positive:** one canonical product, less duplicated infrastructure, portable records, a testable persistence base, explicit project isolation, auditable operations.

**Trade-offs:** SQLite is local/single-process; trusted authorization must be supplied by a future host; operational privacy controls remain incomplete; literal search is less capable than semantic retrieval.

## Acceptance and gates

- [x] SAEQE remains the sole product identity.
- [x] Current SoS and semantic architecture boundaries preserved.
- [x] Scope semantics and ContextItem relationship documented.
- [x] Local SQLite persistence slice implemented.
- [x] Unit tests authored for authorization, persisted context packets, local invalidation, supersession and the service authorization boundary.
- [ ] CI passes on the current PR head.
- [ ] API authentication/authorization integration implemented and tested.
- [x] Local context packet assembly, persistence and source-change invalidation implemented.
- [ ] Agent/session task-resumption state machine implemented.
- [ ] Backup-aware deletion, retention, encryption and operational review completed.
- [ ] Pilot validates task-resumption and retrieval value.

## Provenance

Derived from the owner's explicit instruction to combine the MKP memory architecture with SAEQE on 2026-12-02, reconciled against current SAEQE main including ADR-003 and the System-of-Systems boundary.
