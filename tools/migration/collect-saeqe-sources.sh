#!/usr/bin/env bash
set -euo pipefail

OWNER="metsam-mastem"
OUT="${1:-saeqe-source-migration}"
mkdir -p "$OUT"
OUT="$(cd "$OUT" && pwd)"
mkdir -p "$OUT/mirrors" "$OUT/bundles" "$OUT/lfs"
REPOS=("1" "4" "KAAVAAK" "HAA-D-3" "SHEED" "SssssssskiLLL" "STD" "VINT" "Dev-Factory-" "Atomic-Z-Customi-Z" "Project-Harvester-" "EKTA" "GTC" "3DCAP" "CORE-ON" "2" "3" "HTH" "H2H" "-JRYAN" "JRYAN" "RISMAAAN" "KAAVAAK-" "RaYa" "SAEQE")

command -v git >/dev/null || { echo "ERROR: git is required"; exit 1; }
git lfs version >/dev/null 2>&1 || { echo "ERROR: Git LFS is required"; exit 1; }

for name in "${REPOS[@]}"; do
  url="https://github.com/$OWNER/$name.git"
  mirror="$OUT/mirrors/$name.git"
  echo "==> Mirror: $name"
  if [ -d "$mirror" ]; then git -C "$mirror" remote update --prune; else git clone --mirror "$url" "$mirror"; fi
  if ! git -C "$mirror" show-ref --quiet; then
    printf "EMPTY_REPOSITORY\\n" > "$OUT/$name.EMPTY.txt"
    : > "$OUT/$name.refs.txt"
    continue
  fi
  git -C "$mirror" lfs fetch --all origin
  git -C "$mirror" bundle create "$OUT/bundles/$name.bundle" --all
  git -C "$mirror" bundle verify "$OUT/bundles/$name.bundle"
  if [ -d "$mirror/lfs/objects" ]; then mkdir -p "$OUT/lfs/$name"; cp -a "$mirror/lfs/objects/." "$OUT/lfs/$name/"; fi
  git -C "$mirror" show-ref > "$OUT/$name.refs.txt"
  git -C "$mirror" rev-parse --verify HEAD > "$OUT/$name.head.txt" 2>/dev/null || true
done

# The verified bundles plus separate LFS payloads are sufficient for reconstruction.
# Drop duplicate bare mirrors from the transfer archive to reduce upload size.
rm -rf "$OUT/mirrors"
find "$OUT" -type f ! -name SHA256SUMS.txt ! -name "*.tar.gz" -print0 | sort -z | xargs -0 sha256sum > "$OUT/SHA256SUMS.txt"
PARENT="$(dirname "$OUT")"
BASE="$(basename "$OUT")"
tar -czf "$PARENT/$BASE.tar.gz" -C "$PARENT" "$BASE"
sha256sum "$PARENT/$BASE.tar.gz" > "$PARENT/$BASE.tar.gz.sha256"
echo "Collection complete: $PARENT/$BASE.tar.gz"
