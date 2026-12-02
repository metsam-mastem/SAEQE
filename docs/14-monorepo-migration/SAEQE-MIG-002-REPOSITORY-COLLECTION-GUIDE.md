# Repository Collection and Transfer Guide

**Document ID:** SAEQE-MIG-002  
**Status:** READY FOR LOCAL EXECUTION  
**Purpose:** Collect complete source history and Git LFS objects for the SAEQE monorepo migration.

## Why local collection is required

A mirror clone preserves Git refs and commit objects. A normal ZIP download contains only a snapshot of files and loses Git history, tags and branch topology. Git LFS stores large file payloads outside ordinary Git objects, so the LFS object store must also be collected and verified.

## Requirements

- Git 2.40+ recommended
- Git LFS installed and initialized (`git lfs install`)
- Network access to GitHub
- Authenticated GitHub access to private `Dev-Factory-`
- Free disk space for all repositories, LFS objects and bundles

## Bash / macOS / Linux / Git Bash

Save as `collect-saeqe-sources.sh`, then run `bash collect-saeqe-sources.sh`.

```bash
#!/usr/bin/env bash
set -euo pipefail

OWNER="metsam-mastem"
OUT="${1:-saeqe-source-migration}"
mkdir -p "$OUT/mirrors" "$OUT/bundles" "$OUT/lfs"
REPOS=(
  "1" "4" "KAAVAAK" "HAA-D-3" "SHEED" "SssssssskiLLL"
  "STD" "VINT" "Dev-Factory-" "Atomic-Z-Customi-Z"
  "Project-Harvester-" "EKTA" "GTC" "3DCAP" "CORE-ON"
  "SAEQE"
)

command -v git >/dev/null || { echo "ERROR: git is required"; exit 1; }
git lfs version >/dev/null 2>&1 || { echo "ERROR: install Git LFS first"; exit 1; }

for name in "${REPOS[@]}"; do
  url="https://github.com/$OWNER/$name.git"
  mirror="$OUT/mirrors/$name.git"
  echo "==> Mirror: $name"
  if [ -d "$mirror" ]; then
    git -C "$mirror" remote update --prune
  else
    git clone --mirror "$url" "$mirror"
  fi

  # Fetch every LFS object reachable from all refs.
  git -C "$mirror" lfs fetch --all origin || {
    echo "BLOCKED: LFS fetch failed for $name; inspect authentication/network."
    exit 2
  }

  # Create a portable Git bundle containing all refs and history.
  git -C "$mirror" bundle create "$PWD/$OUT/bundles/$name.bundle" --all
  git -C "$mirror" bundle verify "$PWD/$OUT/bundles/$name.bundle"

  # Preserve LFS payloads separately from the Git bundle.
  if [ -d "$mirror/lfs/objects" ]; then
    mkdir -p "$OUT/lfs/$name"
    cp -a "$mirror/lfs/objects/." "$OUT/lfs/$name/"
  fi

  git -C "$mirror" show-ref > "$OUT/$name.refs.txt"
  git -C "$mirror" rev-parse --verify HEAD > "$OUT/$name.head.txt" 2>/dev/null || true
done

(
  cd "$OUT"
  find bundles lfs -type f -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS.txt
)
echo "Collection complete: $OUT"
echo "Upload the complete folder as a ZIP; do not upload only the .bundle files if LFS is used."
```

## Windows PowerShell

Save as `collect-saeqe-sources.ps1`. Run from PowerShell after installing Git for Windows and Git LFS.

```powershell
param([string]$Out = "saeqe-source-migration")
$ErrorActionPreference = "Stop"
$Owner = "metsam-mastem"
$Repos = @("1","4","KAAVAAK","HAA-D-3","SHEED","SssssssskiLLL","STD","VINT","Dev-Factory-","Atomic-Z-Customi-Z","Project-Harvester-","EKTA","GTC","3DCAP","CORE-ON","SAEQE")

if (-not (Get-Command git -ErrorAction SilentlyContinue)) { throw "Git is required." }
git lfs version | Out-Null
if ($LASTEXITCODE -ne 0) { throw "Git LFS is required." }

New-Item -ItemType Directory -Force -Path "$Out/mirrors","$Out/bundles","$Out/lfs" | Out-Null

foreach ($Name in $Repos) {
  $Mirror = "$Out/mirrors/$Name.git"
  $Url = "https://github.com/$Owner/$Name.git"
  Write-Host "==> Mirror: $Name"
  if (Test-Path $Mirror) {
    git -C $Mirror remote update --prune
  } else {
    git clone --mirror $Url $Mirror
  }
  if ($LASTEXITCODE -ne 0) { throw "Mirror clone/update failed: $Name" }

  git -C $Mirror lfs fetch --all origin
  if ($LASTEXITCODE -ne 0) { throw "LFS fetch failed: $Name" }

  git -C $Mirror bundle create "$((Resolve-Path .).Path)/$Out/bundles/$Name.bundle" --all
  if ($LASTEXITCODE -ne 0) { throw "Bundle creation failed: $Name" }

  git -C $Mirror bundle verify "$((Resolve-Path .).Path)/$Out/bundles/$Name.bundle"
  if ($LASTEXITCODE -ne 0) { throw "Bundle verification failed: $Name" }

  $Lfs = "$Mirror/lfs/objects"
  if (Test-Path $Lfs) {
    New-Item -ItemType Directory -Force -Path "$Out/lfs/$Name" | Out-Null
    Copy-Item "$Lfs/*" "$Out/lfs/$Name/" -Recurse -Force
  }
  git -C $Mirror show-ref | Out-File "$Out/$Name.refs.txt" -Encoding utf8
  git -C $Mirror rev-parse --verify HEAD 2>$null | Out-File "$Out/$Name.head.txt" -Encoding utf8
}

Get-ChildItem "$Out/bundles","$Out/lfs" -File -Recurse |
  Get-FileHash -Algorithm SHA256 |
  ForEach-Object { "$($_.Hash)  $($_.Path)" } |
  Set-Content "$Out/SHA256SUMS.txt"
Write-Host "Collection complete: $Out"
```

## Important corrections before execution

1. The repository list is a working collection scope based on the 2026-12-02 inventory. Recheck all repositories and branch refs before running; the live inventory has already shown drift (SHEED currently reports size 0).
2. The script collects all GitHub-visible refs, not just `main`, and includes the SAEQE repository as a recovery mirror.
3. Git bundles do not include Git LFS payloads; the separate `lfs/` directory is mandatory when LFS is in use.
4. The scripts intentionally stop on a failed private-repository or LFS fetch. Do not skip the failure and claim a complete backup.
5. Do not send passwords, personal access tokens or SSH private keys in chat. Authenticate with Git Credential Manager, GitHub CLI or SSH locally.
6. Do not delete or archive any source repository after collection alone. Import and verification gates in SAEQE-MIG-001 still apply.
7. If the total package is too large for chat upload, upload one repository bundle at a time, beginning with the largest/highest-priority sources, and include its LFS payload plus checksum manifest.

## Preferred migration order

1. SAEQE baseline backup (already included in the script).
2. EKTA, Atomic-Z-Customi-Z, HAA-D-3 and Dev-Factory-.
3. Project-Harvester-, GTC, 3DCAP, CORE-ON, VINT.
4. KAAVAAK, SHEED, STD, SssssssskiLLL, numeric repositories.
5. Empty repositories only after their intended role is resolved.
