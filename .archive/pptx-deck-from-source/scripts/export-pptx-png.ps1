param(
  [Parameter(Mandatory=$true)][string]$Pptx,
  [Parameter(Mandatory=$true)][string]$OutDir
)
$ErrorActionPreference = 'Stop'
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
$src = (Resolve-Path $Pptx).Path
$copy = Join-Path $OutDir 'review-copy.pptx'
Copy-Item $src $copy -Force
$app = New-Object -ComObject PowerPoint.Application
try {
  $deck = $app.Presentations.Open($copy, $true, $false, $false)
  try {
    $deck.Export($OutDir, 'PNG', 1280, 720)
  } finally {
    $deck.Close()
  }
} finally {
  $app.Quit()
}
Get-ChildItem -Path $OutDir -Filter *.PNG | Sort-Object Name | ForEach-Object { $_.FullName }
