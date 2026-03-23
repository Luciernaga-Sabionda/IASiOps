@echo off
REM IASiOPS Prototype - Quick Demo (Windows)

echo.
echo ============================================================
echo    IASiOPS Prototype - Functional Demo
echo ============================================================
echo.

echo [STEP 1] Checking for Flask and Requests...
python -c "import flask; import requests" >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install flask requests --quiet
)

echo [STEP 2] Starting API Server (Terminal 1)...
echo WARNING: Keep this terminal open. API will run on http://localhost:5000
echo.
start cmd /k "cd %~dp0.. && python app.py"

timeout /t 3

echo [STEP 3] Running Prototype Tests (Terminal 2)...
start cmd /k "cd %~dp0.. && python scripts\test_prototype.py && pause"

echo.
echo ============================================================
echo  Demo started! Check both terminal windows for results.
echo ============================================================
pause
