## Unreleased

- Merged safe SAEQE entity HTML rendering (PR #60; 83 tests) and SVG safety/accessibility gates (PR #59).

- Added safe entity-envelope-to-HTML rendering with fixed SVG asset allowlists, escaped text, live-region semantics and reduced-motion static fallback.
- Hardened entity-envelope validation against malformed unhashable identity/state/modality values.
- Added SVG accessibility, external-reference safety, reduced-motion and asset-manifest integrity gates.

All notable project changes are recorded here. Release numbering remains provisional until a release policy is ratified.

## [Unreleased] — 2026-12-02
### Added
- ASD-STE100 Issue 9 53-rule learning map: original concise paraphrases of all 53 writing rules and eight general recommendations, with scope boundaries and review workflow. It does not reproduce the official dictionary or normative text.
- Engineering Standards Library: repository addressing, software naming and packaging, technical writing, ASD-STE100 Issue 9 implementation handbook, review checklist and standards source register.
- Machine-readable package manifest JSON Schema v1.0 and synthetic example.
- Automated engineering-standards validation for lowercase paths, unique document IDs, schema validity and negative fixtures; CI workflow integration.
- SAEQE-ADR-004 and the SAEQE Memory & Continuity architecture, reconciled against current ADR-003 and System-of-Systems boundaries.
- Memory Record JSON Schema v1.0, synthetic fixture, SQLite persistence library, scoped CRUD/search/export/delete, content-minimized audit and authorized context-packet assembly.
- Unit tests for scope isolation, validation, scope immutability, export, deletion and context packet filtering.
- Owner-approved SAEQE-ADR-001: SAEQE is the sole chosen product identity; NEXUS-origin capabilities are integrated domains within one platform.
- Unified migration gates, source provenance rules, bounded-context ownership and acceptance criteria.
- Four editable lightning-entity 10-state SVG sheets (exploratory, not approved).
- Proposed entity runtime contract v1.0 and JSON Schema draft 2020-12.

### Merged
- PR #13 — visual state sheets, runtime contract and voice proof plan; 8bcd8b1b6ec4799322c6ab7e8bbd92b9f7bf970e.
- PR #14 — entity envelope JSON Schema; 8776a6ce7d758bb557a1632cd2fd50125f6f0bd2.
- PR #15 — delivery register/context/roadmap synchronization; b904c006eedd01d6dd9f9d39712824d260c71fcb.
- PR #16 — record PR #15 and CI evidence; 84c49b93a977322e082c821f03f20ba89a4bbc15.
- PR #17 — ratify SAEQE as the unified platform identity; 0be0ea36fbb96b39201b572a86761edb9acf7e11.
- PR #24 — integrate SAEQE Memory & Continuity local vertical slice; merge 5e4f5528008d93f47e64c7157e9c1ae4f5ea7887.
- PR #26 — persist context packets, invalidate stale local snapshots and add atomic memory supersession; merge 572cb85218d5899f7f29e15254531ed995746f29.
- PR #28 — add MemoryPrincipal, ScopeAuthorizer protocol and MemoryService application boundary; merge 08741d22e88c4ae1890f5441c771ea906af2c2d3.
- PR #29 — add engineering standards library, package manifest schema/example and CI validators; merge bde3665f7f1ec9bc2f898f85bed083ddccf37280.

### Validation
- PR #31 merged at a261d3e89e9585a1166eac724ca6094387a234d9; GitHub Actions run #46851270887 passed all checks for the rule map and navigation.
- Engineering standards PR #29 merged at bde3665f7f1ec9bc2f898f85bed083ddccf37280. Final-head GitHub Actions run #46850701009 passed: memory unit tests, Markdown links, SVG XML, JSON Schemas, unique standards document IDs, lowercase path checks, package manifest schema/example and negative fixtures.
- Runs #46832156912, #46832294264 and #46832472913 passed.
- Latest recorded main workflow run #46832518810 succeeded.
- Entity schema remains a proposed interface; entity runtime validation and integration tests remain outstanding.
- Memory schema and SQLite library merged via PR #24; run #46848902618 passed (10 unit tests).
- Persistent context packets and atomic supersession merged via PR #26; run #46849369730 passed (13 unit tests, 85 local links, 11 SVG assets, 2 JSON Schemas).
- Trusted-principal service boundary merged via PR #28; run #46849747930 passed (16 unit tests, 85 local links, 11 SVG assets, 2 JSON Schemas). Core authentication and HTTP API remain outstanding.
- PR #17 is a strategic decision record only; no NEXUS source code, data, assets, credentials, runtime or deployment are claimed as migrated.

### Outstanding
- Owner ratification of the proposed Engineering Standards Library baseline remains pending. PR #25 is closed as superseded by PR #29. No ASD certification or conformity claim is made.
- Locate and inventory the authoritative NEXUS source repository and create a capability migration ledger.
- Owner ratification of the proposed lightning roster and creative canon (separate decision).
- Complete final icon/poster exports, motion samples, voice renders, schema validator and asset metadata.
- Memory HTTP API, trusted identity integration, backup-aware deletion, encryption, retention and pilot validation remain outstanding.
- Historical PR #19 closed as superseded by PR #24; the historical branch remains preserved.

### Notes
- No production application, voice model, DSP implementation, recorded voice sample or runtime audio engine has been implemented.
- Concept SVG assets and specifications are exploratory, not approved public brand assets.
- Historical SAEQE–NEXUS integration branches remain preserved; PR #1 is closed unmerged and must not be used as a bulk merge mechanism.

## 2026-12-02 — Memory API and data lifecycle
- Added authenticated scoped Memory API resource-server boundary (PR #38; CI #46853412723).
- Added encrypted SQLite backup/restore and guarded retention lifecycle primitives (PR #41 and PR #44; CI #46853885663 / #46854241400).
- Added NEXUS conversation-source architecture and migration ledger (PR #36; CI #46853011575).

## 2026-12-02 — NEXUS executable vertical slice
- Added scoped agent/persona registry, mission lifecycle, bounded memory capability, model adapter, authenticated HTTP routes and local application bootstrap (PR #46–#49).
- Made mission/session state transitions atomic (PR #47).
- Latest verification: CI #46855917838 passed 65 tests.

## 2026-12-02 — Entity presentation runtime
- Added entity-envelope v1.0 validation, host-owned state transitions, text-first modality degradation, reduced-motion behavior and tool-result provenance checks (PR #53; CI #46856729403, 76 tests).
