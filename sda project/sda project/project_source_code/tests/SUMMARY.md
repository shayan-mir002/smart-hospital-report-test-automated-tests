# Selenium GUI Test Suite - Complete Summary

## Project Overview

A comprehensive automated GUI test suite for the **Smart Hospital Report Management System (SHRTMS)** using **Selenium WebDriver** and **Pytest**.

### Key Features

✅ **114 Test Cases** across 8 test modules
✅ **Supports Multiple User Roles**: Admin, Doctor, Patient, Lab Technician
✅ **Comprehensive Coverage**: Authentication, Navigation, Forms, Workflows
✅ **Easy Execution**: Simple commands with multiple execution modes
✅ **Detailed Reporting**: HTML reports, coverage reports, logs
✅ **Parallel Execution**: Run tests faster with parallel workers
✅ **CI/CD Ready**: Compatible with GitHub Actions, Jenkins, etc.
✅ **Well Documented**: Extensive guides and examples

---

## Test Suite Structure

### Test Files (114 Total Tests)

| Module | File | Tests | Focus |
|--------|------|-------|-------|
| Authentication | `test_authentication.py` | 12 | Login, Register, Logout |
| Navigation | `test_navigation.py` | 15 | Page Navigation, Menus |
| Admin | `test_admin.py` | 10 | Management Features |
| Doctor | `test_doctor.py` | 12 | Doctor Portal |
| Patient | `test_patient.py` | 15 | Patient Portal |
| Lab Tech | `test_labtech.py` | 14 | Lab Technician Portal |
| Forms | `test_forms.py` | 20 | Form Interactions |
| Advanced | `test_advanced_scenarios.py` | 16 | Complex Workflows |
| **TOTAL** | **8 files** | **114** | **Full Coverage** |

### Configuration Files

| File | Purpose |
|------|---------|
| `conftest.py` | Pytest fixtures and configuration |
| `pytest.ini` | Pytest settings and markers |
| `requirements-gui.txt` | Python package dependencies |
| `__init__.py` | Package initialization |

### Documentation Files

| File | Purpose |
|------|---------|
| `README_SELENIUM_TESTS.md` | Comprehensive documentation |
| `QUICK_START.md` | Quick start guide |
| `run_tests.bat` | Windows test execution script |
| `run_tests.sh` | Linux/Mac test execution script |
| `SUMMARY.md` | This file |

---

## Installation & Setup

### Prerequisites
- Python 3.8+
- Chrome browser
- Pip (Python package manager)

### Step-by-Step Setup

```bash
# 1. Navigate to tests directory
cd "d:\AST PROJECT\SmartReport\sda project\project_source_code\tests"

# 2. Install dependencies
pip install -r requirements-gui.txt

# 3. Start Flask application (in another terminal)
cd ..
python app.py

# 4. Run tests (back in tests directory)
cd tests
pytest -v
```

---

## Running Tests

### Using Batch Script (Windows)
```bash
run_tests.bat
```
- Interactive menu-driven execution
- Supports all test configurations
- No command-line knowledge needed

### Using Shell Script (Linux/Mac)
```bash
chmod +x run_tests.sh
./run_tests.sh
```

### Direct Pytest Commands

#### Run All Tests
```bash
pytest -v
```

#### Run by Category
```bash
pytest -m auth -v       # Authentication only
pytest -m navigation -v # Navigation only
pytest -m admin -v      # Admin only
pytest -m doctor -v     # Doctor only
pytest -m patient -v    # Patient only
pytest -m labtech -v    # Lab tech only
pytest -m forms -v      # Forms only
```

#### Run Specific File
```bash
pytest test_authentication.py -v
pytest test_doctor.py::TestDoctorFunctionality::test_doctor_dashboard_loads -v
```

#### Parallel Execution (Faster)
```bash
pytest -n auto -v          # Use all CPU cores
pytest -n 4 -v            # Use 4 workers
```

#### Generate Reports
```bash
# HTML Report
pytest --html=report.html --self-contained-html -v

# Coverage Report
pytest --cov=. --cov-report=html -v

# Both
pytest --html=report.html --cov=. --cov-report=html -v
```

#### Headless Mode (No Browser Window)
```bash
# Edit conftest.py to uncomment headless option, then:
pytest -v
```

---

## Test Scenarios

### 1. Authentication Tests (12 Tests)
✓ Valid login for all user roles
✓ Invalid login scenarios
✓ New patient registration
✓ Duplicate username detection
✓ Logout functionality
✓ Session management

**Coverage**: `test_authentication.py`

