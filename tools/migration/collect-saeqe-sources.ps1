param([string]$Out = "saeqe-source-migration")
$ErrorActionPreference = "Stop"
$Owner = "metsam-mastem"
$Repos = @("1","4","KAAVAAK","HAA-D-3","SHEED","SssssssskiLLL","STD","VINT","Dev-Factory-","Atomic-Z-Customi-Z","Project-Harvester-","EKTA","GTC","3DCAP","CORE-ON","2","3","HTH","H2H","-JRYAN","JRYAN","RISMAAAN","KAAVAAK-","RaYa","SAEQE")
if (-not (Get-Command git -ErrorAction SilentlyContinue)) { throw "Git is required." }
git lfs version | Out-Null
if ($LASTEXITCODE -ne 0) { throw "Git LFS is required." }
$Out = [System.IO.Path]::GetFullPath($Out)
New-Item -ItemType Directory -Force -Path "$Out/mirrors","$Out/bundles","$Out/lfs" | Out-Null
foreach ($Name in $Repos) {
  $Mirror = "$Out/mirrors/$Name.git"
  $Url = "https://github.com/$Owner/$Name.git"
  Write-Host "==> Mirror: $Name"
  if (Test-Path $Mirror) { git -C $Mirror remote update --prune } else { git clone --mirror $Url $Mirror }
  if ($LASTEXITCODE -ne 0) { throw "Mirror clone/update failed: $Name" }
  git -C $Mirror show-ref --quiet
  if ($LASTEXITCODE -ne 0) {
    "EMPTY_REPOSITORY" | Set-Content "$Out/$Name.EMPTY.txt"
    "" | Set-Content "$Out/$Name.refs.txt"
    continue
  }
  git -C $Mirror lfs fetch --all origin
  if ($LASTEXITCODE -ne 0) { throw "LFS fetch failed: $Name" }
  git -C $Mirror bundle create "$Out/bundles/$Name.bundle" --all
  if ($LASTEXITCODE -ne 0) { throw "Bundle creation failed: $Name" }
  git -C $Mirror bundle verify "$Out/bundles/$Name.bundle"
  if ($LASTEXITCODE -ne 0) { throw "Bundle verification failed: $Name" }
  $Lfs = "$Mirror/lfs/objects"
  if (Test-Path $Lfs) {
    New-Item -ItemType Directory -Force -Path "$Out/lfs/$Name" | Out-Null
    Copy-Item "$Lfs/*" "$Out/lfs/$Name/" -Recurse -Force
  }
  git -C $Mirror show-ref | Out-File "$Out/$Name.refs.txt" -Encoding utf8
  git -C $Mirror rev-parse --verify HEAD 2>$null | Out-File "$Out/$Name.head.txt" -Encoding utf8
}
# Verified bundles plus separate LFS payloads are sufficient for reconstruction.
# Remove duplicate bare mirrors from the transfer archive to reduce upload size.
Remove-Item "$Out/mirrors" -Recurse -Force
Get-ChildItem "$Out" -File -Recurse | Where-Object { $_.Name -ne "SHA256SUMS.txt" } |
  Get-FileHash -Algorithm SHA256 |
  ForEach-Object { "$($_.Hash)  $($_.Path)" } |
  Set-Content "$Out/SHA256SUMS.txt"
$Archive = "$Out.zip"
Compress-Archive -Path "$Out/*" -DestinationPath $Archive -Force
Get-FileHash $Archive -Algorithm SHA256 | ForEach-Object { "$($_.Hash)  $($_.Path)" } | Set-Content "$Archive.sha256"
Write-Host "Collection complete: $Archive"
