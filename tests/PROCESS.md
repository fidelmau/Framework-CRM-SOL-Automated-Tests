# Testing Process & Framework Extension Guide

## 📋 Testing Process

### Phase 1: Setup & Preparation
1. **Environment Setup**
   - Install Python 3.9+
   - Run `setup.bat` (Windows) or `setup.sh` (Mac/Linux)
   - Verify Sol CRM running on http://localhost:5173

2. **Configuration**
   - Copy `.env.example` to `.env`
   - Update base URL if needed
   - Set browser preference (chromium/firefox/webkit)

### Phase 2: Test Development

#### Step 1: Define Test Scenario
```
Feature: User can create a new lead
Scenario: Create lead with valid data
  Given user is on dashboard
  When user clicks add lead button
  And fills form with valid data
  Then lead appears in Nuevo column
```

#### Step 2: Create Page Object
```python
# pages/new_page.py
class NewPage(BasePage):
    ELEMENT = ".selector"
    
    async def interact_element(self):
        await self.click(self.ELEMENT)
```

#### Step 3: Create Test
```python
# test_new_feature.py
@pytest.mark.asyncio
async def test_feature_name(page, new_page):
    await new_page.perform_action()
    assert result == expected
```

#### Step 4: Run & Verify
```bash
pytest tests/test_new_feature.py -v
```

### Phase 3: Execution
```bash
# Run all tests
pytest tests/

# Run with coverage
pytest tests/ --cov=tests --cov-report=html

# Run in CI/CD
HEADLESS=true pytest tests/ --junit-xml=results.xml
```

### Phase 4: Analysis & Reporting
1. Review test reports
2. Check failed tests
3. Take screenshots for debugging
4. Update test data if needed
5. Generate HTML report

---

## 🔧 Framework Extension Guide

### Adding New Test Cases

#### 1. Create New Test File

```python
# tests/test_new_feature.py
"""Tests for new feature."""
import pytest
from tests.pages.dashboard import CRMDashboard
from tests.utils.logger import logger

class TestNewFeature:
    """Test new feature."""
    
    @pytest.mark.asyncio
    async def test_new_functionality(self, dashboard: CRMDashboard):
        """Test description."""
        # Arrange
        await dashboard.load_demo_data()
        
        # Act
        result = await dashboard.perform_action()
        
        # Assert
        assert result is True
        logger.info("✓ Test passed")
```

#### 2. Add Page Object Methods

```python
# pages/dashboard.py
class CRMDashboard(BasePage):
    NEW_ELEMENT = ".new-element"
    
    async def perform_action(self):
        """Perform new action."""
        await self.click(self.NEW_ELEMENT)
        await self.page.wait_for_timeout(500)
        return True
```

#### 3. Register Test Data

```python
# data/test_data.py
NEW_TEST_DATA = {
    "field1": "value1",
    "field2": "value2"
}
```

---

### Creating New Page Objects

#### Template

```python
# pages/new_page.py
"""New page object."""
from playwright.async_api import Page
from tests.pages.base_page import BasePage
from tests.utils.logger import logger

class NewPage(BasePage):
    """Description of page."""
    
    # Locators (static strings)
    ELEMENT_1 = "#element1"
    ELEMENT_2 = ".element2"
    ELEMENT_3 = "[data-test='element3']"
    
    async def action_1(self) -> None:
        """Action 1 description."""
        logger.info("Performing action 1...")
        await self.click(self.ELEMENT_1)
        
    async def action_2(self, value: str) -> str:
        """Action 2 description."""
        logger.info(f"Performing action 2 with {value}...")
        await self.fill(self.ELEMENT_2, value)
        return await self.get_text(self.ELEMENT_3)
        
    async def get_state(self) -> dict:
        """Get current page state."""
        return {
            "element1_visible": await self.is_visible(self.ELEMENT_1),
            "element2_value": await self.get_input_value(self.ELEMENT_2),
        }
```

---

### Advanced Testing Patterns

#### 1. Parameterized Tests

```python
@pytest.mark.asyncio
@pytest.mark.parametrize("stage,expected_count", [
    ("Nuevo", 5),
    ("Contactado", 3),
    ("Ganado", 2),
])
async def test_leads_per_stage(self, dashboard, stage, expected_count):
    await dashboard.load_demo_data()
    count = await dashboard.count_leads_in_stage(stage)
    assert count == expected_count
```

#### 2. Setup/Teardown

