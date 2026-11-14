@echo off
title QBank - sync
echo ============================================================
echo  QBank - sync the phone, the workbook, the vault and GitHub
echo   Step 1. downloads the edits made on the phone
echo   Step 2. writes them into MASTER Question Bank.xlsx (asks first)
echo   Step 3. rebuilds the app data
echo   Step 4. uploads the app, the bank copy and the vault notes
echo  A bar shows the step it is on. If a step is quiet for 15
echo  seconds, a "still working" line shows it has not stopped.
echo  (Reading the reviewer files is now READ-REVIEWERS.bat.)
echo ============================================================
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0tools\sync.ps1" %*
if errorlevel 1 (
  echo.
  echo Something failed - read the message above.
) else (
  echo.
  echo Done. On the phone: Settings, Check for updates.
)
pause
