# SAEQE Task Register

**Status:** ACTIVE · **Updated:** 2026-12-02

| ID | Priority | Status | Work item | Dependencies | Acceptance / evidence |
|---|---|---|---|---|---|
| WP-001 | P1 | VERIFIED | Project control center, lifecycle, roadmap and active context | None | PR #3 merged |
| WP-002 | P1 | VERIFIED | Lightning entity identity system | Owner creative direction | PR #2 merged; character canon approval tracked separately |
| WP-003 | P1 | BLOCKED | Ratify lightning canon and four archetypes | Owner creative review | Issue #7; this is separate from the SAEQE/NEXUS platform decision |
| WP-004 | P1 | APPROVED / IN PROGRESS | Unify SAEQE and NEXUS capabilities under the sole SAEQE identity | NEXUS source inventory and migration ledger | Owner approval captured in SAEQE-ADR-001; PR #17 merged; issue #8 updated |
| WP-005 | P1 | VERIFIED | Reconcile canonical naming-standard branch | Inspect branch diff | PR #5 merged; cleaned standard on main |
| WP-006 | P1 | VERIFIED | Repository quality automation | GitHub Actions | PR #13 run #46832156912 and PR #14 run #46832294264 passed; PR #15 run #46832472913 passed; latest main run #46832518810 succeeded |
| WP-007 | P2 | IN PROGRESS (draft icon and motion studies delivered) | Full visual asset production system | WP-003 | Four entity studies, four 10-state SVG sheets, four draft icon crops and four reduced-motion-aware SVG motion studies are on main. CI #46857828565 passed; SVG safety/accessibility/manifest gates merged in PR #59. Poster exports, visual review, provenance completion and owner canon approval remain |
| WP-008 | P2 | IN PROGRESS (four English POC renders; provider-neutral adapter contract implemented) | Voice proof-of-concept | WP-003; owner listening review; Persian-capable provider evaluation | Four completed English renders documented in `docs/04-brand/VOICE_POC_EVALUATION.md`; provider-neutral `AudioAdapter`/`SpeechRequest`/`SpeechResult` boundary and validation tests added in PR #63 (pending CI). Persian TTS candidates screened; tiny-ava selected for first benchmark in `docs/04-brand/PERSIAN_TTS_PROVIDER_RESEARCH.md`. No owner listening scores, actual Persian synthesis, approved voice canon or release audio assets yet |
| WP-009 | P2 | IN PROGRESS (envelope runtime + safe HTML renderer implemented) | Entity runtime/state contract | WP-003 owner canon ratification; WP-007/WP-008 audio and visual acceptance | PR #53 merged at `f359281d682d411d5e57db9bcd4597bc27f403a7`; CI #46856729403 passed 76 tests. Envelope v1.0 builder/validator, normalized intensity, neutral fallback, host-owned transitions, text-first degradation, reduced-motion state and tool-provenance disclosure implemented. PR #60 merged at `1cef334c16da9228083ae6ade747c66b880fc948`; CI #46858762019 passed 83 tests. Safe allowlisted HTML fragment renderer, escaped text, reduced-motion asset selection and malformed-input tests are implemented. Browser/device/assistive-technology review, audio synthesis and owner canon approval remain |
| WP-010 | P2 | READY | Select user segment and validate problem | Research plan | Interviews, evidence log, measurable product wedge, approved MVP criteria |
| WP-011 | P1 | IN PROGRESS (local vertical slice implemented; host integration pending) | Unified SAEQE vertical slice | WP-015; WP-016; WP-017; WP-023 | Local authenticated Memory API + NEXUS agent/mission API, one scoped agent/persona, provider-neutral model adapter, bounded memory.search capability, policy denial, atomic mission/session lifecycle and loopback bootstrap are on main. Actual Core issuer, configured model, production approval service, deployment and operational gates remain |
| WP-012 | P3 | DEFERRED | Add generated cinematic PNG to Git | Asset review and size policy | Optimized export, checksum, metadata, rights record |
| WP-013 | P1 | VERIFIED (conversation-source baseline) | NEXUS source inventory and migration ledger | Recent NEXUS founding conversation | Conversation source identified; founding configuration, ownership, migration disposition and unavailable artifact classes recorded in `NEXUS_CONVERSATION_SOURCE_MIGRATION_LEDGER.md`; no repository/code migration claimed |
| WP-014 | P1 | VERIFIED | SAEQE Memory & Continuity local vertical slice | ADR-004; schema; exact-scope security model | PR #24 / #26 / #28 merged; latest PR #28 merge 08741d22e88c4ae1890f5441c771ea906af2c2d3; CI #46849747930 passed (16 tests, 85 links, 11 SVG, 2 schemas). Production login/token verification and HTTP API remain separate |
| WP-015 | P1 | IN PROGRESS (resource-server slice implemented) | Core identity, scope authorization and authenticated Memory API | Trusted Core issuer integration and production key lifecycle | PR #38 merged at `88aa6ed6e9b7168a5a50196e272bd7c4c977f1eb`; CI #46853412723 passed (32 tests); HS256 issuer/audience/expiry validation, verified principal, exact signed grants and scoped WSGI endpoints implemented. External Core token issuer, revocation/key rotation, TLS deployment and rate limiting remain |
| WP-016 | P1 | VERIFIED (local persistence slice) | Session continuity and task-resumption runtime | WP-014 | PR #34 merged at `ae7a769b23b51df6ba08c049a26b082818c3483d`; CI run #46852093614 passed; versioned SQLite state machine, exact-scope checks and resumable next-action checkpoint implemented; authenticated host integration remains WP-015 |
| WP-017 | P1 | IN PROGRESS (local lifecycle controls implemented) | Production data lifecycle and privacy controls | Production key custody, live-store encryption, complete backup inventory and deployment policy | PR #41 merged at `39353a1ea20fae43409ce193ac2d310ac5eb4297` (CI #113, 38 tests): AES-256-GCM encrypted SQLite backup/restore. PR #44 merged at `ca4428df12cb7f1cfa15c082d1a91cd4236d4db9` (CI #117, 45 tests): scoped retention preview/dry-run, atomic version-checked deletion and local backup invalidation. Live DB encryption, KMS/rotation, off-site backup deletion, replicas/exports/caches and DR drill remain |
| WP-018 | P1 | BASELINE MERGED / RATIFICATION PENDING | Engineering standards library: addressing, naming, packaging and ASD-STE100 implementation guide | Owner ratification of proposed policy baseline | PR #29 merged at bde3665f7f1ec9bc2f898f85bed083ddccf37280; CI #46850701009 passed; six guides, package schema/example and automated checks on main |
| WP-019 | P2 | IN REVIEW | ASD-STE100 Issue 9 detailed learning map | Official Issue 9 source; technical/language review | Original paraphrase of 53 rules and 8 general recommendations; index linked; CI and expert review evidence required; dictionary/full official text excluded |
| WP-020 | P1 | VERIFIED | Semantic lexicon, knowledge forest, typed graph reference model and addressing baseline | SAEQE-ADR-003 / DEC-0009; owner-directed vocabulary | PR #23 merged at d9f25de3852f3b8efef0cb45f34a01d357021088; PR #27 merged at a8dff2eebe66e0fb0ddb6aebb7b3f45043a81465; CI #46850226583 passed; graph is reference-only, no graph runtime claimed |
| WP-021 | P1 | IN PROGRESS | Constituent identity and domain alignment: KAAVAAK, SHEED, HAA-D-3 | Federated SoS contracts and independent repo ownership | KAAVAAK PR #1 merged; SHEED PR #1 merged; HAA-D-3 PR #22 pending full Quality Gate; Blender 5 compatibility fix PR #23 in progress |
| WP-022 | P2 | BLOCKED | Verify canonical JARYAN repository and bind Flow identity to its source of truth | Accessible canonical repository URL and permissions | JARYAN is the controlled Flow concept; JRYAN/-JRYAN placeholders are not authoritative; do not create a duplicate until the canonical repository is verified |
| WP-023 | P1 | IN PROGRESS (local runtime slice implemented) | Implement NEXUS agent/persona runtime and authenticated platform adapter | WP-015; WP-016; ADR-005; federated contracts | PR #46 merged `2d03b3f4b248522513a56883556108f7aed3eba5`; PR #47 atomic transition fix merged `9671b8e3fb6bc2a445a231419f674c650efc2cf5`; PR #48 authenticated agent/mission API merged `ffd211a7ba6340b1c5ec8eea0250a23191e23bf6`; PR #49 local bootstrap merged `7e2c86d38edf68aa3fcaaff8e8b3214bb4b65ede`. CI #124/#126/#130 passed (59/62/65 tests). Actual Core issuer/approval integration, configured model provider, channel adapters, hardened deployment and end-to-end production pilot remain |

