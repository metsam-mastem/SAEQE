# SAEQE Roadmap

**Status:** PROPOSED sequencing; no delivery dates are committed.  
**Product identity:** SAEQE — sole chosen identity and platform.  
**Current milestone:** M1 — integrated architecture and first local memory vertical slice.

## M0 — Project control and integrated platform foundation
- [x] Establish repository and project boundary.
- [x] Create charter, manifesto, governance, context protocol.
- [x] Record initial architecture, brand, business hypotheses, glossary.
- [x] Publish lightning-only character ontology, initial roster, voice design, SVG atlas and poster (exploratory).
- [x] Merge PR #2 — lightning entity identity system.
- [x] Establish Project Control Center, canonical Task Register and lifecycle (PR #3).
- [x] Synchronize README navigation, active context, changelog and decision log (PR #3 / #4 / #6 / #9).
- [x] Add automated local-link and SVG validation; representative runs succeeded.
- [x] Add proposed engineering naming standard (PR #5); technical dictionaries await ratification.
- [x] Merge Engineering Standards Library for addressing, naming, packaging and ASD-STE100 Issue 9 implementation (PR #29; CI #46850701009). Owner ratification of the proposed policy baseline remains pending.
- [x] Add and merge the original 53-rule ASD-STE100 Issue 9 learning map (PR #31; CI #46851270887).
- [ ] Complete independent technical and language review of the learning map (WP-019).
- [x] Close PR #1 unmerged; preserve both integration branches as historical records.
- [x] Add four individual editable SVG entity studies (PR #10).
- [x] Add four 10-state SVG sheets and visual state specification (PR #13).
- [x] Add proposed runtime contract and JSON Schema v1.0 (PR #13 / #14).
- [x] Add voice proof-of-concept plan and evaluation gates (PR #13).
- [x] Owner approves SAEQE as sole product identity and complete strategic unification of NEXUS capabilities (SAEQE-ADR-001; PR #17).
- [x] Update integration governance issue #8 with approved scope and migration gates.
- [x] Record SAEQE Memory & Continuity integration decision (ADR-004).
- [x] Define portable Memory Record JSON Schema v1.0 and synthetic fixture.
- [x] Implement local SQLite persistence, exact-scope authorization checks, scoped search, export, deletion and audit primitive.
- [x] Add context-packet assembly from authorized active records.
- [x] Pass CI and merge WP-014 initial slice (PR #24; run #46848902618; merge 5e4f5528008d93f47e64c7157e9c1ae4f5ea7887).
- [x] Persist context packets, enforce packet scope grants, invalidate stale local snapshots and implement atomic supersession (PR #26; run #46849369730; merge 572cb85218d5899f7f29e15254531ed995746f29).
- [x] Add MemoryService and ScopeAuthorizer boundary to resolve exact grants from a trusted principal (PR #28; run #46849747930; merge 08741d22e88c4ae1890f5441c771ea906af2c2d3).
- [ ] Locate and inventory authoritative NEXUS source repository and assets (WP-013).
- [ ] Create capability-by-capability migration ledger.
- [ ] Ratify lightning roster, names, roles, visual and voice direction (issue #7).
- [ ] Complete asset manifest provenance and final exports for every published concept.

**M0 exit gate:** canonical links valid; automated quality check green; all active work has an ID, owner, priority, acceptance criteria and next action; open PRs/branches are merged, superseded or blocked with a recorded reason.

## M1 — Product discovery and unified architecture
- [x] Integrate the SAEQE Memory & Continuity local persistence slice (ADR-004 / PR #24).
- [x] Add persistent context packets and atomic supersession (PR #26).
- [x] Add trusted-principal MemoryService and ScopeAuthorizer boundary (PR #28).
- [x] Implement local authenticated Memory API resource-server slice with signed Core-token verification and exact scope claims (WP-015; PR #38; CI #46853412723).
- [ ] Connect the actual Core issuer, revocation/key rotation, TLS and production rate limiting (WP-015).
- [x] Implement local scoped session/task-resumption checkpoint state machine (WP-016; PR #34; CI #46852093614).
- [ ] Integrate session runtime with authenticated Core identity and NEXUS mission lifecycle (WP-015 / WP-023).
- [x] Implement AES-256-GCM encrypted SQLite snapshot backup, integrity verification and atomic restore (WP-017; PR #41; CI #46853885663, 38 tests).
- [x] Implement explicit retention preview/dry-run, atomic version-checked deletion and local backup invalidation guard (WP-017; PR #44; CI #46854241400, 45 tests).
- [ ] Encrypt the live database; implement KMS/key rotation, off-site backup/replica/export/cache deletion and disaster-recovery drill (WP-017).
- [x] Add local trusted-token verification and authenticated memory API resource server (PR #38; CI #46853412723).
- [ ] Integrate with deployed Core identity issuer and production key lifecycle.
- [x] Persist context packets and invalidate stale local snapshots on source mutation.
- [ ] Implement Core-backed authorization and login/token/session verification.
- [ ] Implement authenticated HTTP API and agent/session task-resumption state machine.
- [ ] Define retention, encryption, backup/restore and backup-aware deletion.
- [ ] Choose one initial customer segment and validate the primary pain.
- [ ] Conduct problem interviews and document evidence.
- [x] Map NEXUS-origin capabilities into SAEQE bounded contexts and record formal platform boundary (ADR-005).
- [ ] Finalize domain model, ownership, identifiers and versioned API/event contracts.
- [ ] Complete threat model, tenant isolation, consent and data lifecycle design.
- [ ] Approve measurable product wedge and MVP acceptance criteria.

## NEXUS runtime work package
- [x] Capture founding NEXUS configuration and source-of-truth clarification from conversation.
- [x] Define SAEQE/NEXUS ownership, trust boundary and autonomy policy.
- [x] Add federated integration contracts and synthetic fixtures (PR #35; CI #46852667958).
- [x] Add local session checkpoint persistence primitive (PR #34; CI #46852093614).
- [ ] Implement authenticated NEXUS service adapter and agent/persona registry.
- [ ] Implement mission planner/executor and capability gateway with policy enforcement.
- [ ] Demonstrate one self-hosted end-to-end mission and restart/resumption test.

## M2 — UX and technical proof
- [ ] Prototype unified workspace, context capture, memory inspection and agent session lifecycle.
- [ ] Validate domain model and API contracts against the chosen vertical slice.
- [ ] Build retrieval evaluation dataset from synthetic/consented data.
- [ ] Validate source attribution, correction, export and deletion flows.
- [ ] Validate policy, approval, audit and bounded agent capability enforcement.

## M3 — Unified MVP implementation
- [x] Implement authenticated memory API, metadata/search/export and context packet persistence (PR #38; CI #108).
- [x] Implement authenticated NEXUS agent/mission API and local app bootstrap (PR #46–#49; CI #124/#126/#130).
- [ ] Add source ingestion/import and decision/task resource endpoints.
- [x] Implement agent/persona registry, mission lifecycle and linked session state machine (PR #46/#47; CI #124).
- [ ] Add audit trail, consent enforcement and user-controlled retention.
- [x] Add provider-neutral OpenAI-compatible model adapter interface and plan-drafting path (PR #46; CI #122).
- [ ] Configure and validate an actual model provider and operational budget.
- [x] Add automated tests and reproducible loopback local setup (PR #49; CI #130, 65 tests).
- [ ] Complete hardened self-hosted packaging, monitoring, rate limits, backup policy and deployment/rollback drills.
- [ ] Run usability tests with target users.

## M4 — Controlled pilot
- [ ] Invite a small pilot cohort.
- [ ] Measure activation, task resumption success, agent task completion, retention and cost.
- [ ] Fix critical reliability, privacy and usability issues.
- [ ] Validate willingness to pay.

## M5 — Release decision
- [ ] Ratify product positioning and business model.
- [ ] Complete security, privacy, accessibility and operational review.
- [ ] Publish supported deployment, backup, export and deletion documentation.
- [ ] Approve license, terms, support model and release criteria.

## Parallel creative workstream
- [ ] Final icon crops and monochrome fallback.
- [ ] Motion samples and reduced-motion exports.
- [x] Generate four provisional English voice samples through VoiceLabs (WP-008; evidence in `docs/04-brand/VOICE_POC_EVALUATION.md`).
- [ ] Owner listening evaluation, Persian-capable TTS provider and final audio export.
- [ ] Runtime schema validator and integration tests.
- [ ] Final posters, typography, UI theme, asset provenance and release metadata.

## Work-in-progress policy
Maintain one primary milestone and a small active work-in-progress limit. New ideas go to a backlog; they do not silently displace current acceptance criteria.
