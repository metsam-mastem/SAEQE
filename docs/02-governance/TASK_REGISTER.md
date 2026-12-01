# SAEQE Task Register

**Status:** ACTIVE · **Updated:** 2026-12-02

| ID | Priority | Status | Work item | Dependencies | Acceptance / evidence |
|---|---|---|---|---|---|
| WP-001 | P1 | VERIFIED | Project control center, lifecycle, roadmap and active context | None | PR #3 merged |
| WP-002 | P1 | VERIFIED | Lightning entity identity system | Owner creative direction | PR #2 merged |
| WP-003 | P1 | BLOCKED | Ratify lightning canon and four archetypes | Owner review | Issue #7; update DEC-0006 only after explicit approval |
| WP-004 | P1 | BLOCKED | Reconcile SAEQE–NEXUS platform decision and legacy branches | Explicit integration scope; project-isolation constraint | PR #1 closed unmerged as superseded; issue #8 tracks review of original and v2 branches |
| WP-005 | P1 | VERIFIED | Reconcile canonical naming-standard branch | Inspect branch diff | PR #5 merged; cleaned standard on main |
| WP-006 | P1 | VERIFIED | Repository quality automation | GitHub Actions | Runs #46767845292, #46768251612, #46768909901 and #46769127536 succeeded |
| WP-007 | P2 | IN_PROGRESS | Full visual asset production system | WP-003 | Four editable SVG entity studies on main via PR #10; PR #11 synchronized status; state sheets, icon crops, final posters, optimized exports, rights review and owner approval remain |
| WP-008 | P2 | READY | Voice proof-of-concept | WP-003; audio toolchain | Shared script across four voices; intelligibility/loudness/peak/latency/blind recognition evidence |
| WP-009 | P2 | READY | Entity runtime/state contract | WP-003; architecture | Versioned schema for identity, state, motion, audio preset, capability and disclosure |
| WP-010 | P2 | READY | Select user segment and validate problem | Research plan | Interviews, evidence log, measurable product wedge, approved MVP criteria |
| WP-011 | P2 | READY | Context-continuity vertical slice | WP-010; privacy gates | Import → provenance → retrieval → context packet → resume → correction/export/delete |
| WP-012 | P3 | DEFERRED | Add generated cinematic PNG to Git | Asset review and size policy | Optimized export, checksum, metadata, rights record |

## Verified completed work
- PR #2: lightning entity identity system.
- PR #3: project control, task register, asset manifest and CI.
- PR #4: verified M0 progress and evidence.
- PR #5: proposed engineering naming standard.
- PR #6: task register/context/changelog synchronization.
- PR #9: final canonical status and handoff.
- PR #10: four individual lightning entity SVG studies; merge commit `c9a0ed38a22e1addd8c43fb6286a66b2af7f0d70`.
- PR #11: canonical record of visual delivery; merge commit `db033bc6ce091724f070b2d41a7fdc2896ec7e66`.
- Quality runs #46767845292, #46768251612, #46768909901 and #46769127536 succeeded. Run #46768848797 initially found incorrect relative links; corrected before PR #10 merge.

## Active blockers and approvals
- **WP-003 / Issue #7:** exact roster, names and roles await owner ratification. The lightning-only/non-human requirement and natural intelligible speech with electrical/thunder timbre are explicit.
- **WP-004 / Issue #8:** platform integration scope and duplicate branch reconciliation require a decision. No NEXUS code, data, assets, credentials or repository merge is authorized by the current record.

## Next execution order
1. WP-004: reconcile decision and branch history without cross-project transfer.
2. WP-003: request owner ratification of creative canon.
3. WP-007/WP-008/WP-009: complete state sheets, audio prototypes and entity runtime contract.
4. WP-010/WP-011: validate and build the smallest useful product vertical slice.

## Completion evidence
For every item moved to DONE, record merge commit, test run URL or explicit manual evidence. Do not infer completion from an issue being closed or a branch existing.
