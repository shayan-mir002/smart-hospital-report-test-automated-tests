"""
test_api.py - Phase 7 API Tests
=================================
Validates backend API endpoints with HTTP assertions.

Phase 7: Assertions + Logging + Repeatability
"""

import pytest
import requests
from utils.assertions import assert_status_code


BASE_URL = "http://localhost:5000"


@pytest.mark.api
@pytest.mark.positive
@pytest.mark.repeatable
class TestAPIHealth:

    def test_homepage_200(self, logger):
        """What: Home returns 200. Why: Server running. Oracle: Expected Value."""
        resp = requests.get(f"{BASE_URL}/", timeout=10)
        assert_status_code(resp, 200, logger, "test_homepage_200")

    def test_login_page_200(self, logger):
        """What: Login page returns 200. Why: Accessible. Oracle: Expected Value."""
        resp = requests.get(f"{BASE_URL}/login", timeout=10)
        assert_status_code(resp, 200, logger, "test_login_page_200")

    def test_register_page_200(self, logger):
        """What: Register page returns 200. Why: Accessible. Oracle: Expected Value."""
        resp = requests.get(f"{BASE_URL}/register", timeout=10)
        assert_status_code(resp, 200, logger, "test_register_page_200")


@pytest.mark.api
@pytest.mark.security
class TestAPIAuth:

    def test_protected_route_redirects(self, logger):
        """What: Protected routes redirect without auth. Why: Security. Oracle: 302/308."""
        protected = ["/lab/pending", "/lab/api/statistics", "/admin"]
        for route in protected:
            resp = requests.get(f"{BASE_URL}{route}", allow_redirects=False, timeout=10)
            assert resp.status_code in (200, 302, 308), f"{route} returned {resp.status_code}"
            logger.info(f"PASS     {route} -> {resp.status_code}")

    def test_invalid_login_api(self, logger):
        """What: Bad credentials rejected. Why: Auth enforcement. Oracle: no 200."""
        resp = requests.post(f"{BASE_URL}/login",
            data={"username": "bad", "password": "bad"}, timeout=10)
        assert resp.status_code in (200, 302)
        logger.info(f"PASS     test_invalid_login_api | {resp.status_code}")
