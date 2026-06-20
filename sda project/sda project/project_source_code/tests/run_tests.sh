#!/bin/bash
# Selenium GUI Test Suite Execution Script
# Run this script to execute the test suite on Linux/Mac

echo ""
echo "============================================================"
echo "  Selenium GUI Test Suite - Smart Hospital System"
echo "============================================================"
echo ""

# Check if pytest is installed
if ! python -m pytest --version &> /dev/null; then
    echo "[ERROR] pytest is not installed!"
    echo ""
    echo "Please install test dependencies:"
    echo "  pip install -r requirements-gui.txt"
    echo ""
    exit 1
fi

# Check if Flask is running
if ! nc -z localhost 5000 &> /dev/null; then
    echo "[WARNING] Flask application doesn't appear to be running on port 5000"
    echo ""
    echo "Please start the Flask application before running tests:"
    echo "  python app.py"
    echo ""
    read -p "Do you want to continue anyway? (y/n): " CONTINUE
    if [[ "$CONTINUE" != "y" && "$CONTINUE" != "Y" ]]; then
        exit 1
    fi
fi

# Menu
show_menu() {
    echo ""
    echo "Select test execution mode:"
    echo ""
    echo "   1) Run all tests"
    echo "   2) Run authentication tests"
    echo "   3) Run navigation tests"
    echo "   4) Run admin tests"
    echo "   5) Run doctor tests"
    echo "   6) Run patient tests"
    echo "   7) Run lab technician tests"
    echo "   8) Run form tests"
    echo "   9) Run advanced scenario tests"
    echo "   10) Run tests in parallel (all tests, faster)"
    echo "   11) Run with HTML report"
    echo "   12) Run with coverage report"
    echo "   13) Run headless mode (no browser window)"
    echo "   14) Run specific test (enter filename)"
    echo "   15) Exit"
    echo ""
}

run_test() {
    case $1 in
        1)
            echo ""
            echo "Running all tests..."
            python -m pytest -v
            ;;
        2)
            echo ""
            echo "Running authentication tests..."
            python -m pytest test_authentication.py -v
            ;;
        3)
            echo ""
            echo "Running navigation tests..."
            python -m pytest test_navigation.py -v
            ;;
        4)
            echo ""
            echo "Running admin tests..."
            python -m pytest test_admin.py -v
            ;;
        5)
            echo ""
            echo "Running doctor tests..."
            python -m pytest test_doctor.py -v
            ;;
        6)
            echo ""
            echo "Running patient tests..."
            python -m pytest test_patient.py -v
            ;;
        7)
            echo ""
            echo "Running lab technician tests..."
            python -m pytest test_labtech.py -v
            ;;
        8)
            echo ""
            echo "Running form tests..."
            python -m pytest test_forms.py -v
            ;;
        9)
            echo ""
            echo "Running advanced scenario tests..."
            python -m pytest test_advanced_scenarios.py -v
            ;;
        10)
            echo ""
            echo "Checking for pytest-xdist..."
            python -m pip install pytest-xdist > /dev/null 2>&1
            echo "Running all tests in parallel (faster)..."
            python -m pytest -n auto -v
            ;;
        11)
            echo ""
            echo "Checking for pytest-html..."
            python -m pip install pytest-html > /dev/null 2>&1
            echo "Running tests with HTML report..."
            python -m pytest --html=report.html --self-contained-html -v
            echo ""
            echo "Report generated: report.html"
            ;;
        12)
            echo ""
            echo "Checking for pytest-cov..."
            python -m pip install pytest-cov > /dev/null 2>&1
            echo "Running tests with coverage..."
            python -m pytest --cov=. --cov-report=html --cov-report=term -v
            echo ""
            echo "Coverage report generated: htmlcov/index.html"
            ;;
        13)
            echo ""
            echo "Please manually enable headless mode in conftest.py"
            echo "  - Uncomment: options.add_argument(\"--headless\")"
            echo ""
            echo "Running tests in headless mode..."
            python -m pytest -v
            ;;
        14)
            echo ""
            read -p "Enter test filename (e.g., test_authentication.py): " TESTFILE
            if [ -f "$TESTFILE" ]; then
                echo "Running $TESTFILE..."
                python -m pytest "$TESTFILE" -v
            else
                echo "[ERROR] File not found: $TESTFILE"
                return 1
            fi
            ;;
        15)
            echo "Exiting..."
            exit 0
            ;;
        *)
            echo "[ERROR] Invalid choice"
            return 1
            ;;
    esac
}

# Main loop
while true; do
    show_menu
    read -p "Enter your choice (1-15): " CHOICE
    
    run_test "$CHOICE"
    
    echo ""
    echo "============================================================"
    echo "  Test execution completed"
    echo "============================================================"
    echo ""
    
    read -p "Run another test? (y/n): " AGAIN
    if [[ "$AGAIN" != "y" && "$AGAIN" != "Y" ]]; then
        break
    fi
done
