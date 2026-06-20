# AST Assignment 3 – Sprint 1
## Smart Hospital Report Test Management System (SHRTMS)
### SE4343 – Automated Software Testing | Spring 2026
**Capital University of Science & Technology**

---

## Group Members
| Name             | Reg No      |
|------------------|-------------|
| Shayan Ahmed Mir | BSE233147   |
| Uzair Shahid     | BSE233001   |
| Qasim Zahoor     | BSE233121   |

---

## Project
**Smart Hospital Report Test Management System** – a Flask/Python web application for managing hospital diagnostic test workflows.

---

## Folder Structure
```
AST_A3_SHRTMS/
├── src/                          ← Source code components (business logic)
│   ├── user_component.py         ─ User Registration & Password Security
│   ├── testtype_component.py     ─ TestType Availability & Cost Calculation
│   ├── billing_component.py      ─ Billing & Payment Processing
│   └── laboratory_component.py   ─ Laboratory Load Balancing
├── test_data/                    ← External test data files
│   ├── users.json                ─ User seed data (JSON)
│   ├── test_types.json           ─ Test type seed data (JSON)
│   └── laboratories.xml          ─ Lab data (XML via ElementTree)
├── reports/                      ─ Test reports and coverage output
├── test_shrtms.py                ← Main unit test file (32 test cases)
├── requirements.txt              ← Python dependencies
└── README.md                     ← This file
```

---

## How to Run
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run all tests with verbose output
pytest test_shrtms.py -v

# 3. Run a specific module only
pytest test_shrtms.py::TestBillingModule -v

# 4. Run with coverage report
pip install pytest-cov
pytest test_shrtms.py --cov=. --cov-report=term
```

**Expected Result:** 32 passed, 0 failed

---

## Test Data Strategy
| File                    | Format | Used By                        |
|-------------------------|--------|-------------------------------|
| test_data/users.json    | JSON   | User Module (TC-U01 to TC-U07) |
| test_data/test_types.json | JSON | TestType & Billing Modules     |
| test_data/laboratories.xml | XML | Laboratory Module (TC-L01 to TC-L10) |

Data is loaded externally (not hardcoded) to separate test data from test logic.

---

## Modules & Source Components

### src/user_component.py
- `UserComponent.create_user()` – Register new user with hashed password
- `UserComponent.verify_password()` – Verify password against stored hash
- `UserComponent.is_password_hashed()` – Check password is not plaintext
- `UserComponent.get_user_by_username()` – Retrieve user by username

### src/testtype_component.py
- `TestTypeComponent.check_availability()` – Validate test type exists and is available
- `TestTypeComponent.calculate_total_cost()` – Sum costs of multiple test types
- `TestTypeComponent.get_available_tests()` – Filter to available tests only
- `TestTypeComponent.get_unavailable_tests()` – Filter to unavailable tests only

### src/billing_component.py
- `BillingComponent.process_payment()` – Process payment with duplicate prevention
- `BillingComponent.create_billing_record()` – Create new billing record
- `BillingComponent.get_billing_status()` – Check payment status

### src/laboratory_component.py
- `LaboratoryComponent.get_available_labs()` – Find labs with spare capacity
- `LaboratoryComponent.get_least_loaded_lab()` – Select least-loaded lab
- `LaboratoryComponent.assign_lab()` – Assign test request to lab
- `LaboratoryComponent.is_lab_full()` – Check if lab has reached capacity
- `LaboratoryComponent.get_load_percentage()` – Calculate load as percentage

---

## Modules & Test Cases Summary

### Module 1 – User Module (7 tests)
| TC     | Type     | Description                                  |
|--------|----------|----------------------------------------------|
| TC-U01 | Positive | All JSON users inserted into DB              |
| TC-U02 | Positive | Doctor role correctly assigned               |
| TC-U03 | Positive | Patient role correctly assigned              |
| TC-U04 | Positive | Password hashed (not stored in plaintext)    |
| TC-U05 | Negative | Wrong password fails verification            |
| TC-U06 | Negative | Duplicate username raises IntegrityError     |
| TC-U07 | Positive | All four roles (Doctor/Patient/LabTech/Admin) present |

### Module 2 – TestType Module (7 tests)
| TC     | Type     | Description                                  |
|--------|----------|----------------------------------------------|
| TC-T01 | Positive | Available test returns (True, 'Available')   |
| TC-T02 | Negative | Unavailable test (X-Ray) is blocked          |
| TC-T03 | Negative | Non-existent test ID returns not found       |
| TC-T04 | Positive | Blood Test + Urinalysis total = 85.0         |
| TC-T05 | Positive | MRI Scan single cost = 500.0                 |
| TC-T06 | Negative | Empty test list gives cost = 0.0             |
| TC-T07 | Positive | All 5 test types from JSON seeded correctly  |

### Module 3 – Billing Module (8 tests)
| TC     | Type     | Description                                  |
|--------|----------|----------------------------------------------|
| TC-B01 | Positive | Valid payment method returns success         |
| TC-B02 | Positive | Payment status updated to 'Paid'             |
| TC-B03 | Positive | Transaction date set after payment           |
| TC-B04 | Positive | Payment method correctly persisted           |
| TC-B05 | Negative | Double payment rejected                      |
| TC-B06 | Negative | Empty payment method rejected                |
| TC-B07 | Negative | Non-existent billing ID returns not found    |
| TC-B08 | Positive | Billed amount matches test cost              |

### Module 4 – Laboratory Module (10 tests)
| TC     | Type     | Description                                  |
|--------|----------|----------------------------------------------|
| TC-L01 | Positive | XML file correctly loads 3 labs              |
| TC-L02 | Positive | Central Lab values match XML                 |
| TC-L03 | Positive | Radiology Lab is full (load == capacity)     |
| TC-L04 | Positive | Least-loaded lab is assigned                 |
| TC-L05 | Positive | Lab load increments after assignment         |
| TC-L06 | Positive | TestRequest gets a laboratory_id             |
| TC-L07 | Negative | Full lab (Radiology) never assigned          |
| TC-L08 | Negative | Zero-capacity lab (Pathology) excluded       |
| TC-L09 | Negative | All labs full → graceful failure             |
| TC-L10 | Negative | Invalid request ID returns not found         |

---

## Test Coverage Analysis
| Module            | Covered Functional Areas                                 | Coverage Level |
|-------------------|----------------------------------------------------------|----------------|
| User Module       | Registration, authentication, role validation, hashing   | ~95%           |
| TestType Module   | Availability checks, cost calculation, data validation   | ~90%           |
| Billing Module    | Payment processing, duplicate prevention, logging        | ~95%           |
| Laboratory Module | Load balancing, assignment logic, capacity handling      | ~92%           |

**Overall: 32/32 tests passed — 100% pass rate**

---

## Tool Used
- **pytest** (Python) – industry-standard testing framework (JUnit equivalent)
- **Flask + SQLAlchemy** – project's own tech stack
- **SQLite in-memory** – isolated, fast, no setup needed
- **werkzeug** – password hashing (same library as production code)
- **xml.etree.ElementTree** – XML parsing for laboratory test data
