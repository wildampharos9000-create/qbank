# Reads the reviewer files in To extract, by hand, in a window that always shows what it is doing.
# Free and on this PC only: it reads files and writes To extract\_READ. It never changes the workbook.
# Safe to close at any time: the next run (this one or the background sync) carries on where it stopped.
#   -Minutes N   stop after N minutes (default: keep going until every file is read)
param([int]$Minutes = 0)
$ErrorActionPreference = 'Continue'
$Root = Split-Path -Parent $PSScriptRoot

$py = $null
foreach ($c in @('py', 'python')) {
  if (Get-Command $c -ErrorAction SilentlyContinue) {
    & $c --version *> $null
    if ($LASTEXITCODE -eq 0) { $py = $c; break }
  }
}
if (-not $py) {
  $found = Get-ChildItem -Path (Join-Path $env:LOCALAPPDATA 'Programs\Python') -Filter python.exe -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1
  if ($found) { $py = $found.FullName }
}
if (-not $py) {
  Write-Host 'Python is not installed on this PC. Run SETUP-AUTO-SYNC.bat once, then try again.' -ForegroundColor Yellow
  exit 1
}
Write-Host ('Started at ' + (Get-Date -Format 'HH:mm:ss') + '. Each file gets a line with a bar; a slow file adds "still working" lines.')
Write-Host ''
$env:PYTHONUNBUFFERED = '1'
$argv = @((Join-Path $Root 'tools\intake.py'), '--window')
if ($Minutes -gt 0) { $argv += @('--minutes', [string]$Minutes) }
& $py @argv 2>&1 | ForEach-Object { Write-Host ([string]$_) }
exit 0
