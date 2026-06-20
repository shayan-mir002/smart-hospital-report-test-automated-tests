# Phase 8 — Handling Flaky Tests
## SE4343 Automated Software Testing — SHRTMS

Flaky tests are tests that produce inconsistent results (pass in some runs, fail in others) 
without any code changes. This phase identifies, analyzes, and fixes flaky tests.

### Structure
```
Phase_8_FlakyTests/
├── flaky_test_analyzer.py    # Run tests N times to detect flakiness
├── analyze_flakiness.py      # Automated analysis + fix suggestions
├── reports/                  # Execution reports
└── README.md
```

### How to Run
```
# Analyze all test files (3 runs each)
python flaky_test_analyzer.py

# Analyze specific file (5 runs)
python flaky_test_analyzer.py --count 5 --file test_auth.py

# Run automated analysis
python analyze_flakiness.py
```
