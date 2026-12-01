# SAEQE Task Register

**Status:** ACTIVE · **Updated:** 2026-12-02  
This is the canonical work queue. Issues and PRs are execution artifacts; this register links intent to evidence.

| ID | Priority | Status | Work item | Dependencies | Acceptance / evidence |
|---|---|---|---|---|---|
| WP-001 | P1 | IN_PROGRESS | Project control center, lifecycle, roadmap and active context | None | Governance docs agree; merge commit recorded |
| WP-002 | P1 | VERIFIED | Lightning entity identity system | Owner creative direction | PR #2 merged; main contains specs, catalog, voice doc and SVGs |
| WP-003 | P1 | BLOCKED | Ratify lightning canon and four archetypes | Owner review | DEC-0006 status changed only after explicit approval |
| WP-004 | P1 | BLOCKED | Reconcile SAEQE–NEXUS PR #1 and duplicate branches | Explicit integration scope; prior project-isolation constraint | Review PR #1, v2 branch and prior decisions; preserve no cross-repo code/data merge; record decision |
| WP-005 | P1 | READY | Reconcile canonical naming-standard branch | Inspect branch diff | Port valid content through fresh PR; no silent main replacement |
| WP-006 | P1 | IN_PROGRESS | Repository quality automation | GitHub Actions availability | Markdown local-link and SVG XML checks; green workflow run |
| WP-007 | P2 | READY | Full visual asset production system | WP-003 | Four entity masters, state sheets, icons, posters, exports, rights/provenance |
| WP-008 | P2 | READY | Voice proof-of-concept | WP-003; audio toolchain | Shared script across four voices; intelligibility/loudness/peak/latency/blind recognition evidence |
| WP-009 | P2 | READY | Entity runtime/state contract | WP-003; architecture | Versioned schema for identity, state, motion, audio preset, capability and disclosure |
| WP-010 | P2 | READY | Select user segment and validate problem | Research plan | Interviews, evidence log, measurable product wedge, approved MVP criteria |
| WP-011 | P2 | READY | Context-continuity vertical slice | WP-010; privacy gates | Import → provenance → retrieval → context packet → resume → correction/export/delete |
| WP-012 | P3 | DEFERRED | Add generated cinematic PNG to Git | Asset review and size policy | Optimized export, checksum, metadata, rights record |

## Execution order
1. WP-001 and WP-006: project control, quality workflow, docs consistency.
2. WP-004/WP-005: reconcile old branches without cross-project data/code merges.
3. WP-003: owner ratification of creative canon.
4. WP-007/WP-008/WP-009: asset, audio and runtime prototypes.
5. WP-010/WP-011: validate and build the smallest useful product vertical slice.

## Completion evidence
For every item moved to DONE, record merge commit, test run URL or explicit manual evidence. Do not infer completion from an issue being closed or a branch existing.
