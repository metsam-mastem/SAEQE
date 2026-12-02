# Naming Migration and Conformance Register

**Document ID:** SAEQE-DOC-MIG-0001  
**Version:** 0.1.0  
**Status:** INITIAL MIGRATION PLAN — no bulk renames executed.

## 1. Migration policy

Preserve established repository slugs, commit history, external links and project-local namespaces. First align definitions, titles, navigation and registries; then propose path changes only where measurable benefit outweighs compatibility risk. Every migration requires an old-to-new map, redirect strategy, link audit, rollback plan and evidence.

## 2. Owner-directed semantic assignments

| Existing name | Canonical meaning | Action | Status |
|---|---|---|---|
| SAEQE | Lightning; rapid recall, continuity and governed repository access | Retain product/repository identity; define semantic role in platform docs | CONFIRMED |
| JARYAN | Flow and orchestration | Reserve semantic family; reconcile exact accessible repository and canonical slug | UNVERIFIED_REPOSITORY |
| KAAVAAK | Small explorer/scout; aviation/aerospace knowledge atlas | Retain exact repository slug; add scouting/discovery terminology where accurate | CONFIRMED_ROLE |
| SHEED | Light, illumination and insight | Reserve for visualisation/explanation/observability; inspect empty repository before implementation | RESERVED_NOT_IMPLEMENTED |
| HAA-D-3 | Accident and incident learning | Preserve slug; reconcile legacy README title and content; add incident taxonomy only after audit | OWNER_DIRECTED_MAPPING |
| HAD3 | Alternate spelling / semantic alias for accident family | Record as alias candidate; do not create a second system without repository evidence | UNKNOWN_ALIAS |
| EKTA | General engineering atlas | Retain independent knowledge-system boundary | CONFIRMED_ROLE |
| SSG / repository 4 | Symbolic systems grammar and graph model | Retain graph/semantic infrastructure role | PRELIMINARY_ROLE |

## 3. Repository inventory hygiene

The current 25-repository register is an initial connected-account snapshot. Recheck visibility, branches, default branch, recent commits, tags, releases, issues, pull requests, license, CI, security, dependencies, deployments and data classification before marking any repository fully audited. Empty repositories remain UNCLASSIFIED/INCUBATING until a charter and owner are established.

## 4. Legacy terminology handling

- Keep historical labels in a provenance note; do not erase them.
- Use `legacy_name` and `canonical_name` fields in machine-readable migration records.
- A semantic mapping is not a legal name change, repository rename or acronym expansion.
- HAA-D-3's “Neural Odyssey” wording is recorded as legacy metadata pending content audit.
- JARYAN/JRYAN spelling variants and the memory-referenced `eemeysam-bot/jaryan-v8` remain unresolved until live repository evidence is obtained.

## 5. Completion gates

A migration is complete only when: inventory is complete; owner and target meaning are recorded; references are mapped; compatibility is preserved; tests pass; docs and registries agree; and a reviewed change is merged. Until then use PROPOSED, RESERVED, UNKNOWN or BLOCKED rather than DONE.
