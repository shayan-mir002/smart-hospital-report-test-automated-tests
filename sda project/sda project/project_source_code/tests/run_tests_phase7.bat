@echo off
REM ============================================================
REM  Phase 7: Test Execution & Automation - Run Script
REM  Smart Hospital Report Test Management System (SHRTMS)
REM ============================================================
setlocal enabledelayedexpansion

:MENU
cls
echo.
echo ============================================================
echo   Phase 7 - Test Execution and Automation
echo   Smart Hospital Report Test Management System
echo ============================================================
echo.
echo   SELECT EXECUTION MODE:
echo ============================================================
echo.
echo   1)  Run ALL tests (Phase 7 suite)
echo   2)  Run authentication tests (fast)
echo   3)  Run navigation tests (fast)
echo   4)  Run admin tests (Phase 7 fixed)
echo   5)  Run doctor tests
echo   6)  Run patient tests
echo   7)  Run lab technician tests
echo   8)  Run advanced scenarios (Phase 7 fixed)
echo   9)  Run forms tests
echo.
echo   10) Run ALL in parallel (4 browsers, fastest)
echo   11) Run with HTML report
echo   12) Run with coverage report
echo   13) Run headless mode (no visible browser)
echo.
echo   14) Run flaky check (3x repeat to find unstable tests)
echo   15) Run only failed tests from last run
echo.
echo   16) Exit
echo.
set /p CHOICE="Enter your choice (1-16): "

if "!CHOICE!"=="1" (
    echo.
    echo Running ALL tests (Phase 7 suite)...
    python -m pytest ../tests -v --tb=short
) else if "!CHOICE!"=="2" (
    echo.
    echo Running authentication tests...
    python -m pytest ../tests/test_authentication.py -v --tb=short
) else if "!CHOICE!"=="3" (
    echo.
    echo Running navigation tests...
    python -m pytest ../tests/test_navigation.py -v --tb=short
) else if "!CHOICE!"=="4" (
    echo.
    echo Running admin tests (Phase 7 fixed)...
    python -m pytest test_admin_fixed.py -v --tb=short
) else if "!CHOICE!"=="5" (
    echo.
    echo Running doctor tests...
    python -m pytest ../tests/test_doctor.py -v --tb=short
) else if "!CHOICE!"=="6" (
    echo.
    echo Running patient tests...
    python -m pytest ../tests/test_patient.py -v --tb=short
) else if "!CHOICE!"=="7" (
    echo.
    echo Running lab technician tests...
    python -m pytest ../tests/test_labtech.py -v --tb=short
) else if "!CHOICE!"=="8" (
    echo.
    echo Running advanced scenarios (Phase 7 fixed)...
    python -m pytest test_advanced_scenarios_fixed.py -v --tb=short
) else if "!CHOICE!"=="9" (
    echo.
    echo Running forms tests...
    python -m pytest ../tests/test_forms.py -v --tb=short
) else if "!CHOICE!"=="10" (
    echo.
    echo Installing pytest-xdist for parallel execution...
    python -m pip install pytest-xdist -q
    echo.
    echo Running ALL tests in parallel (4 workers)...
    python -m pytest ../tests -n 4 -v --tb=line
) else if "!CHOICE!"=="11" (
    echo.
    echo Installing pytest-html...
    python -m pip install pytest-html -q
    echo.
    echo Running tests with HTML report...
    python -m pytest ../tests --html=phase7_report.html --self-contained-html -v
    echo.
    echo Report: phase7_report.html
) else if "!CHOICE!"=="12" (
    echo.
    echo Installing pytest-cov...
    python -m pip install pytest-cov -q
    echo.
    echo Running tests with coverage...
    python -m pytest ../tests --cov=../ --cov-report=html --cov-report=term -v
    echo.
    echo Coverage: ../htmlcov/index.html
) else if "!CHOICE!"=="13" (
    echo.
    echo Running headless mode...
    python -m pytest ../tests -v --tb=short
) else if "!CHOICE!"=="14" (
    echo.
    echo === Phase 8: Flaky Check ===
    echo Running all tests 3 times to identify flaky tests...
    python -m pytest ../tests -v --tb=line --reruns 0 --count 3 2>&1
    echo.
    echo [INFO] If a test passes sometimes and fails sometimes, it is FLAKY.
) else if "!CHOICE!"=="15" (
    echo.
    echo Running only failed tests from last run...
    python -m pytest ../tests -v --tb=short --lf
) else if "!CHOICE!"=="16" (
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
if /i "!AGAIN!"=="y" goto MENU

pause