## Data lifecycle delivery (PR #41 / #44)
- PR #41 merged at `39353a1ea20fae43409ce193ac2d310ac5eb4297`; CI #46853885663 passed 38 tests. Added AES-256-GCM encrypted SQLite snapshot creation, integrity verification and atomic restore.
- PR #44 merged at `ca4428df12cb7f1cfa15c082d1a91cd4236d4db9`; CI #46854241400 passed 45 tests. Added explicit retention rules, dry-run, backup invalidation guard, atomic conditional deletion and local snapshot invalidation.
- Production completion is not claimed: primary DB encryption, KMS/HSM key custody/rotation, all off-site copies, replicas, exports/caches and disaster recovery remain open.

## Authenticated Memory API delivery (PR #38)
- Added HS256 Core-token verification with issuer/audience/time/subject checks and exact signed scope grants.
- Added a dependency-free WSGI resource server for scoped memory CRUD, search, export and context packets.
- Added negative tests for missing, forged, expired and wrong-audience tokens, duplicate grants and cross-scope writes.
- PR #38 merged at `88aa6ed6e9b7168a5a50196e272bd7c4c977f1eb`; CI #46853412723 passed (32 tests).
- This is not a login provider: a trusted Core issuer must mint tokens. Production revocation, key rotation/JWKS, TLS deployment, rate limiting and operational monitoring remain.

