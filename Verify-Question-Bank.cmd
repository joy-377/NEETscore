@echo off
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
  py -3 "%~dp0tools\verify-bank.py"
  pause
  goto end
)
where python >nul 2>nul
if %errorlevel%==0 (
  python "%~dp0tools\verify-bank.py"
  pause
  goto end
)
echo Python 3 not found. The website still works in a supported browser without Python.
pause
:end
