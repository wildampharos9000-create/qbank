# QBank sync - the whole round trip:
#   1. download what the phone uploaded (sync/phone-edits.json)
#   2. write the phone's card edits into MASTER Question Bank.xlsx (backs up first)
#   3. rebuild the app data from the workbook and the vault
#   4. upload the app, the readable bank copy (bank/) and the vault notes (notes/) to GitHub
#   5. (background run only) read new reviewer files in To extract (tools\intake.py).
#      By hand that is READ-REVIEWERS.bat, so a manual sync is quick and the window is never silent.
#   Last, in both runs: tools\context.py updates the work record in QBANK\_CONTEXT.
# -Auto is the unattended run the scheduled task starts: no questions, a log instead of a window.
param([switch]$Auto)
$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot
$Bank = Split-Path -Parent $Root
$SyncDir = Join-Path $Root 'sync'
New-Item -ItemType Directory -Force -Path $SyncDir | Out-Null

# one sync at a time: a second one started while the first is still uploading just stops
try {
  $lock = [System.IO.File]::Open((Join-Path $SyncDir 'sync.lock'), 'OpenOrCreate', 'ReadWrite', 'None')
} catch {
  Write-Host 'Another sync is already running; this one stops here.'
  exit 0
}

if ($Auto) { Start-Transcript -Path (Join-Path $SyncDir 'last-sync.log') -Force | Out-Null }
. (Join-Path $PSScriptRoot 'node-setup.ps1')
Set-Location $Root

# run a program and show (and log) everything it prints, errors included.
# In a window (not -Auto) it runs through tools\progress.js, which adds a line
# "... still working (1 min 20 s)" whenever the program has been quiet for 15 seconds.
$ProgressJs = Join-Path $PSScriptRoot 'progress.js'
function Invoke-Tool([string]$exe, [string[]]$argv) {
  $ErrorActionPreference = 'Continue'
  if ((-not $Auto) -and (Test-Path $ProgressJs) -and (Get-Command node -ErrorAction SilentlyContinue)) {
    $all = @($ProgressJs, '--every', '15', '--', $exe) + $argv
    & node @all 2>&1 | ForEach-Object { Write-Host ([string]$_) }
  } else {
    & $exe @argv 2>&1 | ForEach-Object { Write-Host ([string]$_) }
  }
  return $LASTEXITCODE
}

# a bar that shows how far the sync is:  [#####---------------] Step 1 of 4 - Downloading the phone edits
if ($Auto) { $StepTotal = 5 } else { $StepTotal = 4 }
function Show-Step([int]$n, [string]$title) {
  $w = 20
  $done = [int][math]::Floor($w * ($n - 1) / $StepTotal)
  $bar = '[' + ('#' * $done) + ('-' * ($w - $done)) + ']'
  Write-Host ''
  Write-Host ($bar + ' Step ' + $n + ' of ' + $StepTotal + ' - ' + $title + '  (' + (Get-Date -Format 'HH:mm:ss') + ')') -ForegroundColor Cyan
}

$failed = $false

Show-Step 1 'Downloading the phone edits'
$pull = Invoke-Tool 'node' @((Join-Path $Root 'tools\sync-pull.js'))
if ($pull -eq 1) { Write-Host 'Could not download from GitHub (see above).' -ForegroundColor Yellow; $failed = $true }

# Python: 'py' first, because on Windows a bare 'python' can be the Microsoft Store placeholder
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
if ($py) {
  & $py -c 'import openpyxl, PIL' *> $null
  if ($LASTEXITCODE -ne 0) { & $py -m pip install --user --quiet --disable-pip-version-check openpyxl pillow *> $null }
  # build-data finds Python for the figure conversion through PATH
  $env:PATH = (Split-Path -Parent ((Get-Command $py).Source)) + ';' + $env:PATH
}
$ErrorActionPreference = 'Stop'

if ($pull -eq 0) {
  if (-not $py) {
    Write-Host 'Python is not installed on this PC, so the edits cannot be written into the workbook.' -ForegroundColor Yellow
    Write-Host 'Run SETUP-AUTO-SYNC.bat, or install Python from python.org (tick "Add to PATH").' -ForegroundColor Yellow
  } else {
    Show-Step 2 'Checking the edits against the workbook'
    $edits = Join-Path $SyncDir 'phone-edits.json'
    $tool = Join-Path $Root 'tools\apply_card_edits.py'
    $chk = Invoke-Tool $py @($tool, $edits, '--folder', $Bank)
    if ($chk -eq 0) {
      if ($Auto) { $ans = 'Y' } else { $ans = Read-Host 'Write these changes into MASTER Question Bank.xlsx? (Y/N)' }
      if ($ans -match '^[Yy]') {
        $w = Invoke-Tool $py @($tool, $edits, '--folder', $Bank, '--write')
        if ($w -ne 0) { Write-Host 'Writing the workbook failed. If it is open in Excel, close it; the next sync tries again.' -ForegroundColor Yellow; $failed = $true }
      } else {
        Write-Host 'Not written. The edits stay on the phone and on GitHub until the next sync.'
      }
    } elseif ($chk -eq 1) {
      Write-Host 'Some edits were refused (see above), so nothing was written.' -ForegroundColor Yellow
      $failed = $true
    }
  }
}

