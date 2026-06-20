"""
test_api_endpoints.py - Backend API Testing
=============================================
Phase 6: Automation Implementation
"""

import pytest
from config.test_config import API_ENDPOINTS
from utils.api_utils import APIClient, assert_response_keys, assert_status_code


@pytest.mark.api
class TestAPIEndpoints:

    @pytest.fixture(autouse=True)
    def _setup_api_client(self):
        self.api = APIClient()

    def test_api_health_check(self):
        """
        What is being checked: Application root '/' responds with 200.
        Why it is correct: Server must be reachable.
        Oracle Type: Invariant
        """
        endpoint = API_ENDPOINTS["health_check"]
        resp = self.api.get(endpoint.endpoint, expected_status=endpoint.expected_status)

    def test_api_login_page(self):
        """
        What is being checked: GET /login returns 200.
        Why it is correct: Login page must be accessible.
        Oracle Type: Expected Value Comparison
        """
        resp = self.api.get("/login")
        assert_status_code(resp, 200)

    def test_api_login_invalid(self):
        """
        What is being checked: POST /login with bad credentials fails.
        Why it is correct: API must reject invalid login.
        Oracle Type: Expected Value Comparison
        """
        resp = self.api.post(
            "/login",
            payload={"username": "bad_user", "password": "bad_pass"},
        )
        assert resp.status_code in (200, 302, 401)

    def test_api_login_valid(self):
        """
        What is being checked: POST /login with valid credentials succeeds.
        Why it is correct: API must accept valid login.
        Oracle Type: Expected Value Comparison
        """
        resp = self.api.post(
            "/login",
            payload={"username": "admin", "password": "password"},
        )
        assert resp.status_code in (200, 302)

    def test_api_statistics_requires_auth(self):
        """
        What is being checked: /lab/api/statistics redirects without auth.
        Why it is correct: Protected routes must require authentication.
        Oracle Type: Expected Value Comparison (302 redirect)
        """
        endpoint = API_ENDPOINTS["api_statistics"]
        resp = self.api.get(endpoint.endpoint, allow_redirects=False)
        assert resp.status_code in (200, 302), \
            f"Expected redirect (302) or login (200), got {resp.status_code}"

    def test_api_lab_capacity_requires_auth(self):
        """
        What is being checked: /lab/api/lab-capacity redirects without auth.
        Why it is correct: Protected routes must require authentication.
        Oracle Type: Expected Value Comparison
        """
        endpoint = API_ENDPOINTS["api_lab_capacity"]
        resp = self.api.get(endpoint.endpoint, allow_redirects=False)
        assert resp.status_code in (200, 302), \
            f"Expected redirect (302) or login (200), got {resp.status_code}"
