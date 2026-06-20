# Selenium GUI Test Suite for Smart Hospital Report Management System

## Overview

This is a comprehensive Selenium WebDriver GUI test suite for automated testing of the Smart Hospital Report Management System (SHRTMS). The test suite covers all major user workflows including authentication, navigation, and role-specific functionalities.

## Test Structure

The test suite is organized into the following modules:

### 1. **test_authentication.py** - Authentication Tests
- **Login Tests**
  - Valid admin, doctor, patient, and lab technician logins
  - Invalid login scenarios (wrong password, non-existent user, empty fields)
  - Logout functionality
  
- **Registration Tests**
  - New patient registration
  - Duplicate username detection
  - Form field validation

**Total Tests**: 12

### 2. **test_navigation.py** - Navigation Tests
- Dashboard loading for all user roles (Admin, Doctor, Patient, LabTech)
- Protected page access restrictions
- Navigation menu functionality
- Page title consistency
- Breadcrumb navigation (if present)
- Responsive menu testing

**Total Tests**: 15

### 3. **test_admin.py** - Admin Functionality Tests
- Admin dashboard display
- Test types management (list, add, edit)
- Laboratory management (list, add, edit)
- User management access
- Statistics and reports visibility

**Total Tests**: 10

### 4. **test_doctor.py** - Doctor Functionality Tests
- Doctor dashboard access
- Consultation creation
- Lab test requests
- Patient history viewing
- Prescription management
- Billing information access
- Profile management

**Total Tests**: 12

### 5. **test_patient.py** - Patient Functionality Tests
- Patient dashboard access
- Report viewing and download
- Prescription viewing
- Health problem submission
- Consultation history
- Test history viewing
- Billing information
- Profile management
- Notification access

**Total Tests**: 15

### 6. **test_labtech.py** - Lab Technician Functionality Tests
- Lab technician dashboard
- Pending tests viewing
- Paid requests management
- Test result entry
- Test processing
- Test history
- Lab-specific statistics
- Notification access

**Total Tests**: 14

### 7. **test_forms.py** - Form Submission Tests
- Login form validation
- Registration form validation
- Field input validation
- Keyboard navigation
- Dropdown selection
- Form submission with keyboard (Enter key)
- Error/success message display
- Form links navigation
- Large input handling

**Total Tests**: 20

### 8. **conftest.py** - Pytest Configuration
- Chrome WebDriver setup
- Fixtures for driver initialization
- Base URL configuration
- Test user credentials
- WebDriverWait fixtures
- Test markers for categorization

## Installation & Setup

### Prerequisites
- Python 3.8+
- Chrome browser installed
- ChromeDriver (automatically downloaded by webdriver-manager)

### Installation Steps

1. **Navigate to tests directory**:
```bash
cd "d:\AST PROJECT\SmartReport\sda project\project_source_code\tests"
```

2. **Install test dependencies**:
```bash
pip install -r requirements-gui.txt
```

3. **Ensure Flask application is running**:
```bash
cd ..
python app.py
```

The application should be running on `http://localhost:5000`

## Running the Tests

### Run All Tests
```bash
pytest -v
```

### Run Specific Test File
```bash
# Authentication tests
pytest test_authentication.py -v

# Navigation tests
pytest test_navigation.py -v

# Admin tests
pytest test_admin.py -v

# Doctor tests
pytest test_doctor.py -v

# Patient tests
pytest test_patient.py -v

# Lab technician tests
pytest test_labtech.py -v

# Form submission tests
pytest test_forms.py -v
```

### Run Tests by Marker
```bash
# All GUI tests
pytest -m gui -v

# Authentication tests only
pytest -m auth -v

# Navigation tests only
pytest -m navigation -v

# Form tests only
pytest -m forms -v

# Admin tests only
pytest -m admin -v

# Doctor tests only
pytest -m doctor -v

# Patient tests only
pytest -m patient -v

# Lab technician tests only
pytest -m labtech -v
```

### Run Tests in Parallel
```bash
# Run tests in parallel (uses all available CPU cores)
pytest -n auto -v

# Run with specific number of workers
pytest -n 4 -v
```

### Run Tests with Specific Keyword
```bash
# Run only login tests
pytest -k "login" -v

# Run tests containing "dashboard"
pytest -k "dashboard" -v

# Run tests excluding logout
pytest -k "not logout" -v
```

### Run with HTML Report
```bash
pip install pytest-html
pytest --html=report.html --self-contained-html -v
```

### Run with Timeout (useful for preventing hanging tests)
```bash
pytest --timeout=30 -v
```

### Headless Mode (run without opening browser window)
Edit `conftest.py` and uncomment the headless option in the driver fixture:
```python
options.add_argument("--headless")
```

## Test Users

The following test users are pre-configured in the application:

| Role | Username | Password |
|------|----------|----------|
| Admin | admin | password |
| Doctor | doctor | password |
| Doctor 2 | dr_smith | password |
| Patient | patient | password |
| Patient 2 | john_doe | password |
| Lab Tech | labtech | password |

