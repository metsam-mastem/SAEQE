# Federated Constituent Workspaces

SAEQE is the ecosystem superproject and integration authority. Constituent repositories retain independent ownership, history, issue tracking, CI, releases and source-of-truth status.

## What this integration does

- Pins each non-empty constituent repository as a Git submodule at an observed commit.
- Exposes a unified workspace when cloned with `git clone --recurse-submodules`.
- Records repository inventory, visibility, observed emptiness and pinned commit in `registry/repository-workspaces.v1.json`.
- Keeps empty repositories visible in the registry without inventing a commit or fake submodule.
- Does not copy source files into SAEQE's own Git tree and does not change any constituent repository.

## Clone

```bash
git clone --recurse-submodules https://github.com/metsam-mastem/SAEQE.git
cd SAEQE
git submodule status --recursive
```

If already cloned:

```bash
git submodule update --init --recursive
```

Private submodules require the cloning identity to have access to the private repository. In this inventory, `Dev-Factory-` is private.

## Update pins

A submodule is pinned to a specific commit. To update one workspace, fetch and check out the intended upstream commit inside that submodule, then commit the changed gitlink in SAEQE. Never update pins blindly.

## Why not duplicate all files?

A raw copy would create two competing sources of truth and lose the clean repository boundary. Submodules preserve each repository's independent history and make the superproject identify an exact reproducible composition. Git documents this model as a superproject containing references to independent repositories; subtree migration is a different choice that copies repository content into a directory and can preserve history, but requires deliberate migration and ongoing synchronization.

## Import policy

Before any future subtree/vendor import, verify:
1. repository ownership and permission;
2. license and third-party notices;
3. secrets, credentials, personal data and generated/binary assets;
4. Git LFS and external dependencies;
5. CI, build and test isolation;
6. ownership and synchronization policy;
7. a tested rollback path.

This integration is a source workspace, not a bulk copy or a claim that every file has been security-audited.

## Inventory limitations

The registry reflects 25 repositories visible to the connected GitHub integration under `metsam-mastem` at the recorded inspection. It does not prove access to repositories owned by other accounts, organizations, local devices, or disconnected services. Root-level inspection is not a full source-code, license, security or test audit.
