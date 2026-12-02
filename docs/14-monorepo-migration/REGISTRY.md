# Migration Register

**Status:** Initial scope; per-repository source audit not yet complete.  
**Snapshot date:** 2026-12-02

| Source repository | Proposed SAEQE path | Current evidence | Migration status | Notes |
|---|---|---|---|---|
| 1 | projects/sovereign-workbench | non-zero repository size; pinned workspace | INVENTORIED | Confirm actual product identity and full source tree |
| 4 | projects/symbolic-systems-grammar | non-zero repository size; pinned workspace | INVENTORIED | Confirm canonical project name |
| KAAVAAK | projects/kaavaak | non-zero repository size; PR #1 merged | INVENTORIED | Keep scout/source-discovery boundary |
| HAA-D-3 | projects/haa-d-3 | non-zero repository size; Blender CI fix merged | INVENTORIED | Inspect legacy Neural Odyssey and domain migration |
| SHEED | projects/sheed | Repository size metadata reports 0, but API confirms main HEAD `175de8562bb46498e32522918699f73ca9d4558b`, second branch `docs/sheed-foundation-0.1.0`, and a 12-entry source tree with 7 files | INVENTORIED | Size metadata is inconsistent; content and refs are demonstrably present. Import must preserve both branches and inspect tree/content |
| SssssssskiLLL | projects/skills-archive | non-zero repository size | INVENTORIED | Confirm archive scope and license |
| STD | projects/std | non-zero repository size | INVENTORIED | Determine whether standard/reference content has redistribution constraints |
| VINT | projects/vint | non-zero repository size | INVENTORIED | Preserve independent reel/media domain boundary |
| Dev-Factory- | projects/dev-factory | private; non-zero repository size; admin permission visible | INVENTORIED | Private clone and full audit required |
| Atomic-Z-Customi-Z | projects/atomic-z-customi-z | non-zero repository size | INVENTORIED | Preserve Godot project and BuildDocument source of truth |
| Project-Harvester- | projects/project-harvester | non-zero repository size | INVENTORIED | Preserve source-ingestion boundary |
| EKTA | projects/ekta | non-zero repository size | INVENTORIED | Preserve engineering atlas identity and data model |
| GTC | projects/gtc | non-zero repository size | INVENTORIED | Determine exact device/gadget knowledge scope |
| 3DCAP | projects/3dcap | non-zero repository size | INVENTORIED | Preserve offline-first spatial capture scope |
| CORE-ON | projects/core-on | non-zero repository size | INVENTORIED | Preserve Quran/research editorial integrity boundaries |
| 2 | TBD | current repository size 0 | BLOCKED | Empty; purpose not yet verified |
| 3 | TBD | current repository size 0 | BLOCKED | Empty; purpose not yet verified |
| HTH | TBD | current repository size 0 | BLOCKED | Empty; purpose not yet verified |
| H2H | TBD | current repository size 0 | BLOCKED | Empty; purpose not yet verified |
| -JRYAN | TBD | current repository size 0 | BLOCKED | Empty; not authoritative JARYAN identity |
| JRYAN | TBD | current repository size 0 | BLOCKED | Empty; not authoritative JARYAN identity |
| RISMAAAN | TBD | current repository size 0 | BLOCKED | Empty; purpose not yet verified |
| KAAVAAK- | TBD | current repository size 0 | BLOCKED | Empty; not canonical KAAVAAK repository |
| RaYa | TBD | current repository size 0 | BLOCKED | Empty; purpose not yet verified |

SAEQE itself remains the root repository and is not imported into a nested directory.