## Test Scenarios Covered

### Authentication & Security
✓ Login with valid credentials (all roles)
✓ Login with invalid credentials
✓ Register new patient
✓ Logout functionality
✓ Protected page access restrictions
✓ Duplicate username detection

### Navigation & UI
✓ Dashboard access for all roles
✓ Page navigation between different sections
✓ Menu functionality
✓ Navigation links integrity
✓ Page redirection logic
✓ Breadcrumb navigation

### Admin Features
✓ Test types management (CRUD operations)
✓ Laboratory management (CRUD operations)
✓ User management access
✓ Statistics and reports visibility

### Doctor Features
✓ Create consultations
✓ Request lab tests
✓ View patient history
✓ Manage prescriptions
✓ Access billing information
✓ Update profile

### Patient Features
✓ View test reports
✓ Download reports
✓ View prescriptions
✓ Submit health problems
✓ View consultation history
✓ Access billing records
✓ View test history
✓ Manage notifications

### Lab Technician Features
✓ View pending tests
✓ Access paid requests
✓ Enter test results
✓ Track test processing
✓ View test history
✓ Access notifications

### Form Interactions
✓ Text input validation
✓ Password field masking
✓ Dropdown selection
✓ Number input validation
✓ Keyboard navigation (Tab, Enter)
✓ Form submission
✓ Error message display
✓ Success message display
✓ Clear fields functionality
✓ Special character handling

## Configuration

### Base URL
Modify the base URL in `conftest.py`:
```python
@pytest.fixture
def base_url():
    return "http://localhost:5000"  # Change this if needed
```

### Implicit Wait Time
Modify the implicit wait in `conftest.py`:
```python
driver.implicitly_wait(10)  # Wait up to 10 seconds
```

### Chrome Driver Path
If ChromeDriver is not in PATH, specify the path in `conftest.py`:
```python
possible_paths = [
    "C:\\chromedriver.exe",
    # Add your custom path here
]
```

## Troubleshooting

### Issue: ChromeDriver not found
**Solution**: 
```bash
# Install webdriver-manager to auto-download chromedriver
pip install webdriver-manager
```

### Issue: Tests hang or timeout
**Solution**:
- Increase timeout: `pytest --timeout=60`
- Check if Flask app is running
- Check if port 5000 is accessible

### Issue: "Cannot connect to localhost:5000"
**Solution**:
1. Ensure Flask app is running
2. Check if port 5000 is already in use
3. Verify base_url in conftest.py

### Issue: Tests pass locally but fail in CI/CD
**Solution**:
- Use headless mode in CI/CD environments
- Increase wait times for slower systems
- Ensure all necessary dependencies are installed

### Issue: Database not initialized
**Solution**:
```python
# Run from Flask shell
python app.py
# This initializes the database with test data
```

## Best Practices

1. **Run tests in order**: Some tests depend on others (e.g., login before dashboard)
2. **Keep browsers clean**: Tests automatically close browser windows
3. **Use appropriate waits**: Tests use implicit and explicit waits for stability
4. **Review logs**: Check console output for error details
5. **Isolate tests**: Each test is independent and doesn't rely on others
6. **Use markers**: Organize tests using pytest markers for selective execution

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
      - run: pytest tests/ --headless -v
```

## Performance Tips

1. Use parallel execution for faster test runs
2. Run headless for better performance
3. Disable notifications in Chrome to speed up loading
4. Use smaller dataset for testing

## Extending the Test Suite

To add new tests:

1. Create a new test class in appropriate test file
2. Use fixtures from conftest.py
3. Add appropriate pytest markers
4. Follow naming convention: `test_<functionality>`

Example:
```python
@pytest.mark.gui
@pytest.mark.admin
def test_new_admin_feature(driver, base_url, test_users, wait):
    """Test description"""
    login_admin(driver, base_url, test_users, wait)
    # Test code here
    pass
```

## Test Execution Summary

| Module | Total Tests | Categories |
|--------|------------|-----------|
| Authentication | 12 | Login, Register, Logout |
| Navigation | 15 | Dashboard, Menu, Links |
| Admin | 10 | Management, CRUD |
| Doctor | 12 | Consultations, Requests |
| Patient | 15 | Reports, Submissions |
| Lab Tech | 14 | Processing, Results |
| Forms | 20 | Input, Validation, Submit |
| **TOTAL** | **98** | All Scenarios |

## Support & Debugging

Enable debug logging:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

View detailed test output:
```bash
pytest -vv --tb=long
```

Generate test coverage report:
```bash
pip install pytest-cov
pytest --cov=. --cov-report=html
```

## License

This test suite is part of the Smart Hospital Report Management System (SHRTMS) project.

## Contact

For issues or questions about the test suite, please refer to the project documentation or contact the development team.

---

**Last Updated**: 2024
**Test Suite Version**: 1.0
**Compatible with**: Selenium 4.15+, Pytest 7.4+