```python
class TestFeature:
    @pytest.fixture(autouse=True)
    async def setup(self, dashboard):
        """Setup before each test."""
        await dashboard.load_demo_data()
        yield
        # Teardown after each test
        await dashboard.clear_all_data()
```

#### 3. Test Markers

```python
@pytest.mark.smoke
@pytest.mark.asyncio
async def test_critical_flow(self, dashboard):
    """This test is part of smoke suite."""
    pass

@pytest.mark.regression
@pytest.mark.asyncio
async def test_edge_case(self, dashboard):
    """This test covers regression."""
    pass
```

Run specific markers:
```bash
pytest tests/ -m smoke
pytest tests/ -m regression
```

#### 4. Error Handling

```python
@pytest.mark.asyncio
async def test_with_error_handling(self, page):
    try:
        await page.click(".non-existent")
    except Exception as e:
        logger.error(f"Error occurred: {str(e)}")
        assert "element not found" in str(e).lower()
```

---

### Continuous Integration Setup

#### GitHub Actions

```yaml
# .github/workflows/tests.yml
name: Playwright Tests

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    
    strategy:
      matrix:
        python-version: ['3.9', '3.10', '3.11']
    
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: ${{ matrix.python-version }}
      
      - name: Install dependencies
        run: |
          pip install -r tests/requirements.txt
          playwright install --with-deps
      
      - name: Run tests
        run: pytest tests/ -v --tb=short
        env:
          HEADLESS: 'true'
      
      - name: Upload reports
        if: always()
        uses: actions/upload-artifact@v3
        with:
          name: test-reports
          path: tests/reports/
```

---

### Performance Testing

```python
import time

@pytest.mark.asyncio
async def test_dashboard_load_performance(self, dashboard):
    """Test dashboard loads within acceptable time."""
    start = time.time()
    await dashboard.load()
    duration = time.time() - start
    
    assert duration < 5, f"Dashboard took {duration}s to load"
    logger.info(f"Dashboard loaded in {duration:.2f}s")
```

---

### Visual Regression Testing

```python
@pytest.mark.asyncio
async def test_visual_regression(self, page, dashboard):
    """Take screenshot for visual comparison."""
    await dashboard.load_demo_data()
    
    # Take reference screenshot
    await page.screenshot(path="tests/reports/dashboard_reference.png")
    
    # Compare with baseline
    # (requires additional tools like pixelmatch)
```

---

### API Testing (if needed)

```python
import aiohttp

@pytest.mark.asyncio
async def test_api_integration(self):
    """Test API endpoints if available."""
    async with aiohttp.ClientSession() as session:
        async with session.get("http://localhost:5173/api/leads") as resp:
            assert resp.status == 200
            data = await resp.json()
            assert isinstance(data, list)
```

---

## 📊 Test Metrics & Reporting

### Basic Metrics

```bash
# Get test count
pytest tests/ --collect-only -q

# Run with coverage
pip install pytest-cov
pytest tests/ --cov=tests --cov-report=html

# Generate detailed report
pytest tests/ --html=report.html --self-contained-html
```

### Custom Reports

```python
# conftest.py
def pytest_terminal_summary(terminalreporter, exitstatus, config):
    """Custom summary at end of test run."""
    terminalreporter.write_sep("=", "Custom Test Summary")
    terminalreporter.write_line(f"Total: {config._numcollected} tests collected")
```

---

## 🎓 Best Practices Checklist

- [ ] Use Page Object Model for all page interactions
- [ ] Create one test class per feature
- [ ] Use descriptive test names (test_should_do_something)
- [ ] Add logging for debugging
- [ ] Use fixtures for common setup
- [ ] Parametrize tests with multiple inputs
- [ ] Handle async/await properly
- [ ] Take screenshots on failure
- [ ] Keep tests independent
- [ ] Use meaningful assertions
- [ ] Comment complex logic
- [ ] Version control test files
- [ ] Update tests with feature changes
- [ ] Run tests before committing
- [ ] Use CI/CD for automated testing

---

## 🚀 Next Steps

1. **Run existing tests:**
   ```bash
   pytest tests/ -v
   ```

2. **Add new test case:**
   - Create test_new_feature.py
   - Add to pages/ if needed
   - Run and verify

3. **Integrate with CI/CD:**
   - Add GitHub Actions workflow
   - Run tests on every push

4. **Scale testing:**
   - Add API testing
   - Add visual regression
   - Add performance tests

5. **Maintain framework:**
   - Update Page Objects when UI changes
   - Keep test data fresh
   - Monitor test flakiness
   - Refactor duplication

---

**Questions? Check README.md or QUICK_START.md**
