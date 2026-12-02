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
| 2 | TBD | prior inspection reported no default-branch content / repository size 0; all refs and branches still require verification | INVENTORIED | purpose not yet verified; mirror collector now enumerates refs before classifying empty |
| 3 | TBD | prior inspection reported no default-branch content / repository size 0; all refs and branches still require verification | INVENTORIED | purpose not yet verified; mirror collector now enumerates refs before classifying empty |
| HTH | TBD | prior inspection reported no default-branch content / repository size 0; all refs and branches still require verification | INVENTORIED | purpose not yet verified; mirror collector now enumerates refs before classifying empty |
| H2H | TBD | prior inspection reported no default-branch content / repository size 0; all refs and branches still require verification | INVENTORIED | purpose not yet verified; mirror collector now enumerates refs before classifying empty |
| -JRYAN | TBD | prior inspection reported no default-branch content / repository size 0; all refs and branches still require verification | INVENTORIED | not authoritative JARYAN identity; mirror collector now enumerates refs before classifying empty |
| JRYAN | TBD | prior inspection reported no default-branch content / repository size 0; all refs and branches still require verification | INVENTORIED | not authoritative JARYAN identity; mirror collector now enumerates refs before classifying empty |
| RISMAAAN | TBD | prior inspection reported no default-branch content / repository size 0; all refs and branches still require verification | INVENTORIED | purpose not yet verified; mirror collector now enumerates refs before classifying empty |
| KAAVAAK- | TBD | prior inspection reported no default-branch content / repository size 0; all refs and branches still require verification | INVENTORIED | not canonical KAAVAAK repository; mirror collector now enumerates refs before classifying empty |
| RaYa | TBD | prior inspection reported no default-branch content / repository size 0; all refs and branches still require verification | INVENTORIED | purpose not yet verified; mirror collector now enumerates refs before classifying empty |

SAEQE itself remains the root repository and is not imported into a nested directory.
