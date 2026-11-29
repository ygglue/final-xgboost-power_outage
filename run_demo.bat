@echo off
rem One-click start for the outage risk demo.
rem Starts the local server and opens the page in your browser once it is ready.
cd /d "%~dp0"
title Outage risk demo (close this window to stop)

where python >nul 2>nul
if errorlevel 1 (
  echo Python was not found. Install Python 3.10 or newer, then run this file again.
  pause
  exit /b 1
)

rem Open the browser when the server answers (it needs a few seconds to load the model).
start "" /b powershell -NoProfile -WindowStyle Hidden -Command ^
  "for ($i=0; $i -lt 60; $i++) { try { Invoke-WebRequest -UseBasicParsing http://127.0.0.1:8000/api/dates -TimeoutSec 2 | Out-Null; Start-Process 'http://127.0.0.1:8000'; break } catch { Start-Sleep -Seconds 1 } }"

echo Starting the demo. The page opens in your browser when it is ready.
echo Close this window to stop the demo.
python app\server.py --port 8000
pause
