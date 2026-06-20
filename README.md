# 🏥 SHRTMS — Smart Hospital Report Test Management System

## 📌 Project Overview

SHRTMS is a comprehensive web-based healthcare management platform that automates the full lifecycle of medical diagnostic tests in a hospital environment. It supports four user roles — **Doctor, Patient, Laboratory Technician, and Administrator** — under a single integrated system.

This repository contains the complete automated testing suite for SHRTMS, covering **Unit Testing**, **GUI/Selenium Testing**, **Cross-Browser Testing**, **Record & Playback**, and **Selenium Grid** parallel execution.

## 🛠️ Technology Stack

| Component       | Technology                          |
|----------------|--------------------------------------|
| Backend         | Python 3.9, Flask Framework         |
| Database        | SQLite (via SQLAlchemy ORM)         |
| Frontend        | HTML5, CSS3, Jinja2 Templates       |
| Security        | Werkzeug password hashing, Flask-Login |
| PDF Reports     | WeasyPrint / xhtml2pdf              |
| Architecture    | MVC (Model-View-Controller)         |
| Unit Testing    | pytest                              |
| GUI Testing     | Selenium WebDriver (Node.js/Mocha)  |
| Record/Playback | Selenium IDE, Katalon Recorder      |
| Cross-Browser   | Selenium Grid (Chrome + Edge)       |



## ⚙️ Setup & Installation

### Prerequisites

- Python 3.9+
- Node.js 18+ (for Selenium Grid/Mocha tests)
- Google Chrome & Microsoft Edge (for cross-browser testing)
- ChromeDriver & EdgeDriver (matching your browser versions)

### 1. Clone / Extract the Project

```bash
cd sda\ project/project_source_code/
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

### 3. Install Python Dependencies

```bash
pip install -r Phase_6_Auto/requirements.txt
```

Core dependencies include:

```
selenium>=4.15.0
playwright>=1.40.0
requests>=2.31.0
pytest>=7.4.0
pytest-html>=4.1.1
pytest-xdist>=3.5.0
pytest-rerunfailures>=13.0
python-dotenv>=1.0.0
```

### 4. Initialize the Database

```bash
python init_db.py
```

### 5. Run the Flask Application

```bash
python app.py
```

The app will be available at: `http://127.0.0.1:5000`

---

## 🔐 Default Test Credentials

| Role         | Username     | Password   |
|-------------|-------------|------------|
| Admin        | `admin`      | `password` |
| Doctor       | `doctor`     | `password` |
| Doctor 2     | `dr_smith`   | `password` |
| Patient      | `patient`    | `password` |
| Patient 2    | `john_doe`   | `password` |
| Lab Tech     | `labtech`    | `password` |


---

## 🧪 Running the Tests

### Unit Tests (pytest)

```bash
cd Phase_6_Auto/
pytest tests/ -v
```

With HTML report:

```bash
pytest tests/ -v --html=reports/test_report.html
```

Parallel execution:

```bash
pytest tests/ -v -n auto
```

### GUI Tests (Selenium WebDriver)

```bash
# Python Selenium tests
python AST_A4/shrtms_test.py

# Node.js Mocha suite
node AST_A4/shrtms_test_suite.js
```

### Selenium Grid (Cross-Browser Parallel)

```bash
# Start Hub
java -jar selenium-server.jar hub

# Register Nodes (Chrome & Edge)
java -jar selenium-server.jar node --detect-drivers

# Run grid suite
node AST_A4/shrtms_grid_suite.js
```

### Record & Playback

- **Selenium IDE:** Import `.side` file from `AST_A4/shrtms.side.py`
- **Katalon Recorder:** Replay recorded test scenarios via the browser extension

---

## 🗃️ Database Models

| Model               | Description                                      |
|--------------------|--------------------------------------------------|
| `User`              | Stores all users (Admin, Doctor, Patient, LabTech) |
| `TestType`          | Diagnostic test catalog with cost & availability |
| `Laboratory`        | Lab info with capacity and current load          |
| `TestRequest`       | Patient test requests linked to doctor & lab     |
| `Billing`           | Payment records for each test request            |
| `Consultation`      | Doctor-patient consultation records              |
| `Prescription`      | Medicines and notes prescribed by doctors        |
| `PatientProblem`    | Patient-reported symptoms awaiting review        |
| `LabRequestFromDoctor` | Lab work ordered by a doctor               |
| `Notification`      | In-app notifications per user                   |

