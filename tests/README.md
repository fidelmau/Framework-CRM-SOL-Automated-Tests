# Sol CRM Testing Framework Guide

**Comprehensive Test Suite for Sol CRM Application**  
Built with Playwright 25 + Python + Pytest

---

## 📋 Table of Contents

1. [Overview](#overview)
2. [Architecture](#architecture)
3. [Setup Instructions](#setup-instructions)
4. [Test Structure](#test-structure)
5. [25 Automated Test Cases](#25-automated-test-cases)
6. [Running Tests](#running-tests)
7. [Configuration](#configuration)
8. [Best Practices](#best-practices)
9. [Troubleshooting](#troubleshooting)

---

## 🎯 Overview

This framework provides a robust, maintainable testing solution for the Sol CRM application using:
- **Playwright 25**: Cross-browser automation with Chromium, Firefox, and WebKit
- **Python**: Modern, readable test code
- **Pytest**: Powerful test runner with fixtures and plugins
- **Page Object Model (POM)**: Separated UI locators from test logic
- **Async/Await**: Efficient concurrent test execution

### Key Features
✅ 25 comprehensive automated test cases  
✅ Page Object Model for maintainability  
✅ Async test execution for performance  
✅ Configuration management via environment variables  
✅ Detailed logging and screenshot capture  
✅ Pytest fixtures for test setup/teardown  
✅ Cross-browser support  
✅ Responsive design testing  

---

## 🏗️ Architecture

### Directory Structure

```
tests/
├── conftest.py                 # Root test configuration
├── config.py                   # Test configuration management
├── pytest.ini                  # Pytest settings
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variables template
│
├── pages/                      # Page Object Models
│   ├── __init__.py
│   ├── base_page.py           # Base class for all pages
│   ├── dashboard.py           # CRM dashboard page
│   └── lead_modal.py          # Lead creation/edit modal
│
├── fixtures/                   # Pytest fixtures
│   ├── __init__.py
│   └── conftest.py            # Fixture definitions
│
├── data/                       # Test data
│   ├── __init__.py
│   └── test_data.py           # Sample leads and test data
│
├── utils/                      # Helper utilities
│   ├── __init__.py
│   ├── logger.py              # Logging setup
│   └── helpers.py             # Utility functions
│
├── reports/                    # Test output
│   ├── screenshots/           # Screenshots on failure
│   ├── logs/                  # Test execution logs
│   └── videos/                # Video recordings
│
└── test_*.py files:
    ├── test_dashboard.py      # Dashboard UI tests (10 tests)
    ├── test_search.py         # Search functionality (5 tests)
    ├── test_lead_operations.py # Lead CRUD operations (5 tests)
    ├── test_data_export.py    # Export and data tests (5 tests)
    └── test_kanban.py         # Kanban board tests (3 tests)
```

---

## 🚀 Setup Instructions

### 1. Prerequisites
- Python 3.9+
- Sol CRM app running on http://localhost:5173
- Git (optional)

### 2. Install Dependencies

```bash
# Navigate to project directory
cd c:\instagram-ai-poster

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install Python packages
pip install -r tests/requirements.txt

# Install Playwright browsers
playwright install chromium firefox webkit
```

### 3. Configuration

```bash
# Copy environment template
copy tests\.env.example tests\.env

# Edit .env with your settings
# CRMS_BASE_URL=http://localhost:5173
# BROWSER=chromium
# HEADLESS=false
```

---

## 📝 Test Structure

### Page Object Model (POM)

The framework uses POM for maintainability:

```python
# pages/dashboard.py
class CRMDashboard(BasePage):
    # Locators as class attributes
    BRAND_LOGO = "#brand-logo"
    DEMO_BUTTON = "#btn-load-demo"
    
    # Methods for page interactions
    async def load(self):
        await self.goto()
        
    async def load_demo_data(self):
        await self.click(self.DEMO_BUTTON)
```

### Test Organization

Tests are organized by feature:

```python
# test_dashboard.py
class TestDashboard:
    @pytest.mark.asyncio
    async def test_dashboard_loads_successfully(self, dashboard):
        assert await dashboard.is_visible(dashboard.BRAND_LOGO)
```

### Fixtures

Fixtures provide test setup:

```python
# conftest.py
@pytest.fixture
async def dashboard(page):
    dashboard = CRMDashboard(page)
    await dashboard.load()
    return dashboard
```

---

## ✅ 25 Automated Test Cases

### Dashboard & UI Tests (10 tests)

| # | Test Name | Purpose |
|---|-----------|---------|
| 1 | test_dashboard_loads_successfully | Verify dashboard loads without errors |
| 2 | test_brand_logo_visible | Verify brand logo displays |
| 3 | test_demo_button_visible | Verify demo button is accessible |
| 4 | test_export_csv_button_visible | Verify CSV export button exists |
| 5 | test_clear_all_button_visible | Verify clear all button is visible |
| 6 | test_search_input_visible | Verify search input field exists |
| 7 | test_kpi_metrics_visible | Verify all KPI metrics display |
| 8 | test_kanban_columns_visible | Verify all 5 Kanban columns |
| 9 | test_load_demo_data | Verify demo data loads correctly |
| 10 | test_kpi_values_update_with_demo_data | Verify KPIs update with demo data |

### Search & Filter Tests (5 tests)

| # | Test Name | Purpose |
|---|-----------|---------|
| 11 | test_search_input_accepts_text | Verify search field accepts input |
| 12 | test_search_filters_by_name | Verify search filters by lead name |
| 13 | test_clear_search | Verify search can be cleared |
| 14 | test_search_empty_result | Verify search handles no matches |
| 15 | test_search_by_company | Verify search filters by company |

### Lead Operations Tests (5 tests)

| # | Test Name | Purpose |
|---|-----------|---------|
| 16 | test_clear_all_data_before_tests | Verify clear all functionality |
| 17 | test_lead_modal_opens | Verify lead creation modal opens |
| 18 | test_fill_lead_form_basic | Verify form accepts lead data |
| 19 | test_lead_persistence_in_stage | Verify leads persist after refresh |
| 20 | test_lead_stage_distribution | Verify leads across all stages |

### Data Export Tests (5 tests)

| # | Test Name | Purpose |
|---|-----------|---------|
| 21 | test_export_to_csv_button_available | Verify export button visible |
| 22 | test_csv_export_generates_file | Verify CSV file is generated |
| 23 | test_clear_all_removes_all_leads | Verify clear removes all data |
| 24 | test_demo_data_reload | Verify demo data can be reloaded |
| 25 | test_local_storage_persistence | Verify data persists in storage |

### Kanban Board Tests (3 tests alternative)

| # | Test Name | Purpose |
|---|-----------|---------|
| 20* | test_all_kanban_stages_exist | Verify all stages present |
| 21* | test_leads_display_in_stages | Verify leads in correct stages |
| 22* | test_kanban_board_responsive | Verify responsive design |

---

## 🧪 Running Tests

### Run All Tests

```bash
pytest tests/
```

### Run Specific Test File

```bash
pytest tests/test_dashboard.py
pytest tests/test_search.py
```

### Run Specific Test

```bash
pytest tests/test_dashboard.py::TestDashboard::test_dashboard_loads_successfully
```

### Run with Options

```bash
# Verbose output
pytest tests/ -v

# Show print statements
pytest tests/ -s

# Stop on first failure
pytest tests/ -x

# Run only last failed tests
pytest tests/ --lf

# Run with specific marker
pytest tests/ -m asyncio

# Parallel execution (requires pytest-xdist)
pytest tests/ -n auto

# Generate HTML report
pytest tests/ --html=report.html

# Headless mode
HEADLESS=true pytest tests/

# Specific browser
BROWSER=firefox pytest tests/
```

### Test Markers

```bash
# Run smoke tests
pytest tests/ -m smoke

# Run regression tests
pytest tests/ -m regression

# Skip async tests
pytest tests/ -m "not asyncio"
```

---

## ⚙️ Configuration

### Environment Variables

Create `tests/.env` file:

```env
# Application URL
CRMS_BASE_URL=http://localhost:5173

# Browser settings
BROWSER=chromium              # chromium, firefox, webkit
HEADLESS=false                # true for headless mode
SLOW_MO=0                     # Slow down in ms (for debugging)

# Timeouts
TIMEOUT=30000                 # 30 seconds

# Capture options
SCREENSHOT_ON_FAILURE=true
VIDEO_ON_FAILURE=true
TRACE_ON_FAILURE=true
```

### config.py

```python
# tests/config.py
@dataclass
class Config:
    BASE_URL = "http://localhost:5173"
    HEADLESS = False
    TIMEOUT = 30000
    BROWSER = "chromium"
```

---

## 💡 Best Practices

### 1. **Use Page Object Model**
- Keep selectors in page classes
- Write methods for interactions
- Don't hardcode selectors in tests

```python
# ✅ Good
await dashboard.load_demo_data()

# ❌ Bad
await page.click("#btn-load-demo")
```

### 2. **Use Fixtures for Setup**
- Fixtures provide reusable setup
- Clean teardown automatically
- Share fixtures across tests

```python
# ✅ Good
async def test_something(dashboard):
    await dashboard.load_demo_data()

# ❌ Bad
async def test_something():
    page = await browser.new_page()
    await page.goto("http://localhost:5173")
```

### 3. **Add Explicit Waits**
- Use page.wait_for_* methods
- Add waits after actions
- Avoid sleep() when possible

```python
# ✅ Good
await page.wait_for_selector(".lead-card")
await page.wait_for_load_state("networkidle")

# ❌ Bad
await page.wait_for_timeout(5000)
```

### 4. **Use Meaningful Assertions**
- Clear error messages
- Assert one thing per test
- Use descriptive test names

```python
# ✅ Good
assert actual_count == expected_count, f"Expected {expected_count}, got {actual_count}"

# ❌ Bad
assert count
```

### 5. **Logging**
- Use logger instead of print
- Log at appropriate levels
- Include relevant context

```python
# ✅ Good
logger.info(f"Loading demo data with {count} leads")

# ❌ Bad
print("Loading demo")
```

---

## 🛠️ Troubleshooting

### Issue: Tests fail with timeout

**Solution:**
```bash
# Increase timeout
TIMEOUT=60000 pytest tests/

# Or use slow_mo for debugging
SLOW_MO=1000 pytest tests/
```

### Issue: Browser not found

**Solution:**
```bash
# Install browsers
playwright install chromium firefox webkit

# Or install specific browser
playwright install chromium
```

### Issue: Element not found

**Solution:**
```python
# Increase wait time
await page.wait_for_selector(selector, timeout=60000)

# Or use different selector strategy
await page.locator("text=Demo Leads").click()
```

### Issue: Tests run slowly

**Solution:**
```bash
# Run in parallel (install pytest-xdist first)
pip install pytest-xdist
pytest tests/ -n auto

# Run headless
HEADLESS=true pytest tests/

# Use faster browser
BROWSER=chromium pytest tests/
```

### Issue: Screenshot/Video not captured

**Solution:**
```bash
# Verify reports directory exists
mkdir -p tests/reports

# Enable capture in .env
SCREENSHOT_ON_FAILURE=true
VIDEO_ON_FAILURE=true
```

---

## 📊 Test Report

After running tests, check reports:

```bash
# View logs
cat tests/reports/*.log

# View screenshots
# Open tests/reports/screenshot_*.png

# Generate HTML report
pytest tests/ --html=report.html --self-contained-html
```

---

## 🔄 Continuous Integration

### GitHub Actions Example

```yaml
name: Playwright Tests
on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - run: pip install -r tests/requirements.txt
      - run: playwright install --with-deps
      - run: pytest tests/ --html=report.html
      - uses: actions/upload-artifact@v3
        if: always()
        with:
          name: playwright-report
          path: report.html
```

---

## 📚 Additional Resources

- [Playwright Documentation](https://playwright.dev/python/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Page Object Model Pattern](https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/)
- [Async/Await in Python](https://docs.python.org/3/library/asyncio.html)

---

## 👥 Support

For issues or questions:
1. Check the [Troubleshooting](#troubleshooting) section
2. Review test logs in `tests/reports/`
3. Check Playwright browser version: `playwright --version`
4. Verify Sol CRM is running: `http://localhost:5173`

---

**Happy Testing! 🎉**
