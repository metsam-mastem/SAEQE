# SAEQE Task Register

**Status:** ACTIVE · **Updated:** 2026-12-02

| ID | Priority | Status | Work item | Dependencies | Acceptance / evidence |
|---|---|---|---|---|---|
| WP-001 | P1 | VERIFIED | Project control center, lifecycle, roadmap and active context | None | PR #3 merged at `cf37823209da2c7d9aa34c03a75765d7e1e7198c` |
| WP-002 | P1 | VERIFIED | Lightning entity identity system | Owner creative direction | PR #2 merged at `de47715060cfbd166a082e1227208deefa06ce54` |
| WP-003 | P1 | BLOCKED | Ratify lightning canon and four archetypes | Owner review | Issue #7; update DEC-0006 only after explicit approval |
| WP-004 | P1 | BLOCKED | Reconcile SAEQE–NEXUS platform decision and legacy branches | Explicit integration scope; project-isolation constraint | PR #1 closed unmerged as superseded; issue #8 tracks review of original and v2 branches; no code/data/asset/credential transfer |
| WP-005 | P1 | VERIFIED | Reconcile canonical naming-standard branch | Inspect branch diff | Clean standard ported in PR #5, merged at `57f9d855a3ce8782e8f9c5f9b4d33a171a822d39`; legacy branch retained as historical source |
| WP-006 | P1 | VERIFIED | Repository quality automation | GitHub Actions | Runs #46767845292 and #46768251612 succeeded for local Markdown links and SVG XML |
| WP-007 | P2 | READY | Full visual asset production system | WP-003 | Four entity masters, state sheets, icons, posters, exports, rights/provenance |
| WP-008 | P2 | READY | Voice proof-of-concept | WP-003; audio toolchain | Shared script across four voices; intelligibility/loudness/peak/latency/blind recognition evidence |
| WP-009 | P2 | READY | Entity runtime/state contract | WP-003; architecture | Versioned schema for identity, state, motion, audio preset, capability and disclosure |
| WP-010 | P2 | READY | Select user segment and validate problem | Research plan | Interviews, evidence log, measurable product wedge, approved MVP criteria |
| WP-011 | P2 | READY | Context-continuity vertical slice | WP-010; privacy gates | Import → provenance → retrieval → context packet → resume → correction/export/delete |
| WP-012 | P3 | DEFERRED | Add generated cinematic PNG to Git | Asset review and size policy | Optimized export, checksum, metadata, rights record |

## Verified completed work
- PR #2: lightning entity system merged.
- PR #3: project control, task register, asset manifest and CI merged.
- PR #4: verified M0 progress and evidence merged.
- PR #5: proposed engineering naming standard merged.
- PR #6: naming-standard merge evidence synchronized.
- GitHub Actions runs #46767845292 and #46768251612 succeeded.
- PR #1 closed unmerged as superseded; branch history preserved.

## Active blockers and approvals
- **WP-003 / Issue #7:** exact four-character roster, names and roles await owner ratification. The lightning-only/non-human requirement and natural intelligible speech with electrical/thunder timbre are explicit.
- **WP-004 / Issue #8:** platform integration scope and duplicate branch reconciliation require a decision. No NEXUS code, data, assets, credentials or repository merge is authorized by the current record.

## Next execution order
1. WP-004: reconcile decision and branch history without cross-project transfer.
2. WP-003: request owner ratification of creative canon.
3. WP-007/WP-008/WP-009: asset, audio and runtime prototypes.
4. WP-010/WP-011: validate and build the smallest useful product vertical slice.

## Completion evidence
For every item moved to DONE, record merge commit, test run URL or explicit manual evidence. Do not infer completion from an issue being closed or a branch existing.
