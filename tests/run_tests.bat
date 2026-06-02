@echo off
REM Run Playwright tests with options
REM Usage: run_tests.bat [option]
REM Options: all, dashboard, search, leads, export, kanban, headless, firefox

if "%1"=="" (
    echo Running all tests...
    pytest tests/ -v
) else if "%1"=="all" (
    pytest tests/ -v
) else if "%1"=="dashboard" (
    pytest tests/test_dashboard.py -v
) else if "%1"=="search" (
    pytest tests/test_search.py -v
) else if "%1"=="leads" (
    pytest tests/test_lead_operations.py -v
) else if "%1"=="export" (
    pytest tests/test_data_export.py -v
) else if "%1"=="kanban" (
    pytest tests/test_kanban.py -v
) else if "%1"=="headless" (
    set HEADLESS=true
    pytest tests/ -v
) else if "%1"=="firefox" (
    set BROWSER=firefox
    pytest tests/ -v
) else if "%1"=="report" (
    pytest tests/ --html=report.html --self-contained-html
    start report.html
) else (
    echo Unknown option: %1
    echo.
    echo Available options:
    echo   all       - Run all tests
    echo   dashboard - Run dashboard tests only
    echo   search    - Run search tests only
    echo   leads     - Run lead operations tests only
    echo   export    - Run export tests only
    echo   kanban    - Run kanban tests only
    echo   headless  - Run in headless mode
    echo   firefox   - Run with Firefox browser
    echo   report    - Generate HTML report
)
