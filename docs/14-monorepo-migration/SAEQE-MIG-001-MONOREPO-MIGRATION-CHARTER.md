# SAEQE Monorepo Migration Charter

**Document ID:** SAEQE-MIG-001  
**Status:** APPROVED DIRECTION / EXECUTION IN PROGRESS  
**Authority:** SAEQE  
**Target:** One Git repository containing the complete accepted portfolio source tree  
**Supersedes:** Federated-workspace-only target in the initial constituent workspace baseline

## 1. Decision

SAEQE is the sole canonical repository and product identity for the portfolio. Accepted projects are to be physically incorporated into SAEQE under independently bounded project directories. The final GitHub portfolio target is one active repository: `metsam-mastem/SAEQE`.

This decision changes the target from a submodule superproject to a true monorepo. The current submodule arrangement is transitional and must not be mistaken for completed source migration.

## 2. Preservation principles

1. Preserve original Git commit history wherever technically possible by importing each repository with `git subtree` (or an equivalent history-preserving Git operation).
2. Preserve tags and release references in an explicit migration archive/ledger. Do not silently flatten or discard them.
3. Preserve original project identity as a domain/workspace identifier and provenance field, not as a competing top-level product identity.
4. Keep each project's code, tests, docs, assets, build configuration and license notices in its own bounded directory.
5. Keep project-specific CI/build/test commands isolated; introduce a portfolio-level CI orchestrator only after each project can be tested independently.
6. Do not merge unrelated projects into one runtime, database, dependency graph or release cadence merely because they share one repository.
7. Do not import secrets, credentials, personal data, unlicensed third-party material, generated caches or unreviewed binaries.
8. Do not delete an upstream repository until its source, history, refs, LFS objects, releases, issues/PR disposition and recovery copy have been verified in SAEQE.
9. Record every migration with source URL, observed source HEAD, imported path, import commit, source refs, content digest, license status, test evidence and rollback reference.
10. No PASS or DONE claim without inspectable evidence.

## 3. Target repository layout

```text
SAEQE/
├── projects/
│   ├── ekta/
│   ├── kaavaak/
│   ├── haa-d-3/
│   ├── sheed/
│   ├── dev-factory/
│   ├── atomic-z-customi-z/
│   ├── project-harvester/
│   ├── gtc/
│   ├── 3dcap/
│   ├── core-on/
│   ├── vint/
│   ├── std/
│   ├── symbolic-systems-grammar/
│   ├── sovereign-workbench/
│   └── skills-archive/
├── platform/
│   ├── core/
│   ├── knowledge/
│   ├── agents/
│   ├── orchestration/
│   ├── experience/
│   └── governance/
├── integration/
│   ├── contracts/
│   ├── adapters/
│   ├── capability-registry/
│   └── evidence/
├── portfolio/
│   ├── registry/
│   ├── knowledge-graph/
│   ├── taxonomy/
│   └── migration-ledger/
├── docs/
├── tools/
└── .github/workflows/
```

The proposed directory slugs are provisional technical paths. Canonical project names remain recorded in the portfolio registry. No project is renamed merely because its directory is normalized.

## 4. Migration sequence

### Phase 0 — Freeze and baseline
- Record repository IDs, visibility, default branches, HEAD SHAs, refs, tags, releases, size, LFS use and open work.
- Create recoverable mirrors/bundles before rewriting or deleting anything.
- Record the current SAEQE commit and a rollback tag.
- Reconcile stale submodule pins against current source heads.

### Phase 1 — Source and risk audit
- Enumerate all tracked files and Git objects.
- Detect license files, third-party notices, LFS pointers, secrets, credentials, personal data and generated artifacts.
- Inspect project instructions, dependency manifests, build scripts, CI workflows, tests and deployment configuration.
- Classify each file: import, transform, exclude, quarantine, or owner review.
- Distinguish an actually empty repository from a temporarily unavailable or history-only repository.

### Phase 2 — History-preserving import
- Import each approved source with `git subtree add --prefix=projects/<slug> <source> <branch>` or a verified equivalent.
- Preserve source commit ancestry; retain tags/releases in the migration ledger and a recovery bundle.
- For repositories with multiple active branches, define branch disposition explicitly; do not merge all branches into the default branch without review.
- Import private sources only through the user's authenticated Git identity.
- Import Git LFS objects separately and verify object availability and checksums.

### Phase 3 — Monorepo integration
- Remove submodule gitlinks and `.gitmodules` entries only after the corresponding project content is committed and verified.
- Establish project manifests, ownership, local build/test commands and dependency boundaries.
- Add a root-level project index and portfolio CI matrix.
- Resolve duplicated libraries, naming collisions and incompatible toolchains without silently changing project behavior.

### Phase 4 — Verification and acceptance
- Compare source and imported file inventories.
- Verify commit ancestry, tags/releases disposition, LFS object counts, checksums and license notices.
- Run each project's own tests/builds and security checks; record unavailable toolchains as BLOCKED, not PASS.
- Validate links, schemas, package manifests, workflows and the root project registry.
- Perform a clean clone and reproduce the documented build/test workflow.

### Phase 5 — Retirement
- Produce and verify a final offline recovery bundle.
- Confirm all source projects have accepted migration records.
- Archive or delete old repositories only after explicit per-repository readiness checks.
- Retain a redirect/retirement record with the new SAEQE path and migration commit.
- Empty repositories require a separate disposition; do not delete them merely because they have no default-branch files.

## 5. Migration status vocabulary

- `NOT STARTED`: no source inventory performed.
- `INVENTORIED`: metadata and refs recorded; content audit incomplete.
- `AUDITING`: files, rights, dependencies and risk review underway.
- `READY`: source audit accepted; recovery and import plan complete.
- `IMPORTED`: content and history incorporated, but acceptance checks incomplete.
- `VERIFIED`: content, history, refs/LFS disposition and project checks evidenced.
- `BLOCKED`: required access, source, license, toolchain or evidence unavailable.
- `RETIRED`: old repository archived/deleted after verified migration and recovery.

## 6. Tooling assessment and fallback

The connected GitHub integration can inspect repository metadata, files, branches, commits, pull requests, workflow runs, create Git objects and update text files. It does not expose a general-purpose local `git clone`, `git fetch --mirror`, `git subtree`, `git lfs` or arbitrary shell/push workflow in this session. The GitHub file APIs are useful for inventory and bounded text changes, but are not a safe substitute for importing complete repositories with history and LFS.

Preferred path: run the collection script from a computer with Git, Git LFS and authenticated access to all source repositories. Produce one bundle per source repository, including mirror refs and LFS object storage. Upload the resulting migration package here or provide it through an approved file workflow. A source ZIP is acceptable only for content-only migration when loss of Git history is explicitly accepted; it is not the preferred path.

## 7. Deletion gate

An upstream repository may be retired only if all are true:
- Migration status is VERIFIED.
- Source HEAD and all in-scope refs are accounted for.
- Required Git LFS objects are present and verified.
- License and third-party notices are preserved.
- Tests/build checks have passed or a documented owner-approved exception exists.
- A clean clone of SAEQE reproduces the imported project.
- A final recovery bundle has been independently verified.
- The retirement record names the exact source repository and destination path.

This charter does not itself authorize immediate deletion of any repository.
