@echo off
title Diabetes Prediction
cd /d "%~dp0"
if not exist venv\Scripts\python.exe (
  echo First start: setting up. This takes a few minutes.
  python -m venv venv
  if errorlevel 1 goto failed
)
venv\Scripts\python.exe -m pip install -q -r requirements.txt
if errorlevel 1 goto failed
echo Open http://127.0.0.1:8050 in your browser. Close this window to stop the app.
start "" /min cmd /c "timeout /t 6 >nul & start http://127.0.0.1:8050"
venv\Scripts\python.exe app.py
pause
exit /b 0
:failed
echo Setup did not work. Check that Python is installed and that you are online.
pause
exit /b 1
