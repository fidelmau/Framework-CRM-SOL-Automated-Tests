@echo off
REM Sol CRM Testing Framework - Windows Setup Script

echo ========================================
echo Sol CRM Playwright Test Framework Setup
echo ========================================
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.9+ from python.org
    exit /b 1
)

echo [1/4] Creating virtual environment...
python -m venv venv

echo [2/4] Activating virtual environment...
call venv\Scripts\activate.bat

echo [3/4] Installing Python dependencies...
pip install -r tests\requirements.txt

echo [4/4] Installing Playwright browsers...
playwright install chromium firefox webkit

echo.
echo ========================================
echo Setup completed successfully!
echo ========================================
echo.
echo To run tests:
echo   pytest tests\
echo.
echo To run specific test file:
echo   pytest tests\test_dashboard.py
echo.
echo To run with verbose output:
echo   pytest tests\ -v
echo.
echo For more options, see tests\README.md
echo.
pause
