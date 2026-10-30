@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Run scripts\setup.ps1 to prepare Python first.
  exit /b 1
)
".venv\Scripts\python.exe" scripts\memory.py reader start
exit /b %ERRORLEVEL%
