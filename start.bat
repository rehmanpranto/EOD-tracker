@echo off
REM Start the Flask backend and open the browser

echo.
echo ========================================
echo   Cold Call Tracker - Backend Startup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://www.python.org
    pause
    exit /b 1
)

echo Starting Flask backend...
echo.

REM Start Flask app
python app.py
