@echo off
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
  py -3 "%~dp0tools\serve-local.py"
  goto end
)
where python >nul 2>nul
if %errorlevel%==0 (
  python "%~dp0tools\serve-local.py"
  goto end
)
echo Python 3 was not found. Open index.html directly or install Python 3 if you need a local server.
pause
:end
