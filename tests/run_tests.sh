#!/bin/bash
# Run Playwright tests with options
# Usage: ./run_tests.sh [option]
# Options: all, dashboard, search, leads, export, kanban, headless, firefox

if [ -z "$1" ] || [ "$1" = "all" ]; then
    echo "Running all tests..."
    pytest tests/ -v
elif [ "$1" = "dashboard" ]; then
    pytest tests/test_dashboard.py -v
elif [ "$1" = "search" ]; then
    pytest tests/test_search.py -v
elif [ "$1" = "leads" ]; then
    pytest tests/test_lead_operations.py -v
elif [ "$1" = "export" ]; then
    pytest tests/test_data_export.py -v
elif [ "$1" = "kanban" ]; then
    pytest tests/test_kanban.py -v
elif [ "$1" = "headless" ]; then
    HEADLESS=true pytest tests/ -v
elif [ "$1" = "firefox" ]; then
    BROWSER=firefox pytest tests/ -v
elif [ "$1" = "report" ]; then
    pytest tests/ --html=report.html --self-contained-html
    open report.html 2>/dev/null || xdg-open report.html
else
    echo "Unknown option: $1"
    echo ""
    echo "Available options:"
    echo "  all       - Run all tests"
    echo "  dashboard - Run dashboard tests only"
    echo "  search    - Run search tests only"
    echo "  leads     - Run lead operations tests only"
    echo "  export    - Run export tests only"
    echo "  kanban    - Run kanban tests only"
    echo "  headless  - Run in headless mode"
    echo "  firefox   - Run with Firefox browser"
    echo "  report    - Generate HTML report"
fi
