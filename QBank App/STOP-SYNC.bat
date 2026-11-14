@echo off
title QBank - stop sync
echo Stopping any QBank sync that is running...
schtasks /End /TN "QBank Sync" >nul 2>&1
powershell -NoProfile -ExecutionPolicy Bypass -Command "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*QBank App\tools\*' -and $_.ProcessId -ne $PID } | ForEach-Object { Write-Host ('  stopped ' + $_.Name); Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"
del "%~dp0sync\sync.lock" >nul 2>&1
echo Done. You can run SYNC.bat now.
pause
