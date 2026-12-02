# SAEQE Unified Identity & Platform Decision

**Decision ID:** SAEQE-ADR-001  
**Date:** 2026-12-02  
**Status:** OWNER-APPROVED STRATEGIC DIRECTION — implementation and migration pending  
**Approver:** Project owner, explicit confirmation in conversation on 2026-12-02

## Decision

**SAEQE is the single chosen name, public identity, product, platform and governance authority.** NEXUS is not a second brand or standalone product in the target state. Its concepts and capabilities are to be absorbed into SAEQE as first-class internal domains, with no user-facing split between two products.

The owner's instruction authorizes complete product and architectural unification from end to end. It does not mean a monolithic codebase or unrestricted data access. The implementation remains modular, versioned, auditable and secure.

## Unified target

SAEQE incorporates the capabilities previously described across both initiatives:

1. Human identity, consent, workspaces, projects and access scopes.
2. Persistent context, memory, knowledge graph, retrieval, provenance, correction, export and deletion.
3. Agent/persona identity, profiles, sessions, interaction state and execution lifecycle (NEXUS-origin capability domain).
4. Multi-model orchestration, tool/plugin adapters, workflows, budgets and capability registry.
5. Learning, coaching, planning, task execution, reflection and evaluation.
6. Communication channels and experience adapters, governed by SAEQE policy.
7. Policy engine, human approvals, audit, safety, privacy and data lifecycle.
8. Unified experience shell, API contracts, developer platform and extensibility.

All domains belong to the SAEQE product identity and roadmap. Historical NEXUS terminology may remain in internal migration notes and provenance, but must not create a competing product identity.

## Architecture rules

- One SAEQE identity, product, roadmap, governance model and release process.
- Modular bounded contexts; domain ownership and APIs/events are explicit.
- Canonical human identity, consent, workspace/project scope, memory provenance, policy and audit are SAEQE platform responsibilities.
- Agent/persona runtime, sessions, behavior profiles and channel experiences become integrated SAEQE domains.
- No direct cross-domain database coupling; use versioned contracts and owned data stores/read models.
- Agents receive only scoped context and typed capabilities; persona identity never grants authority.
- External side effects require policy checks and action-specific approval. No default unrestricted autonomy.
- Revocation, correction, export and deletion propagate to derived indexes, embeddings, caches and connected processors under a documented lifecycle.
- No secrets, private chat exports, personal data or credentials in Git.
- Preserve historical commits and branches; do not force-push or rewrite history.

## Migration policy

The strategic integration is approved. Repository migration is a separate engineering execution sequence:

1. Inventory all NEXUS repositories, branches, releases, code, assets, dependencies, licenses, data stores, secrets and deployment assumptions.
2. Classify each item: adopt, adapt, replace, archive, or reject; record source commit and provenance.
3. Map each accepted capability to a SAEQE bounded context and acceptance tests.
4. Port in small reviewable pull requests onto fresh branches from current SAEQE main. Never merge stale divergent branches wholesale.
5. Run dependency, security, license, privacy, schema and regression checks.
6. Retain source history/provenance and a migration ledger. Do not copy secrets or personal data.
7. Retire NEXUS as a standalone product identity only after migration evidence and owner review; preserve its repository as historical source/archive unless a separate repository disposition is approved.

## Delivery gates

- **G0 — Inventory:** locate and inspect the authoritative NEXUS source repository and all relevant branches.
- **G1 — Architecture:** approve bounded contexts, contracts, data ownership and threat model.
- **G2 — Contracts:** schema validation and contract tests for identity, consent, agent/persona, sessions, memory, tool invocation, policy, approvals and audit.
- **G3 — Vertical slice:** one user/workspace, one agent persona, one model adapter, one internal capability, scoped memory, policy gate and auditable session.
- **G4 — Channels:** one channel adapter after secret management, consent, webhook verification, approval and audit gates pass.
- **G5 — Migration completion:** all accepted capabilities mapped, tested and tracked; deferred/rejected items documented.
- **G6 — Release:** operational, privacy, security, backup/restore and rollback evidence.

## What this decision does and does not mean

**Approved now:** SAEQE as the sole chosen identity/name; complete strategic unification of SAEQE and NEXUS capabilities under one platform, roadmap and governance; modular integration and staged migration.

**Not claimed as completed:** source-code transfer, repository merge, database migration, production runtime, deployed channels, imported personal data, credential migration, passing tests or production release.

**Not authorized:** copying secrets, private user data or third-party assets without rights; disabling security boundaries; destructive deletion of historical repositories or branches; unreviewed force-pushes.

## Acceptance and evidence

- [x] Owner selected SAEQE as the single chosen identity and approved complete strategic unification (2026-12-02).
- [x] NEXUS defined as integrated capability domains, not a competing product identity.
- [x] Modular architecture, governance, privacy and migration gates specified.
- [ ] Authoritative NEXUS repository located and inventoried.
- [ ] Capability-by-capability migration ledger completed.
- [ ] Contracts, threat model, implementation and tests completed.
- [ ] Production release and migration acceptance verified.

## Provenance

The historical SAEQE branches `decision/saeqe-nexus-platform-integration` and `decision/saeqe-nexus-platform-integration-v2` are retained as historical design records. The old PR #1 is closed and unmerged; it is not the migration mechanism. A fresh implementation sequence must be based on current `main`.

