# SAEQE Task Register

**Status:** ACTIVE · **Updated:** 2026-12-02

| ID | Priority | Status | Work item | Dependencies | Acceptance / evidence |
|---|---|---|---|---|---|
| WP-001 | P1 | VERIFIED | Project control center, lifecycle, roadmap and active context | None | PR #3 merged |
| WP-002 | P1 | VERIFIED | Lightning entity identity system | Owner creative direction | PR #2 merged |
| WP-003 | P1 | BLOCKED | Ratify lightning canon and four archetypes | Owner review | Issue #7; update DEC-0006 only after explicit approval |
| WP-004 | P1 | BLOCKED | Reconcile SAEQE–NEXUS platform decision and legacy branches | Explicit integration scope; project-isolation constraint | Issue #8 updated with verified PR #1 closed/unmerged status and preserved branches |
| WP-005 | P1 | VERIFIED | Reconcile canonical naming-standard branch | Inspect branch diff | PR #5 merged; cleaned standard on main |
| WP-006 | P1 | VERIFIED | Repository quality automation | GitHub Actions | PR #13 run #46832156912 and PR #14 run #46832294264 passed; PR #15 run #46832472913 passed; latest main run #46832518810 succeeded |
| WP-007 | P2 | IN_PROGRESS | Full visual asset production system | WP-003 | Four entity studies and four 10-state SVG sheets on main; final icon crops, poster exports, motion samples, provenance metadata and owner approval remain |
| WP-008 | P2 | IN_PROGRESS | Voice proof-of-concept | WP-003; authorized audio toolchain | Shared script, four provisional directions, safe signal-chain proposal and measurable evaluation documented; audio renders/listening results remain |
| WP-009 | P2 | IN_PROGRESS | Entity runtime/state contract | WP-003; architecture | Contract and JSON Schema v1.0 on main; runtime implementation, schema validator and integration tests remain |
| WP-010 | P2 | READY | Select user segment and validate problem | Research plan | Interviews, evidence log, measurable product wedge, approved MVP criteria |
| WP-011 | P2 | READY | Context-continuity vertical slice | WP-010; privacy gates | Import → provenance → retrieval → context packet → resume → correction/export/delete |
| WP-012 | P3 | DEFERRED | Add generated cinematic PNG to Git | Asset review and size policy | Optimized export, checksum, metadata, rights record |

## Verified delivery evidence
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
- Quality runs #46832156912, #46832294264, and #46832472913 passed; latest main run #46832518810 succeeded.

## Active blockers and approvals
- **WP-003 / Issue #7:** exact roster, names and roles await owner ratification. The lightning-only/non-human requirement and natural intelligible speech with electrical/thunder timbre are explicit.
- **WP-004 / Issue #8:** platform integration scope remains blocked on verified authorization. PR #1 is closed unmerged; both historical branches remain. No NEXUS code, data, assets, credentials or repository merge is authorized.

## Next execution order
1. Implement schema validation and contract tests without granting entity presentation identities tool permissions.
2. Resolve WP-004 provenance and exact scope only after owner authorization.
3. Obtain owner ratification of the creative canon (WP-003).
4. Produce authorized voice samples and run the documented evaluation.
5. Finish icon/poster exports, motion-reduced assets and rights/provenance metadata.
6. Validate one user segment and build the smallest privacy-safe product vertical slice.

## Completion evidence
For every item moved to DONE, record merge commit, test run URL or explicit manual evidence. Do not infer completion from an issue being closed or a branch existing.