## Entity presentation runtime delivery (PR #53)\n- PR #53 merged at `f359281d682d411d5e57db9bcd4597bc27f403a7`; CI #46856729403 passed 76 tests.\n- Implemented validated entity-envelope v1.0, intensity normalization, neutral fallbacks, host-owned state transitions, text-first audio/visual degradation, reduced-motion state and tool provenance disclosure.\n- This is not an audio synthesizer, visual renderer or creative canon approval. WP-003, WP-007 and WP-008 remain active.\n\n## NEXUS runtime and unified vertical slice delivery
- PR #46 merged at `2d03b3f4b248522513a56883556108f7aed3eba5`: scoped agent/persona registry, mission lifecycle, provider-neutral model adapter, bounded memory.search capability and content-minimized mission events.
- PR #47 merged at `9671b8e3fb6bc2a445a231419f674c650efc2cf5`: mission and linked session transitions now commit atomically; CI #46855191822 passed 59 tests.
- PR #48 merged at `ffd211a7ba6340b1c5ec8eea0250a23191e23bf6`: authenticated NEXUS agent/mission HTTP routes; CI #46855481884 passed 62 tests.
- PR #49 merged at `7e2c86d38edf68aa3fcaaff8e8b3214bb4b65ede`: environment-driven app factory, loopback development runner, runtime dependency manifest and quickstart; CI #46855917838 passed 65 tests.
- This is a local executable vertical slice. No Core issuer, approval service, model endpoint, channel or production deployment is claimed as configured.

## NEXUS conversation-source disposition
- The owner clarified that NEXUS has no GitHub repository; its authoritative source for current planning is a recent ChatGPT conversation.
- SAEQE-ADR-005 records the formal `platform` relationship and separates SAEQE human identity/memory/policy authority from NEXUS agent/persona/session/execution ownership.
- `NEXUS_PLATFORM_BASELINE.md` records founding inputs: virtual-person runtime, all-purpose mission, high autonomy (bounded by policy), self-hosted target and a testable MVP.
- `NEXUS_CONVERSATION_SOURCE_MIGRATION_LEDGER.md` classifies repository/code/assets/dependencies/data stores as unavailable/not applicable, not migrated. WP-013 is verified only for the available conversation-level source inventory; executable runtime remains WP-023.

