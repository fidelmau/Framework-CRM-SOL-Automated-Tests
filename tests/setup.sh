#!/bin/bash
# Sol CRM Testing Framework - Unix/Mac Setup Script

echo "========================================"
echo "Sol CRM Playwright Test Framework Setup"
echo "========================================"
echo ""

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3.9+ from python.org"
    exit 1
fi

echo "[1/4] Creating virtual environment..."
python3 -m venv venv

echo "[2/4] Activating virtual environment..."
source venv/bin/activate

echo "[3/4] Installing Python dependencies..."
pip install -r tests/requirements.txt

echo "[4/4] Installing Playwright browsers..."
playwright install chromium firefox webkit

echo ""
echo "========================================"
echo "Setup completed successfully!"
echo "========================================"
echo ""
echo "To run tests:"
echo "  pytest tests/"
echo ""
echo "To run specific test file:"
echo "  pytest tests/test_dashboard.py"
echo ""
echo "To run with verbose output:"
echo "  pytest tests/ -v"
echo ""
echo "For more options, see tests/README.md"
echo ""