---

## ✅ Test Coverage Summary

### Unit Tests — pytest (32 Tests)

| Module             | Test Cases | Status  |
|-------------------|-----------|---------|
| User Module        | TC-U01 to TC-U08 | ✅ All Passed |
| TestType Module    | TC-T01 to TC-T07 | ✅ All Passed |
| Billing Module     | TC-B01 to TC-B09 | ✅ All Passed |
| Laboratory Module  | TC-L01 to TC-L10 | ✅ All Passed |

**Total: 32/32 Passed — ~93% Coverage**

### GUI Tests — Selenium WebDriver (7 Tests)

| Test Case | Description            | Result  |
|-----------|------------------------|---------|
| TC-01     | Login Page Load        | ✅ Pass |
| TC-02     | Doctor Dashboard Access | ✅ Pass |
| TC-03     | Patient Search         | ✅ Pass |
| TC-04     | Create Test Request    | ✅ Pass |
| TC-05     | Confirmation Message   | ✅ Pass |
| TC-06     | Report View            | ✅ Pass |
| TC-07     | Billing Page           | ✅ Pass |

### Cross-Browser Grid Results

| Browser        | Tests | Passed |
|---------------|-------|--------|
| Google Chrome  | 7     | 7 ✅   |
| Microsoft Edge | 7     | 7 ✅   |
| **Total**      | **14**| **14 ✅** |

---

## 🧩 Key Functional Modules Tested

- **User Authentication** — Registration, login, password hashing (bcrypt), duplicate username prevention
- **Role-Based Access Control** — Doctor / Patient / LabTech / Admin dashboards
- **Test Prescription** — Doctor prescribes diagnostic tests to patients
- **Laboratory Load Balancing** — Tests assigned to least-loaded available lab
- **Billing & Payment** — Payment processing, status updates, duplicate payment prevention
- **Patient Medical History** — Symptom reporting and prescription management
- **PDF Report Generation** — Test reports generated via WeasyPrint/xhtml2pdf

---

## 🔍 Test Design Techniques Used

| Technique                   | Application                             |
|----------------------------|-----------------------------------------|
| Equivalence Partitioning    | Valid/invalid input classes            |
| Boundary Value Analysis     | Lab capacity edge cases                |
| Decision Table Testing      | Role-based access scenarios            |
| State Transition Testing    | Billing: Pending → Paid                |

---

## ⚠️ Known Limitations

- No security penetration testing performed
- No performance / load testing
- No direct API testing (validated indirectly via GUI)
- No mobile testing
- No database stress testing
- No accessibility testing

---

## 🐛 Challenges & Solutions

| Challenge                             | Solution Applied                                   |
|--------------------------------------|----------------------------------------------------|
| Database isolation between tests      | Fresh SQLite in-memory DB per test via fixtures    |
| Flask application context errors      | Used `app.app_context()` in conftest.py            |
| Multi-format test data (JSON/XML)    | Created unified loader helper functions            |
| pytest file naming collision          | Renamed conflicting file to `test_shrtms.py`       |
| Full lab capacity edge case           | Pre-seeded all labs at capacity in test data       |
| Element click intercepted             | Used `executeScript` JavaScript click              |
| Browser sync / page load timing       | Added `driver.sleep()` wait mechanisms             |
| Selenium Grid Windows path spaces     | Copied files to temp directory without spaces      |
| Edge browser node detection           | Used `forBrowser('MicrosoftEdge')` explicitly      |

---

## 📊 Oracle Design

Three oracle types were used to validate correctness:

1. **Expected Value Comparison** — Actual output matched predefined expected values (e.g., billed amount = $50.00)
2. **Invariant Validation** — System constraints always hold (password never plaintext; lab load ≤ capacity; no duplicate payments)
3. **State Validation** — Correct state transitions after actions (login → role dashboard; form → confirmation)