## Federated integration contract package (PR #35)
- Added four JSON Schema Draft 2020-12 contracts: constituent manifest, capability manifest, evidence record and integration envelope.
- Added synthetic examples plus addressing, lifecycle, version compatibility and security-boundary guidance.
- PR #35 merged at 0996d101e98c19a6f8d7c2f7bc958ac380f46a7d; CI run #46852667958 passed.
- Contract declarations are not runtime integrations or conformance evidence; package baseline remains subject to owner review.

## ASD-STE100 detailed learning map (PR #31)
- Added a rule-by-rule learning aid covering all 53 writing rules and eight general recommendations in original paraphrase.
- Added navigation from the Engineering Standards Library index.
- Does not reproduce the normative dictionary, full official rule wording or official examples.
- PR #31 merged at a261d3e89e9585a1166eac724ca6094387a234d9; CI #46851270887 passed. Independent technical and language review remains pending.

## Engineering standards delivery (PR #29)
- Six controlled guides use lowercase kebab-case paths and unique SAEQE document IDs.
- Added a package manifest JSON Schema and explicitly synthetic example.
- Added CI checks for standards file naming, document ID uniqueness, schema validity and negative fixtures.
- ASD-STE100 content is an original implementation handbook. The official dictionary and full normative text are not republished.
- PR #29 merged at bde3665f7f1ec9bc2f898f85bed083ddccf37280; GitHub Actions run #46850701009 passed all workflow steps. The technical baseline is delivered; owner ratification of policy remains pending.

## Cross-project architecture evidence
- SAEQE PR #23 merged at d9f25de3852f3b8efef0cb45f34a01d357021088: controlled semantic lexicon, taxonomy, addressing and knowledge forest baseline.
- SAEQE PR #27 merged at a8dff2eebe66e0fb0ddb6aebb7b3f45043a81465: federated Mermaid graph, repository-role synchronisation, SHEED sunlight/radiance semantics and current repository statuses. CI run #46850226583 passed.
- KAAVAAK PR #1 merged: KAAVAAK (کاوک) scout identity, source-discovery workflow and discovery queue.
- SHEED PR #1 merged: sunlight/radiance illumination-system foundation; runtime remains NOT IMPLEMENTED.
- HAA-D-3 PR #22 is the owner-directed accident/incident domain realignment; PR #23 is the separate Blender 5 Eevee compatibility fix required to clear the existing full Quality Gate.

## Verified delivery evidence
- PR #29 merged at bde3665f7f1ec9bc2f898f85bed083ddccf37280: engineering standards library, package manifest schema/example, CI validators and navigation. Run #46850701009 passed.
- PR #24 merged at 5e4f5528008d93f47e64c7157e9c1ae4f5ea7887: Memory & Continuity schema v1.0, SQLite store, exact-scope operations and initial context packet assembly.
- PR #26 merged at 572cb85218d5899f7f29e15254531ed995746f29: persistent context packets, packet invalidation and atomic supersession.
- PR #28 merged at 08741d22e88c4ae1890f5441c771ea906af2c2d3: trusted-principal service facade and Core ScopeAuthorizer protocol.
- GitHub Actions run #46849747930 passed: 16 Python tests; 60 Markdown files / 85 local links; 11 SVG files; 2 JSON Schemas.
- PR #2: lightning entity identity system.
- PR #3: project control, task register, asset manifest and CI.
- PR #4: verified M0 progress and evidence.
- PR #5: proposed engineering naming standard.
- PR #6: task register/context/changelog synchronization.
- PR #9: final canonical status and handoff.
- PR #10: four individual lightning entity SVG studies.
- PR #11: canonical record of visual delivery.
- PR #13 merged at 8bcd8b1b6ec4799322c6ab7e8bbd92b9f7bf970e: four exploratory 10-state SVG sheets, visual state specification, voice proof-of-concept plan and runtime contract.
- PR #14 merged at 8776a6ce7d758bb557a1632cd2fd50125f6f0bd2: entity envelope JSON Schema v1.0 and navigation.
- PR #15 merged at b904c006eedd01d6dd9f9d39712824d260c71fcb: delivery register/context/roadmap synchronization.
- PR #16 merged at 84c49b93a977322e082c821f03f20ba89a4bbc15: PR #15 and CI evidence synchronization.
- PR #17 merged at 0be0ea36fbb96b39201b572a86761edb9acf7e11: owner-approved SAEQE unified identity and platform decision.
- Quality runs #46832156912, #46832294264 and #46832472913 passed; latest main run #46832518810 succeeded.

