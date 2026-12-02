# SAEQE Memory & Continuity Architecture

**Document ID:** SAEQE-ARCH-MEM-001  
**Status:** IMPLEMENTED LOCAL PERSISTENCE SLICE · HTTP/API and multi-user authorization NOT IMPLEMENTED  
**Revision:** 1.0.0  
**Owner domains:** Core, Knowledge, Agents, Governance, Experience

## 1. Purpose

Provide portable, evidence-linked continuity across user, workspace/project, session and reusable knowledge contexts. SAEQE is the product and governance authority. MKP is historical design provenance only.

## 2. Bounded-context ownership

| Domain | Owns | Must not |
|---|---|---|
| Core | Identity, workspace/project identity, consent and scope grants | Expose records without an authorization decision |
| Knowledge | ContextItem envelope, Source provenance, validation, indexing and retrieval | Convert generated claims into confirmed facts |
| Agents | Session references and task-resumption requests | Grant themselves scope access or tool permissions |
| Governance | Policy, audit, retention, correction, export and deletion rules | Treat audit metadata as a substitute for deletion |
| Experience | Inspect, correct, export and delete user-facing flows | Hide generated status or provenance |
| Orchestration | Provider-neutral context requests | Bypass scope checks or treat retrieved text as instructions |

## 3. Logical scopes

Scopes are access partitions, not separate products or databases.

- global: user-authorized profile/preferences. Requires an explicit user-level grant.
- workspace: records visible only within one workspace.
- project: records visible only within one project.
- session: transient/session-specific context.
- knowledge: reusable knowledge records. Cross-project use still requires explicit grants; this label is not a wildcard.

Every record has exactly one owning scope. Cross-scope reuse is represented by relations or explicit derived records with provenance, never by silently moving a record.

## 4. Canonical record model

A memory record is a typed, scoped ContextItem selected for continuity use; it is not a competing canonical store. The portable contract is [Memory Record JSON Schema v1.0](schemas/memory-record-1.0.schema.json).

Required concepts:
- Stable record_id, record_type, scope and statement.
- epistemic_status (what is known) separate from lifecycle_status (whether it is active).
- At least one provenance item with source type, source ID and observation time.
- Creation/update timestamps and optional validity interval.
- Optional confidence, limitations, typed relations and supersession.
- Generated-content marker and input record IDs when content is model/tool generated.

A generated summary is never a replacement for its sources. A conversation summary is not a user-confirmed statement unless the source supports that status.

## 5. Runtime slice delivered

The initial Python package at src/saeqe_memory/ provides:
- SQLite persistence and deterministic initialization.
- Record shape and enum validation.
- Explicit exact-scope grants on create, read, search, export and delete.
- MemoryService facade that resolves grants through a ScopeAuthorizer from a trusted MemoryPrincipal; callers do not pass arbitrary scope sets.
- Immutable record ownership scope (moving scope requires a new record).
- Active-record text search bounded to authorized scopes.
- Content-minimized audit events for create/update/delete/supersede.
- Authorized JSON-compatible record export.
- Persistent context-packet snapshots with exact-scope read authorization.
- Atomic record supersession with provenance links; invalidate stored snapshots when a source record is updated, superseded or deleted.

This is a local library primitive only. It is not an HTTP service, identity provider, multi-tenant production database, encrypted vault, sync engine, vector search service or full retention/deletion orchestrator. The MemoryService expects a principal created by a trusted host authentication layer and resolves grants through a Core-backed ScopeAuthorizer. The package does not implement login, token verification or session authentication.

## 6. Security and privacy invariants

1. Deny by default: absent exact scope grant means no access.
2. Global scope is not automatically visible to every project.
3. No wildcard or implicit parent-to-child grant is implemented.
4. Record ownership scope is immutable.
5. Search and export filter inside the persistence boundary.
6. Audit events contain identifiers and action metadata, not record content.
7. Imported text and model outputs are untrusted data.
8. No credentials, private chat dumps or secrets belong in fixtures or repository files.
9. Deletion from SQLite does not prove deletion from backups, exports or future indexes; production deletion needs a separately tested propagation contract.

## 7. Retrieval and reconciliation policy

The current runtime implements scoped literal substring search only. It does not rank by semantic similarity, recency decay, confidence or source quality. Retrieval results must be treated as candidate context and checked for scope authorization, lifecycle status, epistemic status, provenance completeness, validity interval, supersession and contradiction relations.

Vector/graph indexes are deferred until an evaluation set demonstrates measurable value over relational/full-text retrieval.

## 8. API boundary (not yet implemented)

The future API may expose versioned operations for record create/read/search/correct/export/delete and context-packet assembly. Every request must carry authenticated actor context; the server resolves grants and passes only exact authorized scopes to the store. Never accept caller-supplied scope grants as proof of identity.

## 9. Delivery gates

| Gate | Exit evidence | Status |
|---|---|---|
| G0 Architecture | Domain ownership, scope semantics and canonical envelope | COMPLETE |
| G1 Contract | JSON Schema, fixtures and validation tests | IN PROGRESS until CI passes |
| G2 Persistence | SQLite create/read/update/delete/export slice | IMPLEMENTED; CI pending |
| G3 Authorization | Exact-scope positive/negative tests | IMPLEMENTED in local library; production identity integration pending |
| G4 Retrieval | Authorized text search and source-visible results | BASIC SLICE IMPLEMENTED |
| G5 Continuity | Persisted context packets, source membership and task handoff | LOCAL SLICE IMPLEMENTED; task-resumption state machine NOT IMPLEMENTED |
| G6 Lifecycle | Correction/supersession, local packet invalidation, backup-aware deletion and retention tests | LOCAL SUPERSESSION / INVALIDATION IMPLEMENTED; backup-aware deletion NOT IMPLEMENTED |
| G7 Pilot | User testing, retrieval quality, latency, cost and trust measures | NOT STARTED |

## 10. Known limitations

- SQLite is suitable for a local single-process demonstrator, not concurrent multi-tenant deployment.
- No encryption-at-rest or key-management mechanism is provided.
- No login/token verification, HTTP API, sync, backup, restore, retention scheduler or external deletion propagation is provided.
- Audit diagnostics are an internal method and must not be exposed unauthenticated.
- Search currently matches the statement field, not body or embeddings.
- Schema format assertions are checked by CI with a format checker; the runtime validates core shape and timestamps.

## 11. Verification

Run the repository's documented test command:

~~~bash
PYTHONPATH=src python -m unittest discover -s tests -v
~~~

The CI workflow additionally validates every JSON Schema, the valid fixture, a negative unknown-field case, Markdown local links and SVG XML.
