@echo off
rem Double-click to check for WoW API updates. See README.md in this folder.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0check_updates.ps1" %*
set RESULT=%ERRORLEVEL%
echo.
pause
exit /b %RESULT%