## Active blockers and approvals
- **WP-021:** HAA-D-3 domain realignment awaits the full Quality Gate after the Blender 5.0.1 compatibility fix; do not merge on documentation checks alone.
- **WP-022:** JARYAN repository identity remains unresolved; preserve the Flow semantic assignment without conflating empty JRYAN placeholders.
- **WP-003 / Issue #7:** exact roster, names and roles await separate owner creative ratification. The lightning-only/non-human requirement and natural intelligible speech with electrical/thunder timbre are explicit.
- **WP-004 / Issue #8:** strategic unification is approved. Historical PR #1 remains closed/unmerged; both divergent integration branches are preserved and must not be merged wholesale.
- **WP-013:** authoritative NEXUS source repository was not present in the connected repository inventory at the time of this update. No code, data, assets, credentials or runtime are claimed as migrated.

## Next execution order
1. Execute WP-015: select and implement the host identity adapter, Core-backed ScopeAuthorizer and authenticated Memory API.
2. Execute WP-016: implement the session/task-resumption state machine on persisted context packets.
3. Execute WP-017: define and test encryption, retention, backup/restore and backup-aware deletion.
4. Build WP-011's unified vertical slice around one user/workspace and one provider adapter.
5. Continue WP-013 only when the authoritative NEXUS source repository is identified; preserve the federated SoS boundary.
6. Validate one customer segment and establish release criteria.

## Completion evidence
For every item moved to DONE, record merge commit, test run URL or explicit manual evidence. Do not infer completion from an issue being closed or a branch existing.


## Monorepo migration work package

| ID | Priority | Status | Work item | Dependencies | Acceptance / evidence |
|---|---|---|---|---|---|
| WP-024 | P1 | IN PROGRESS — BASELINE VERIFIED | Convert SAEQE from submodule superproject to a history-preserving monorepo | MIG-001 charter; source mirrors; license/security/LFS audit | PR #55 merged at `70fa5c8a0ceb72a492147f05f8f083bb754776b8`; CI #46857314944 and #46857315147 PASS. Charter, collection guide, register, receipt schema and collectors are on main. Source mirror execution, source imports, per-project verification, submodule removal and upstream retirement remain NOT RUN |

### Migration governance
- `SAEQE-MIG-001` defines the monorepo decision, directory model, staged migration, evidence requirements and deletion gate.
- `SAEQE-MIG-002` defines local mirror/bundle/LFS collection and recovery.
- `tools/migration/collect-saeqe-sources.sh` and `.ps1` collect all refs and Git LFS payloads; they require local Git/Git LFS and the user's authenticated GitHub identity.
- GitHub size metadata for SHEED reports 0, but its branches, commit and tree API return valid source content; treat size as unreliable metadata and rely on refs/tree evidence.
- No upstream repository has been deleted or archived by this work package.


### WP-024 baseline evidence (PR #55)
- PR #55 merged at `70fa5c8a0ceb72a492147f05f8f083bb754776b8`.
- Existing repository quality workflow #46857314944 passed.
- New migration tooling workflow #46857315147 passed: Bash syntax, migration receipt JSON, required package files and PowerShell parser.
- These checks validate documentation/schema/script syntax only. They do not execute authenticated remote mirroring, validate Git LFS completeness, import source repositories, or verify project builds.
- The active next action is source collection using the committed PowerShell or Bash collector, then import from verified mirrors.
