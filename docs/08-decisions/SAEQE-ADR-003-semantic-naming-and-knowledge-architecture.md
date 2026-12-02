# SAEQE-ADR-003 — Semantic Naming and Knowledge Architecture

**Status:** ACCEPTED AS OWNER-DIRECTED CONCEPTUAL BASELINE  
**Date:** 2026-12-02  
**Decision owner:** Project owner  
**Supersedes:** None  
**Related:** SAEQE-DOC-SEM-0001, SAEQE-DOC-LEX-0001, SAEQE-DOC-KGM-0001

## Context

The System-of-Systems needs a consistent vocabulary for identity, flow, discovery, knowledge, evidence, storage, navigation and visual explanation. Existing engineering naming rules were too restrictive in treating metaphorical names as inherently unsuitable, while unrestricted metaphor use would create ambiguity in technical contracts.

## Decision

Adopt the controlled semantic vocabulary in `docs/10-semantic-architecture/CONTROLLED_LEXICON.md`:

- JARYAN = flow and orchestration.
- RISMAN = persistent continuity threadline.
- NAKH = atomic relation/thread.
- MADAR = bounded circuit/topology.
- QATRE = atomic knowledge/evidence item.
- KOLAF = curated bundle.
- ZANJIREH = ordered chain.
- MAKHZAN = governed repository/vault.
- MANBA = source/provenance origin.
- KAVAK = small explorer/scout.
- SHEED = light, explanation and insight.
- SAEQE = lightning, rapid recall and continuity.
- HAA-D-3 / HAD3 = accident and incident learning semantic family, with alias uncertainty retained.

Metaphors are permitted for registered product identities, capability families and architecture patterns. Functional identifiers remain explicit and testable (e.g. `source-record`, `incident-case`, `memory-record`, `workflow-run`). Existing repository slugs and histories are preserved.

## System boundary

SAEQE remains the federated integration host. EKTA and KAAVAAK remain separate knowledge systems. Constituent repositories retain independent source-of-truth, ownership and release lifecycles. No mass rename, consolidation, code migration or shared database is authorized by this decision.

## Consequences

- The semantic lexicon and repository-role registry become controlled navigation references.
- Forest, tree, graph and chain representations are complementary.
- Unknown aliases, empty repositories and legacy names remain explicitly unresolved.
- The naming standard must be updated to permit registered metaphors while prohibiting ambiguous technical identifiers.
- Automated registry validation is a subsequent implementation task; these documents do not claim a runtime resolver or graph database.

## Acceptance criteria

1. All terms have one definition and non-equivalences.
2. Repository roles preserve existing evidence and uncertainty.
3. IDs, paths and labels are separate concepts.
4. Existing repositories and histories remain independent.
5. Future renames require a migration map and link/test evidence.
