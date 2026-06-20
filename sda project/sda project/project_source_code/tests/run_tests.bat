@echo off
REM Selenium GUI Test Suite Execution Script
REM Run this script to execute the test suite

setlocal enabledelayedexpansion

REM Colors
for /F %%A in ('echo prompt $H ^| cmd') do set "BS=%%A"
set "RED=echo."
set "GREEN=echo."
set "YELLOW=echo."
set "RESET=echo."

echo.
echo ============================================================
echo  Selenium GUI Test Suite - Smart Hospital System
echo ============================================================
echo.

REM Check if pytest is installed
python -m pytest --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] pytest is not installed!
    echo.
    echo Please install test dependencies:
    echo   pip install -r requirements-gui.txt
    echo.
    pause
    exit /b 1
)

REM Check if Flask is running
for /f "delims=" %%i in ('netstat -ano ^| findstr :5000') do (
    set FLASK_RUNNING=1
)

if not defined FLASK_RUNNING (
    echo [WARNING] Flask application doesn't appear to be running on port 5000
    echo.
    echo Please start the Flask application before running tests:
    echo   python app.py
    echo.
    set /p CONTINUE="Do you want to continue anyway? (y/n): "
    if /i not "!CONTINUE!"=="y" (
        exit /b 1
    )
)

REM Menu
:MENU
echo.
echo Select test execution mode:
echo.
echo   1) Run all tests
echo   2) Run authentication tests
echo   3) Run navigation tests
echo   4) Run admin tests
echo   5) Run doctor tests
echo   6) Run patient tests
echo   7) Run lab technician tests
echo   8) Run form tests
echo   9) Run advanced scenario tests
echo   10) Run tests in parallel (all tests, faster)
echo   11) Run with HTML report
echo   12) Run with coverage report
echo   13) Run headless mode (no browser window)
echo   14) Run specific test (enter filename)
echo   15) Exit
echo.

set /p CHOICE="Enter your choice (1-15): "

if "!CHOICE!"=="1" (
    echo.
    echo Running all tests...
    python -m pytest -v
) else if "!CHOICE!"=="2" (
    echo.
    echo Running authentication tests...
    python -m pytest test_authentication.py -v
) else if "!CHOICE!"=="3" (
    echo.
    echo Running navigation tests...
    python -m pytest test_navigation.py -v
) else if "!CHOICE!"=="4" (
    echo.
    echo Running admin tests...
    python -m pytest test_admin.py -v
) else if "!CHOICE!"=="5" (
    echo.
    echo Running doctor tests...
    python -m pytest test_doctor.py -v
) else if "!CHOICE!"=="6" (
    echo.
    echo Running patient tests...
    python -m pytest test_patient.py -v
) else if "!CHOICE!"=="7" (
    echo.
    echo Running lab technician tests...
    python -m pytest test_labtech.py -v
) else if "!CHOICE!"=="8" (
    echo.
    echo Running form tests...
    python -m pytest test_forms.py -v
) else if "!CHOICE!"=="9" (
    echo.
    echo Running advanced scenario tests...
    python -m pytest test_advanced_scenarios.py -v
) else if "!CHOICE!"=="10" (
    echo.
    echo Checking for pytest-xdist...
    python -m pip install pytest-xdist >nul 2>&1
    echo Running all tests in parallel (faster)...
    python -m pytest -n auto -v
) else if "!CHOICE!"=="11" (
    echo.
    echo Checking for pytest-html...
    python -m pip install pytest-html >nul 2>&1
    echo Running tests with HTML report...
    python -m pytest --html=report.html --self-contained-html -v
    echo.
    echo Report generated: report.html
) else if "!CHOICE!"=="12" (
    echo.
    echo Checking for pytest-cov...
    python -m pip install pytest-cov >nul 2>&1
    echo Running tests with coverage...
    python -m pytest --cov=. --cov-report=html --cov-report=term -v
    echo.
    echo Coverage report generated: htmlcov/index.html
) else if "!CHOICE!"=="13" (
    echo.
    echo Please manually enable headless mode in conftest.py
    echo   - Uncomment: options.add_argument("--headless")
    echo.
    echo Running tests in headless mode...
    python -m pytest -v
) else if "!CHOICE!"=="14" (
    echo.
    set /p TESTFILE="Enter test filename (e.g., test_authentication.py): "
    if exist "!TESTFILE!" (
        echo Running !TESTFILE!...
        python -m pytest !TESTFILE! -v
    ) else (
        echo [ERROR] File not found: !TESTFILE!
        pause
        goto MENU
    )
) else if "!CHOICE!"=="15" (
    echo Exiting...
    exit /b 0
) else (
    echo [ERROR] Invalid choice
    pause
    goto MENU
)

echo.
echo ============================================================
echo  Test execution completed
echo ============================================================
echo.

set /p AGAIN="Run another test? (y/n): "
if /i "!AGAIN!"=="y" (
    goto MENU
)

pause
