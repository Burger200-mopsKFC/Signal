@echo off
cd /d "%~dp0"
set "PY=runtime\python\python.exe"
"%PY%" setup.py
if errorlevel 1 goto failed
start "Signal" "runtime\python\pythonw.exe" play.py
if not errorlevel 1 exit /b
:failed
pause
