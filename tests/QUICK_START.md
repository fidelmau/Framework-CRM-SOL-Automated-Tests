# Sol CRM Test Framework - Quick Start Guide

## ⚡ Quick Start (5 minutes)

### 1. Install & Setup

**Windows:**
```bash
cd c:\instagram-ai-poster
tests\setup.bat
```

**Mac/Linux:**
```bash
cd ~/instagram-ai-poster
bash tests/setup.sh
```

### 2. Ensure Sol CRM is Running

```bash
# In Sol CRM directory
npm run dev
# Should show: http://localhost:5173
```

### 3. Run All Tests

```bash
pytest tests/
```

✅ You should see 25 tests executed!

---

## 🎯 Common Commands

| Command | Description |
|---------|-------------|
| `pytest tests/` | Run all tests |
| `pytest tests/ -v` | Run all tests (verbose) |
| `pytest tests/ -s` | Run with print output |
| `pytest tests/test_dashboard.py` | Run dashboard tests only |
| `pytest tests/ -x` | Stop on first failure |
| `pytest tests/ --lf` | Run last failed tests |
| `HEADLESS=true pytest tests/` | Run in headless mode |
| `BROWSER=firefox pytest tests/` | Run with Firefox browser |

---

## 📊 Test Coverage

```
✅ Dashboard UI (10 tests)
✅ Search & Filters (5 tests)
✅ Lead Operations (5 tests)
✅ Data Export (5 tests)
✅ Kanban Board (3 tests)
═════════════════════════
   Total: 25 tests
```

---

## 📁 File Structure

```
tests/
├── README.md                  # Full documentation
├── QUICK_START.md            # This file
├── setup.bat / setup.sh      # Automated setup
├── requirements.txt          # Python packages
├── pytest.ini                # Pytest config
├── config.py                 # Test configuration
│
├── pages/                    # UI Page Objects
├── fixtures/                 # Test fixtures
├── data/                     # Test data
├── utils/                    # Helper functions
│
└── test_*.py                 # Test files (25 tests)
```

---

## 🐛 Debugging

**Show more details:**
```bash
pytest tests/ -vv -s
```

**Run with slow motion (debug mode):**
```bash
SLOW_MO=1000 pytest tests/
```

**Generate HTML report:**
```bash
pytest tests/ --html=report.html --self-contained-html
```

**Check specific test:**
```bash
pytest tests/test_dashboard.py::TestDashboard::test_dashboard_loads_successfully -v
```

---

## ❓ Troubleshooting

**Browser not found:**
```bash
playwright install chromium
```

**Tests timeout:**
```bash
TIMEOUT=60000 pytest tests/
```

**Port already in use:**
```bash
# Change in tests/.env
CRMS_BASE_URL=http://localhost:5174
```

---

## 📚 Learn More

- See [README.md](README.md) for complete documentation
- Check [config.py](config.py) for all settings
- View [pages/](pages/) for Page Object Models
- Review [test_*.py](.) for test examples

---

**Ready to test? Run:** `pytest tests/`