### 2. Navigation Tests (15 Tests)
✓ Dashboard access (all roles)
✓ Protected page restrictions
✓ Navigation menu functionality
✓ Page title consistency
✓ Breadcrumb navigation
✓ Back button navigation

**Coverage**: `test_navigation.py`

### 3. Admin Tests (10 Tests)
✓ Admin dashboard
✓ Test types management (CRUD)
✓ Laboratory management (CRUD)
✓ User management
✓ Statistics visibility

**Coverage**: `test_admin.py`

### 4. Doctor Tests (12 Tests)
✓ Doctor dashboard
✓ Consultation creation
✓ Lab test requests
✓ Prescription management
✓ Patient history viewing
✓ Billing access

**Coverage**: `test_doctor.py`

### 5. Patient Tests (15 Tests)
✓ Patient dashboard
✓ Report viewing/download
✓ Problem submission
✓ Prescription viewing
✓ Test history
✓ Billing access
✓ Profile management

**Coverage**: `test_patient.py`

### 6. Lab Technician Tests (14 Tests)
✓ Lab dashboard
✓ Pending tests viewing
✓ Paid requests management
✓ Result entry
✓ Test processing
✓ Statistics viewing

**Coverage**: `test_labtech.py`

### 7. Form Tests (20 Tests)
✓ Text input validation
✓ Password field masking
✓ Dropdown selection
✓ Number input validation
✓ Keyboard navigation (Tab, Enter)
✓ Form submission
✓ Error/success messages
✓ Clear fields
✓ Special character handling

**Coverage**: `test_forms.py`

### 8. Advanced Scenarios (16 Tests)
✓ Complete user workflows
✓ Multi-step processes
✓ Session persistence
✓ Role-based access control
✓ Rapid navigation
✓ Error recovery
✓ Long sessions
✓ Page refresh persistence

**Coverage**: `test_advanced_scenarios.py`

---

## Test Data

### Pre-configured Users

```
Role          Username      Password
------        --------      --------
Admin         admin         password
Doctor        doctor        password
Doctor 2      dr_smith      password
Patient       patient       password
Patient 2     john_doe      password
Lab Tech      labtech       password
```

### Available Test Types
- Blood Test ($50)
- X-Ray ($150)
- MRI ($500)
- CT Scan ($350)
- Ultrasound ($100)
- Urinalysis ($35)
- Liver Function Test ($75)

### Laboratories
- Central Laboratory (Building A, Floor 1) - Capacity: 50
- Radiology Lab (Building B, Floor 2) - Capacity: 30
- Pathology Lab (Building A, Floor 3) - Capacity: 40

---

## Features & Capabilities

### Automation Features
✅ Automatic Chrome WebDriver initialization
✅ Implicit and explicit waits
✅ Page load synchronization
✅ Error handling and recovery
✅ Session persistence testing
✅ Form validation
✅ Navigation testing
✅ UI element interaction

### Test Markers
- `@pytest.mark.gui` - All GUI tests
- `@pytest.mark.auth` - Authentication tests
- `@pytest.mark.navigation` - Navigation tests
- `@pytest.mark.forms` - Form tests
- `@pytest.mark.admin` - Admin tests
- `@pytest.mark.doctor` - Doctor tests
- `@pytest.mark.patient` - Patient tests
- `@pytest.mark.labtech` - Lab tech tests

### Fixtures Available
- `driver` - Selenium WebDriver instance
- `base_url` - Application base URL
- `test_users` - Test user credentials
- `wait` - WebDriverWait instance
- `chrome_driver_path` - Chrome driver path

---

## Best Practices

1. **Always run with base URL check**: Verify Flask is running at `http://localhost:5000`
2. **Use markers for filtering**: Run specific test categories with `-m` flag
3. **Check logs**: Review test output for failures and errors
4. **Parallel execution**: Use for faster test runs
5. **Generate reports**: Use HTML/coverage reports for detailed analysis
6. **Isolate tests**: Each test is independent
7. **Headless mode**: Use in CI/CD environments
8. **Timeouts**: Increase if running on slower systems

---

## Troubleshooting

### Problem: "Cannot connect to localhost:5000"
**Solution**: 
1. Ensure Flask application is running
2. Check port 5000 is not in use: `netstat -ano | findstr :5000`
3. Start Flask: `python app.py`

### Problem: ChromeDriver not found
**Solution**:
```bash
pip install webdriver-manager
# Restart tests
```

### Problem: Tests timeout
**Solution**:
```bash
pytest --timeout=60 -v  # Increase timeout to 60 seconds
```

