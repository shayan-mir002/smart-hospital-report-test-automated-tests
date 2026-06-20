# Quick Start Guide - Selenium GUI Tests

## 5-Minute Setup

### Step 1: Install Dependencies
```bash
cd "d:\AST PROJECT\SmartReport\sda project\project_source_code\tests"
pip install -r requirements-gui.txt
```

### Step 2: Start Flask Application
```bash
cd ..
python app.py
```

The app will be available at `http://localhost:5000`

### Step 3: Run Tests
```bash
cd tests
pytest -v
```

## Common Commands

### Run All Tests
```bash
pytest -v
```

### Run Specific Test Category
```bash
pytest -m auth -v          # Authentication tests
pytest -m navigation -v    # Navigation tests
pytest -m admin -v         # Admin tests
pytest -m forms -v         # Form tests
```

### Run Single Test File
```bash
pytest test_authentication.py -v
pytest test_doctor.py -v
```

### Run Tests in Parallel (Faster)
```bash
pytest -n auto -v
```

### Run with HTML Report
```bash
pip install pytest-html
pytest --html=report.html --self-contained-html -v
```

### Run Headless (No Browser Window)
Edit `conftest.py` line 20, uncomment:
```python
options.add_argument("--headless")
```

Then run:
```bash
pytest -v
```

### Run Tests Matching Pattern
```bash
pytest -k "login" -v           # Only login tests
pytest -k "dashboard" -v       # Only dashboard tests
pytest -k "not logout" -v      # Exclude logout tests
```

## Test Statistics

| Category | Tests | Files |
|----------|-------|-------|
| Authentication | 12 | test_authentication.py |
| Navigation | 15 | test_navigation.py |
| Admin | 10 | test_admin.py |
| Doctor | 12 | test_doctor.py |
| Patient | 15 | test_patient.py |
| Lab Tech | 14 | test_labtech.py |
| Forms | 20 | test_forms.py |
| Advanced | 16 | test_advanced_scenarios.py |
| **TOTAL** | **114** | **8 files** |

## Test Users

```
Admin:    admin / password
Doctor:   doctor / password
Patient:  patient / password
LabTech:  labtech / password
```

## Troubleshooting

### Tests Won't Run
```bash
# Check Python version
python --version  # Should be 3.8+

# Reinstall dependencies
pip install --upgrade -r requirements-gui.txt

# Check if Flask is running
# Visit http://localhost:5000 in browser
```

### Chrome Window Appears/Disappears Rapidly
```bash
# Normal behavior - tests open and close browser automatically
# To see what's happening, add waits or run headless
```

### Port 5000 Already in Use
```bash
# Kill process on port 5000
# On Windows: netstat -ano | findstr :5000
# Or change port in conftest.py base_url fixture
```

## File Structure

```
tests/
├── conftest.py                    # Pytest configuration and fixtures
├── test_authentication.py         # Login/Register/Logout tests
├── test_navigation.py            # Page navigation tests
├── test_admin.py                 # Admin panel tests
├── test_doctor.py                # Doctor portal tests
├── test_patient.py               # Patient portal tests
├── test_labtech.py               # Lab technician tests
├── test_forms.py                 # Form interaction tests
├── test_advanced_scenarios.py    # Complex workflow tests
├── pytest.ini                    # Pytest configuration
├── requirements-gui.txt          # Test dependencies
├── README_SELENIUM_TESTS.md      # Full documentation
└── QUICK_START.md               # This file
```

## Next Steps

1. **Run all tests**: `pytest -v`
2. **Review results**: Check console output and HTML report
3. **Fix any failures**: Check Flask app logs and test output
4. **Extend tests**: Add new tests to test_*.py files as needed
5. **CI/CD Integration**: Use GitHub Actions or your preferred CI/CD

## Documentation

- **Full docs**: See `README_SELENIUM_TESTS.md`
- **Configuration**: See `conftest.py`
- **Test categories**: See pytest markers in `pytest.ini`

## Support

For detailed information, issues, or extensions:
1. Check `README_SELENIUM_TESTS.md` for comprehensive guide
2. Review test examples in test_*.py files
3. Check Flask application logs
4. Verify test data is initialized in database

## Tips & Tricks

**See test execution in real-time**:
```bash
pytest -v -s
```

**Stop on first failure**:
```bash
pytest -x -v
```

**Show local variables on failure**:
```bash
pytest -l -v
```

**Verbose output with full traceback**:
```bash
pytest -vv --tb=long
```

**Run and measure performance**:
```bash
pytest -v --durations=10
```

---

**Ready to test?** Run: `pytest -v`
