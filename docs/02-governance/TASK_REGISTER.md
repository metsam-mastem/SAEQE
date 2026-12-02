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
| WP-007 | P2 | IN_PROGRESS | Full visual asset production system | WP-003 | Four entity studies and four 10-state SVG sheets on main; final icon crops, poster exports, motion samples, provenance metadata and owner approval remain |
| WP-008 | P2 | IN_PROGRESS | Voice proof-of-concept | WP-003; authorized audio toolchain | Shared script, four provisional directions, safe signal-chain proposal and measurable evaluation documented; audio renders/listening results remain |
| WP-009 | P2 | IN PROGRESS | Entity runtime/state contract | WP-003; architecture | Contract and JSON Schema v1.0 on main; runtime implementation, schema validator and integration tests remain |
| WP-010 | P2 | READY | Select user segment and validate problem | Research plan | Interviews, evidence log, measurable product wedge, approved MVP criteria |
| WP-011 | P1 | READY | Unified SAEQE vertical slice | WP-004; contracts; privacy gates | One user/workspace, one agent persona, one model adapter, one internal task capability, scoped memory, policy gate and auditable session |
| WP-012 | P3 | DEFERRED | Add generated cinematic PNG to Git | Asset review and size policy | Optimized export, checksum, metadata, rights record |
| WP-013 | P1 | BLOCKED | NEXUS source inventory and migration ledger | Authoritative source repository URL/access | Locate all repos/branches/assets/dependencies/licenses/data stores; classify adopt/adapt/replace/archive/reject with provenance |
| WP-014 | P1 | IN PROGRESS | SAEQE Memory & Continuity local vertical slice | ADR-004; schema; exact-scope security model | SQLite store, schema validation, authorized CRUD/search/export/delete, audit and context packet; CI must pass; production identity integration remains separate |
| WP-015 | P1 | IN REVIEW | Engineering standards library: addressing, naming, packaging and ASD-STE100 implementation guide | Standards review and owner approval | Six controlled documents, root navigation and changelog updated; PR #25; CI and technical review evidence required before approval |

## Verified delivery evidence
- Memory & Continuity implementation branch: schema v1.0, SQLite store, scope-bound operations, context packet assembly, unit tests and CI quality workflow are in the current PR; status remains IN PROGRESS until CI passes and review is complete.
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
- PR #25: engineering standards library, open for review; commit 68af8d78ad9edc9e7686e6d91e6964046ddb8185.
- Quality runs #46832156912, #46832294264 and #46832472913 passed; latest main run #46832518810 succeeded before PR #25.

## Active blockers and approvals
- **WP-003 / Issue #7:** exact roster, names and roles await separate owner creative ratification. The lightning-only/non-human requirement and natural intelligible speech with electrical/thunder timbre are explicit.
- **WP-004 / Issue #8:** strategic unification is approved. Historical PR #1 remains closed/unmerged; both divergent integration branches are preserved and must not be merged wholesale.
- **WP-013:** authoritative NEXUS source repository was not present in the connected repository inventory at the time of this update. No code, data, assets, credentials or runtime are claimed as migrated.
- **WP-015:** standards content is on PR #25; do not mark approved or claim ASD-STE100 conformity until review and evidence gates are complete.

## Next execution order
1. Complete WP-015 review and CI; reconcile any failures before merge.
2. Add authenticated API/authorization adapter for memory; never accept caller-supplied grants as identity proof.
3. Implement context-packet persistence, task-resumption state and correction/supersession flows.
4. Define retention, encryption, backup/restore and backup-aware deletion semantics.
5. Build the unified SAEQE vertical slice (WP-011) around one user/workspace and one provider adapter.
6. Continue WP-013 only when the authoritative NEXUS source location is available; preserve the federated SoS boundary.
7. Validate one customer segment and establish release criteria.

## Completion evidence
For every item moved to DONE, record merge commit, test run URL or explicit manual evidence. Do not infer completion from an issue being closed or a branch existing.
