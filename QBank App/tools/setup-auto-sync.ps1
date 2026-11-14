# One-time setup for the automatic sync:
#   1. installs Python for this Windows user if it is missing (no admin needed), and openpyxl
#   2. registers a Windows scheduled task, "QBank Sync", that runs tools\sync.ps1 -Auto
#      every 30 minutes while you are logged in, hidden, writing sync\last-sync.log
#   3. runs one sync straight away
$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot
$Sync = Join-Path $PSScriptRoot 'sync.ps1'

Write-Host ''
Write-Host '=== 1. Python' -ForegroundColor Cyan
$py = $null
$ErrorActionPreference = 'Continue'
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
  Write-Host 'Python is not installed. Installing Python 3.12 for this user with winget...'
  winget install -e --id Python.Python.3.12 --scope user --silent --accept-package-agreements --accept-source-agreements
  $found = Get-ChildItem -Path (Join-Path $env:LOCALAPPDATA 'Programs\Python') -Filter python.exe -Recurse -ErrorAction SilentlyContinue | Select-Object -First 1
  if ($found) { $py = $found.FullName }
}
$ErrorActionPreference = 'Stop'
if (-not $py) { throw 'Python could not be installed. Install it from python.org, then run this again.' }
Write-Host ('Using ' + $py)
& $py -m pip install --user --quiet --disable-pip-version-check openpyxl pillow
if ($LASTEXITCODE -ne 0) { throw 'Installing openpyxl failed - read the message above.' }
Write-Host 'openpyxl is installed.'

Write-Host ''
Write-Host '=== 2. Scheduled task' -ForegroundColor Cyan
# the starter lives in a folder without spaces, so the task's command line needs no quoting
$dir = Join-Path $env:LOCALAPPDATA 'QBank'
New-Item -ItemType Directory -Force -Path $dir | Out-Null
$vbs = Join-Path $dir 'auto-sync.vbs'
$cmd = 'powershell -NoProfile -ExecutionPolicy Bypass -File ""' + $Sync + '"" -Auto'
$lines = @(
  'Set sh = CreateObject("WScript.Shell")',
  ('sh.Run "' + $cmd + '", 0, True')
)
Set-Content -Path $vbs -Value $lines -Encoding ASCII
$ErrorActionPreference = 'Continue'
schtasks /Create /F /TN 'QBank Sync' /SC MINUTE /MO 30 /TR ('wscript.exe ' + $vbs)
$made = ($LASTEXITCODE -eq 0)
$ErrorActionPreference = 'Stop'
if (-not $made) { throw 'Creating the scheduled task failed - read the message above.' }
try {
  $set = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Minutes 30)
  Set-ScheduledTask -TaskName 'QBank Sync' -Settings $set | Out-Null
  Write-Host 'The task also runs on battery.'
} catch {
  Write-Host 'Note: the task will only run while the laptop is plugged in.'
}
Write-Host 'Scheduled task "QBank Sync" runs every 30 minutes.'

Write-Host ''
Write-Host '=== 3. First sync' -ForegroundColor Cyan
& powershell -NoProfile -ExecutionPolicy Bypass -File $Sync
if ($LASTEXITCODE -ne 0) { throw 'The first sync had a problem (see above). The task is set up and will try again every 30 minutes.' }
