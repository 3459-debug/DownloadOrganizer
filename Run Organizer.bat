@echo off
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
  set "PYTHON=py -3"
) else (
  set "PYTHON=python"
)
echo Download Organizer
echo.
%PYTHON% organizer.py
if errorlevel 1 (
  echo.
  echo Could not start Python. Install Python 3 and try again.
  pause
  exit /b 1
)
echo.
set /p "CHOICE=Move these files now? Type Y to confirm: "
if /I not "%CHOICE%"=="Y" (
  echo Preview only. No files were moved.
  pause
  exit /b 0
)
%PYTHON% organizer.py --move
pause
