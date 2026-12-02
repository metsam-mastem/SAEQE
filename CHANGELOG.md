# Changelog

All notable project changes are recorded here. Release numbering remains provisional until a release policy is ratified.

## [Unreleased] — 2026-12-02
### Added
- Owner-approved SAEQE-ADR-001: SAEQE is the sole chosen product identity; NEXUS-origin capabilities are integrated domains within one platform.
- SAEQE-ADR-002 and Memory & Continuity architecture integrating MKP-derived logical scopes into existing SAEQE Core, Knowledge and Governance domains.
- Proposed Memory Record JSON Schema v1.0 as a portable contract candidate; runtime enforcement and contract tests remain pending.
- Four editable lightning-entity 10-state SVG sheets (exploratory, not approved).

### Changed
- README navigation and product-domain descriptions now identify Memory & Continuity as a cross-domain SAEQE capability, not a separate product.
- Architecture, data model, API contracts, security threat model, knowledge model, task register and roadmap aligned with the proposed memory scope and provenance model.
- WP-014 added for the memory architecture integration; the unified vertical slice now depends on WP-014.

### Merged
- PR #13 — visual state sheets, runtime contract and voice proof plan; 8bcd8b1b6ec4799322c6ab7e8bbd92b9f7bf970e.
- PR #14 — entity envelope JSON Schema; 8776a6ce7d758bb557a1632cd2fd50125f6f0bd2.
- PR #15 — delivery register/context/roadmap synchronization; b904c006eedd01d6dd9f9d39712824d260c71fcb.
- PR #16 — record PR #15 and CI evidence; 84c49b93a977322e082c821f03f20ba89a4bbc15.
- PR #17 — ratify SAEQE as the unified platform identity; 0be0ea36fbb96b39201b572a86761edb9acf7e11.

### Validation
- Runs #46832156912, #46832294264 and #46832472913 passed.
- Latest recorded main workflow run #46832518810 succeeded.
- The entity schema remains a proposed interface; runtime validation and integration tests remain unimplemented.
- The new memory schema is proposed and has not yet been validated by a schema test suite or runtime.
- The memory integration is a documentation/contract proposal; no database, API, retrieval engine, sync service or production privacy control is claimed.

### Outstanding
- Review SAEQE-ADR-002 and ratify the detailed memory architecture baseline.
- Add schema validation and contract tests.
- Locate and inventory the authoritative NEXUS source repository and create a capability migration ledger.
- Owner ratification of the proposed lightning roster and creative canon (separate decision).
- Complete final icon/poster exports, motion samples, voice renders, schema validator and asset metadata.
- Product discovery, customer evidence and first unified vertical-slice implementation.

### Notes
- No production application, voice model, DSP implementation, recorded voice sample or runtime audio engine has been implemented.
- Concept SVG assets and specifications are exploratory, not approved public brand assets.
- Historical SAEQE–NEXUS integration branches remain preserved; PR #1 is closed unmerged and must not be used as a bulk merge mechanism.
