@echo off
cd /d "%~dp0"
start "NeetSakha" http://localhost:8000/index.html
py -3 -m http.server 8000
if errorlevel 1 python -m http.server 8000
pause
