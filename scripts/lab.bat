@echo off
rem Finds Python and passes the command on to lab.py.
setlocal
cd /d "%~dp0.."
set "PY="
py -3 -c "import sys" >nul 2>nul && set "PY=py -3"
if defined PY goto found
python -c "import sys" >nul 2>nul && set "PY=python"
if defined PY goto found
echo.
echo FAIL: Python was not found.
echo.
echo Install Python from https://www.python.org/downloads/
echo or run:  winget install Python.Python.3.13
echo Then close this window, open a new one, and run setup again.
echo.
if not defined CI pause
exit /b 1

:found
%PY% lab.py %*
set "CODE=%ERRORLEVEL%"
if not defined CI pause
exit /b %CODE%
