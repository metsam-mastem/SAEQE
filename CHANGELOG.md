# Changelog

All notable project changes are recorded here. Release numbering remains provisional until a release policy is ratified.

## [Unreleased] — 2026-12-02

### Added
- SAEQE-ADR-004 and the SAEQE Memory & Continuity architecture, reconciled against current ADR-003 and System-of-Systems boundaries.
- Memory Record JSON Schema v1.0, synthetic fixture, SQLite persistence library, scoped CRUD/search/export/delete, content-minimized audit and authorized context-packet assembly.
- Unit tests for scope isolation, validation, scope immutability, export, deletion and context packet filtering.
- Owner-approved SAEQE-ADR-001: SAEQE is the sole chosen product identity; NEXUS-origin capabilities are integrated domains within one platform.
- Unified migration gates, source provenance rules, bounded-context ownership and acceptance criteria.
- Four editable lightning-entity 10-state SVG sheets (exploratory, not approved).
- Proposed entity runtime contract v1.0 and JSON Schema draft 2020-12.
- Engineering Standards Library: repository addressing, software naming and packaging, technical writing, ASD-STE100 Issue 9 implementation guidance, review checklist and standards source register. The ASD material is original explanatory guidance; no full official standard or dictionary is republished.

### Merged
- PR #13 — visual state sheets, runtime contract and voice proof plan; 8bcd8b1b6ec4799322c6ab7e8bbd92b9f7bf970e.
- PR #14 — entity envelope JSON Schema; 8776a6ce7d758bb557a1632cd2fd50125f6f0bd2.
- PR #15 — delivery register/context/roadmap synchronization; b904c006eedd01d6dd9f9d39712824d260c71fcb.
- PR #16 — record PR #15 and CI evidence; 84c49b93a977322e082c821f03f20ba89a4bbc15.
- PR #17 — ratify SAEQE as the unified platform identity; 0be0ea36fbb96b39201b572a86761edb9acf7e11.

### Validation
- Runs #46832156912, #46832294264 and #46832472913 passed.
- Latest recorded main workflow run #46832518810 succeeded before the current documentation PR.
- Entity schema remains a proposed interface; entity runtime validation and integration tests remain outstanding.
- Memory schema and SQLite library are implemented in a PR branch; CI and production authorization integration remain pending.
- PR #17 is a strategic decision record only; no NEXUS source code, data, assets, credentials, runtime or deployment are claimed as migrated.
- Standards documentation PR #25 is open for review. New automated STE dictionary checking, metadata linting and package/build pipelines are not yet implemented.

### Outstanding
- Locate and inventory the authoritative NEXUS source repository and create a capability migration ledger.
- Owner ratification of the proposed lightning roster and creative canon (separate decision).
- Complete final icon/poster exports, motion samples, voice renders, schema validator and asset metadata.
- Memory HTTP API, trusted identity integration, backup-aware deletion, encryption, retention and pilot validation remain outstanding.
- Review and approve the Engineering Standards Library; implement metadata, identifier and packaging validators in CI.

### Notes
- No production application, voice model, DSP implementation, recorded voice sample or runtime audio engine has been implemented.
- Concept SVG assets and specifications are exploratory, not approved public brand assets.
- Historical SAEQE–NEXUS integration branches remain preserved; PR #1 is closed unmerged and must not be used as a bulk merge mechanism.
