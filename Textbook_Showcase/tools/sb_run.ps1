# Build and run one edition instrument.
# Usage: powershell -File Textbook_Showcase\tools\sb_run.ps1 -Stem ch10_occlusion_geometry [-Promote]
# Every run is saved as the next numbered file in Textbook_Showcase_Record\runs\ (never overwritten).
# With -Promote, a run that exits 0 is also copied to Textbook_Showcase\validation\chNN_output.txt,
# the output of record quoted by the chapter.
param(
    [Parameter(Mandatory = $true)][string]$Stem,
    [string]$Id = ($Stem -replace '_.*', ''),
    [switch]$Promote
)
$ErrorActionPreference = 'Continue'
$root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$bat = 'C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat'
$build = Join-Path $env:TEMP 'sb_build'
New-Item -ItemType Directory -Force $build | Out-Null
$src = Join-Path $root "Textbook_Showcase\examples\$Stem.cpp"
$exe = Join-Path $build "$Stem.exe"
if (-not (Test-Path $src)) { Write-Output "NO SOURCE: $src"; exit 2 }
if (Test-Path $exe) { Remove-Item $exe -Force }
$cmd = "call `"$bat`" >nul 2>&1 && cd /d `"$root`" && cl /nologo /std:c++20 /EHsc /O2 /utf-8 /W4 /I Engine\include /I Textbook_Showcase\examples /Fo:`"$build\\`" /Fe:`"$exe`" `"$src`""
$log = cmd /c $cmd 2>&1 | Out-String
if (-not (Test-Path $exe)) {
    Write-Output "BUILD FAILED"
    Write-Output $log
    exit 1
}
Write-Output $log.Trim()
$runs = Join-Path $root 'Textbook_Showcase_Record\runs'
$n = 1
while (Test-Path (Join-Path $runs "${Id}_run${n}_output.txt")) { $n++ }
$outfile = Join-Path $runs "${Id}_run${n}_output.txt"
Set-Location $root
$out = & $exe 2>&1 | Out-String
$code = $LASTEXITCODE
[System.IO.File]::WriteAllText($outfile, $out, (New-Object System.Text.UTF8Encoding($false)))
Write-Output $out
Write-Output "exit=$code  saved: $outfile"
if ($Promote -and $code -eq 0) {
    $rec = Join-Path $root "Textbook_Showcase\validation\${Id}_output.txt"
    [System.IO.File]::WriteAllText($rec, $out, (New-Object System.Text.UTF8Encoding($false)))
    Write-Output "promoted: $rec"
}
exit $code
