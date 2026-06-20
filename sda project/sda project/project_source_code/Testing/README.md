# SHRTMS — Organized Testing Suite

## Structure

```
Testing/
  run_all_tests.py      Master test runner (runs all phases)
  Unit/                  -> shortcuts/docs pointing to Test cases/AST_A3_SHRTMS/
  GUI/                   -> docs pointing to tests/ phase5_oracles/
  Automation/            -> docs pointing to Phase_6_Auto/
  Execution/             -> docs pointing to Phase_7_Execution/
  FlakyAnalysis/         -> docs pointing to Phase_8_FlakyTests/
  Adequacy/              -> docs pointing to Phase_9_Adequacy/ + Phase_9_Submission/
  Archive/               -> legacy root-level test files (cleaned up)
```

## Actual Test Files Live In (Original Locations)

| Phase | Location | Type |
|-------|----------|------|
| Unit (A3) | `Test cases/AST_A3_SHRTMS/test_shrtms.py` | pytest + Flask-SQLAlchemy |
| GUI (Phase 5) | `tests/phase5_oracles/test_*.py` | Selenium WebDriver |
| Automation (Phase 6) | `Phase_6_Auto/tests/test_*.py` | Selenium + API + DB |
| Execution (Phase 7) | `Phase_7_Execution/tests/test_*.py` | Selenium + logging |
| Adequacy (Phase 9) | `Phase_9_Submission/tests/` | Selenium |

## How to Run

### All tests (requires Flask app on :5000)
```bash
python Testing/run_all_tests.py
```

### Specific phase
```bash
python Testing/run_all_tests.py --phase unit
python Testing/run_all_tests.py --phase execution
```

### Skip GUI tests (no server needed)
```bash
python Testing/run_all_tests.py --skip-gui
```

### Run individual phase directly
```bash
# Unit tests (no server needed)
cd "Test cases/AST_A3_SHRTMS" && python -m pytest -v

# GUI/Phase 5 tests
cd tests && python -m pytest phase5_oracles/ -v

# Execution/Phase 7 tests (server on :5000)
cd Phase_7_Execution && python -m pytest tests/ -v
```

## Coverage — 8 Functional Modules

| # | Module | Tests |
|---|--------|-------|
| 1 | User Registration & Auth | Unit (TC-U01–U07), Phase 7 (`test_auth.py`, `test_api.py`) |
| 2 | Role-Based Login & Dashboard | Unit (TC-U02/U03/U07), Phase 7 (`test_doctor.py`, `test_lab.py`, `test_patient.py`) |
| 3 | Test Prescription & Cost | Unit (TC-T01–T07), Phase 7 (`test_doctor.py`) |
| 4 | Billing & Payment | Unit (TC-B01–B08), Phase 7 (`test_patient.py`) |
| 5 | Lab Assignment & Load Balancing | Unit (TC-L01–L10), Phase 7 (`test_lab.py`) |
| 6 | Patient Search & History | Phase 7 (`test_doctor.py::test_doctor_patient_search_by_username`) |
| 7 | Test Report Generation | Unit (TC-T01/T02), Phase 7 (`test_lab.py`) |
| 8 | Admin Management | Unit (all components), Phase 7 (`test_auth.py`, `test_api.py`) |

## Notes
- Phase 7+ tests require the Flask app running at `http://localhost:5000`
- Unit tests use an in-memory SQLite DB (no server needed)
- See individual phase `README.md` for detailed instructions
