# SAEQE Task Register

**Status:** ACTIVE · **Updated:** 2026-12-02  
This is the canonical work queue. Issues and PRs are execution artifacts; this register links intent to evidence.

| ID | Priority | Status | Work item | Dependencies | Acceptance / evidence |
|---|---|---|---|---|---|
| WP-001 | P1 | VERIFIED | Project control center, lifecycle, roadmap and active context | None | PR #3 merged at `cf37823209da2c7d9aa34c03a75765d7e1e7198c`; governance and task register on main |
| WP-002 | P1 | VERIFIED | Lightning entity identity system | Owner creative direction | PR #2 merged at `de47715060cfbd166a082e1227208deefa06ce54`; specs, catalog, voice doc and SVGs on main |
| WP-003 | P1 | BLOCKED | Ratify lightning canon and four archetypes | Owner review | DEC-0006 status changed only after explicit approval |
| WP-004 | P1 | BLOCKED | Reconcile SAEQE–NEXUS PR #1 and duplicate branches | Explicit integration scope; prior project-isolation constraint | PR #1 is divergent (7 commits ahead / 14 behind main) and GitHub reports not mergeable; v2 branch needs reconciliation; no repository/data merge without explicit integration scope |
| WP-005 | P1 | READY | Reconcile canonical naming-standard branch | Inspect branch diff | Review 13-commit branch; port valid content through fresh PR; no silent main replacement |
| WP-006 | P1 | VERIFIED | Repository quality automation | GitHub Actions | Run #46767845292 succeeded: checkout, Python setup, local Markdown links and SVG XML |
| WP-007 | P2 | READY | Full visual asset production system | WP-003 | Four entity masters, state sheets, icons, posters, exports, rights/provenance |
| WP-008 | P2 | READY | Voice proof-of-concept | WP-003; audio toolchain | Shared script across four voices; intelligibility/loudness/peak/latency/blind recognition evidence |
| WP-009 | P2 | READY | Entity runtime/state contract | WP-003; architecture | Versioned schema for identity, state, motion, audio preset, capability and disclosure |
| WP-010 | P2 | READY | Select user segment and validate problem | Research plan | Interviews, evidence log, measurable product wedge, approved MVP criteria |
| WP-011 | P2 | READY | Context-continuity vertical slice | WP-010; privacy gates | Import → provenance → retrieval → context packet → resume → correction/export/delete |
| WP-012 | P3 | DEFERRED | Add generated cinematic PNG to Git | Asset review and size policy | Optimized export, checksum, metadata, rights record |

## Verified completed work
- PR #2 merged; lightning entity concept system and SVG source assets delivered.
- PR #3 merged; project control, task register, asset manifest and docs/SVG CI delivered.
- CI run #46767845292 succeeded.

## Current blockers
- WP-003 requires owner ratification of the exact four-character roster, names and roles; the broad lightning-only/non-human requirement is already explicit.
- WP-004 requires a clean, scope-consistent decision about the SAEQE–NEXUS platform relationship and reconciliation of divergent branches.
- WP-005 requires review of the canonical naming standard before any content is ported.

## Execution order
1. WP-004/WP-005: reconcile old branches and decisions without deleting source history or copying unapproved cross-project code/data.
2. WP-003: request owner ratification of creative canon.
3. WP-007/WP-008/WP-009: asset, audio and runtime prototypes.
4. WP-010/WP-011: validate and build the smallest useful product vertical slice.

## Completion evidence
For every item moved to DONE, record merge commit, test run URL or explicit manual evidence. Do not infer completion from an issue being closed or a branch existing.