# Card types: the classifier's sure ones are written here without asking (tools\classify.py
# --type-only --apply; a backup is made first when it changes anything). Topic and subtopic are
# never changed here: those stay suggestions (CLASSIFY-CARDS.bat). Runs only when the workbook
# changed since the classifier last looked, and can never fail the sync.
$master = Join-Path $Bank 'MASTER Question Bank.xlsx'
$clsStamp = Join-Path $Root 'classify\last-type-check.txt'
if ($py -and (Test-Path $master) -and (Test-Path (Join-Path $Root 'tools\classify.py'))) {
  if ((-not (Test-Path $clsStamp)) -or ((Get-Item $master).LastWriteTime -gt (Get-Item $clsStamp).LastWriteTime)) {
    Write-Host ''
    Write-Host 'Checking the card types of new and changed cards'
    $c = Invoke-Tool $py @((Join-Path $Root 'tools\classify.py'), '--type-only', '--apply')
    if ($c -eq 0) { Set-Content -Path $clsStamp -Value (Get-Date -Format 'yyyy-MM-dd HH:mm:ss') -Encoding ASCII }
    else { Write-Host 'Card types were not checked this time (see above); the next sync tries again.' -ForegroundColor Yellow }
  }
}

Show-Step 3 'Building the app data (the slowest step, often 1 to 3 minutes)'
$b = Invoke-Tool 'node' @((Join-Path $Root 'tools\build-data.js'))
if ($b -ne 0) {
  Write-Host 'Building the app data failed (see above). Nothing was uploaded.' -ForegroundColor Red
  $failed = $true
} else {
  Show-Step 4 'Uploading to GitHub'
  if ($Auto) { $pa = @((Join-Path $Root 'tools\publish.js'), '--skip-if-same', '--notes', 'Synced from the PC') }
  else { $pa = @((Join-Path $Root 'tools\publish.js')) + $args }
  $u = Invoke-Tool 'node' $pa
  if ($u -ne 0) { Write-Host 'Uploading failed (see above). The next sync tries again.' -ForegroundColor Red; $failed = $true }
}

# Step 5 belongs to the background run only. The sync itself is over here, so the lock is
# released first: a SYNC.bat started by hand while the files are being read is not turned away.
$lock.Close(); $lock = $null
if ($Auto) {
  Show-Step 5 'Reading new reviewer files in To extract (free, on this PC)'
  # never changes the result of the sync: it only reads files and writes To extract\_READ
  if ($py) {
    $null = Invoke-Tool $py @((Join-Path $Root 'tools\intake.py'), '--minutes', '24')
  } else {
    Write-Host 'Python is not installed, so the reviewer files were not read.'
  }
} else {
  Write-Host ''
  Write-Host ('[' + ('#' * 20) + '] All ' + $StepTotal + ' steps done.') -ForegroundColor Cyan
  Write-Host 'Reviewer files in To extract are read by the background sync, or by READ-REVIEWERS.bat.'
}

# Work record: QBANK\_CONTEXT\STATE.md and logs\auto-changes.md (tools\context.py).
# Only reads files; it can never fail the sync.
if ($py -and (Test-Path (Join-Path $Root 'tools\context.py'))) {
  Write-Host ''
  Write-Host 'Updating the work record (_CONTEXT\STATE.md)'
  $null = Invoke-Tool $py @((Join-Path $Root 'tools\context.py'))
}

# Project files (app code, tools, work record, skills) go to GitHub with Git (tools\git-save.ps1).
# It can never fail the sync.
if (Test-Path (Join-Path $PSScriptRoot 'git-save.ps1')) {
  Write-Host ''
  Write-Host 'Saving the project files to GitHub'
  $ErrorActionPreference = 'Continue'
  try { & powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'git-save.ps1') 2>&1 | ForEach-Object { Write-Host ([string]$_) } } catch { Write-Host ('Not saved: ' + $_) }
  $ErrorActionPreference = 'Stop'
}

Write-Host ''
if ($failed) { Write-Host ('Sync finished WITH PROBLEMS at ' + (Get-Date -Format 'yyyy-MM-dd HH:mm')) -ForegroundColor Red }
else { Write-Host ('Sync finished OK at ' + (Get-Date -Format 'yyyy-MM-dd HH:mm')) -ForegroundColor Green }
if ($Auto) { Stop-Transcript | Out-Null }
if ($lock) { $lock.Close() }
if ($failed) { exit 1 } else { exit 0 }