### Problem: Tests fail with database errors
**Solution**:
```bash
# Ensure database is initialized
python app.py  # Runs init_db()
```

### Problem: Port 5000 in use
**Solution**:
```bash
# Kill process on port 5000
# Windows: taskkill /PID <PID> /F
# Linux/Mac: kill -9 $(lsof -t -i:5000)

# Or change port in conftest.py
```

---

## Performance Metrics

### Execution Time (Approximate)
- Full suite: ~10-15 minutes (single-threaded)
- Full suite: ~3-5 minutes (parallel with 4 workers)
- Single test: ~2-5 seconds
- Per test module: ~1-3 minutes

### Resource Usage
- Memory: ~500MB per browser instance
- CPU: Varies based on system
- Disk: Minimal (logs only)

---

## CI/CD Integration

### GitHub Actions Example
```yaml
name: GUI Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: 3.9
      - run: pip install -r tests/requirements-gui.txt
      - run: python app.py &
      - run: sleep 5
      - run: pytest tests/ -v --headless
```

### Jenkins Pipeline Example
```groovy
pipeline {
    agent any
    stages {
        stage('Setup') {
            steps {
                sh 'pip install -r tests/requirements-gui.txt'
            }
        }
        stage('Start App') {
            steps {
                sh 'python app.py &'
                sh 'sleep 5'
            }
        }
        stage('Test') {
            steps {
                sh 'pytest tests/ -v --html=report.html'
            }
        }
    }
    post {
        always {
            publishHTML([
                reportDir: '.',
                reportFiles: 'report.html',
                reportName: 'Test Report'
            ])
        }
    }
}
```

---

## Maintenance

### Updating Tests
1. Keep tests aligned with application changes
2. Update locators if UI changes
3. Add new tests for new features
4. Review and update documentation

### Debugging Failed Tests
1. Run individual test: `pytest test_file.py::test_name -vv`
2. Check application logs
3. Review browser console output
4. Add print statements for debugging
5. Use `-s` flag to see print output: `pytest -s -v`

---

## File Listing

```
tests/
├── conftest.py                      # Pytest configuration
├── test_authentication.py           # 12 tests
├── test_navigation.py              # 15 tests
├── test_admin.py                   # 10 tests
├── test_doctor.py                  # 12 tests
├── test_patient.py                 # 15 tests
├── test_labtech.py                 # 14 tests
├── test_forms.py                   # 20 tests
├── test_advanced_scenarios.py      # 16 tests
├── pytest.ini                      # Pytest config
├── requirements-gui.txt            # Dependencies
├── __init__.py                     # Package init
├── run_tests.bat                   # Windows script
├── run_tests.sh                    # Linux/Mac script
├── README_SELENIUM_TESTS.md        # Full docs
├── QUICK_START.md                  # Quick guide
└── SUMMARY.md                      # This file
```

---

## Quick Reference Commands

```bash
# Install
pip install -r requirements-gui.txt

# Run all tests
pytest -v

# Run specific category
pytest -m admin -v

# Run in parallel
pytest -n auto -v

# With report
pytest --html=report.html -v

# Headless mode
pytest --headless -v

# Stop on first failure
pytest -x -v

# Show print statements
pytest -s -v

# Run specific test
pytest test_authentication.py::TestAuthentication::test_valid_admin_login -v

# Measure performance
pytest -v --durations=10
```

---

## Support & Documentation

- **Full Guide**: See `README_SELENIUM_TESTS.md`
- **Quick Start**: See `QUICK_START.md`
- **Test Examples**: See individual test files
- **Configuration**: See `conftest.py` and `pytest.ini`

---

## Version Information

- **Test Suite Version**: 1.0.0
- **Selenium Version**: 4.15.2
- **Pytest Version**: 7.4.3
- **Python Version**: 3.8+
- **Chrome Browser**: Latest version

---

## Success Criteria

✅ All 114 tests pass
✅ No timeout errors
✅ HTML report generated successfully
✅ Coverage report above 80%
✅ No database errors
✅ Successful login/logout workflows
✅ All user roles properly authenticated
✅ Navigation works correctly

---

## Next Steps

1. **Install dependencies**: `pip install -r requirements-gui.txt`
2. **Start Flask app**: `python app.py`
3. **Run tests**: `pytest -v`
4. **Review results**: Check console output
5. **Generate report**: `pytest --html=report.html -v`
6. **Extend tests**: Add new test cases as needed

---

**Ready to start testing?** Run: `pytest -v`

For detailed information, see `README_SELENIUM_TESTS.md`
