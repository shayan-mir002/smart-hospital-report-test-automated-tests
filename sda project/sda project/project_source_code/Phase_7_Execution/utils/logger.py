"""
logger.py - Phase 7 Structured Logging
========================================
Purpose:
    Provides consistent logging across all tests with timestamps,
    test names, pass/fail status, and stack traces on failure.

Phase 7 Requirement: Logs (optional but recommended)
"""

import logging
import sys
import os
from datetime import datetime
from pathlib import Path

LOG_DIR = Path(__file__).resolve().parent.parent / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

LOG_FILE = LOG_DIR / f"phase7_execution_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"


def setup_logger(name="Phase7"):
    """
    Create a logger that writes to both file and console.

    Log Format:
        [TIMESTAMP] LEVEL    test_name | message
    Example:
        [2026-06-18 14:30:22] INFO     test_invalid_login | Starting test
        [2026-06-18 14:30:25] PASS     test_invalid_login | Login correctly rejected
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # File handler — detailed DEBUG logging
    fh = logging.FileHandler(LOG_FILE, encoding="utf-8")
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(logging.Formatter(
        "[%(asctime)s] %(levelname)-8s %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    ))

    # Console handler — INFO level only
    ch = logging.StreamHandler(sys.stdout)
    ch.setLevel(logging.INFO)
    ch.setFormatter(logging.Formatter(
        "[%(asctime)s] %(levelname)-8s %(message)s",
        datefmt="%H:%M:%S",
    ))

    logger.handlers.clear()
    logger.addHandler(fh)
    logger.addHandler(ch)

    return logger


# ── Convenience ──
TEST_LOG = LOG_DIR / "phase7_last_run.log"


def log_assert(condition, message, logger, test_name=""):
    """
    Assert with logging — logs PASS or FAIL before the assertion.

    Phase 7 Requirement: Assertions with traceability.
    """
    if condition:
        logger.info(f"PASS     {test_name} | {message}")
    else:
        logger.error(f"FAIL     {test_name} | {message}")
    assert condition, message


def log_step(step_num, description, logger):
    """Log a step within a test for traceability."""
    logger.info(f"  Step {step_num}: {description}")


# Initialize default logger
log = setup_logger()
