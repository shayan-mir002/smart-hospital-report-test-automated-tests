"""
api_utils.py - API Testing Helpers (Python requests)
======================================================
Purpose:
    Provides reusable wrappers for HTTP API testing without
    browser overhead. Useful for backend validation, health
    checks, and data setup/teardown.

Guideline:
    - Never hardcode URLs — use config.settings.BASE_URL + endpoint.
    - All credentials come from config or test_data files.
"""

import requests
from config.settings import BASE_URL, API_TIMEOUT


class APIClient:
    """
    Lightweight HTTP client for API testing.

    Usage:
        api = APIClient()
        resp = api.get("/api/patients")
        resp = api.post("/api/appointments", payload={...})
    """

    def __init__(self, base_url=None, auth=None):
        self.base_url = (base_url or BASE_URL).rstrip("/")
        self.session = requests.Session()
        if auth:
            self.session.auth = auth

    def _url(self, endpoint):
        return f"{self.base_url}/{endpoint.lstrip('/')}"

    def get(self, endpoint, params=None, expected_status=None,
            allow_redirects=True):
        """
        Send GET request.

        Oracle Type: Expected Value Comparison
        Why: API responses must match expected status codes and structure.
        """
        resp = self.session.get(
            self._url(endpoint), params=params, timeout=API_TIMEOUT,
            allow_redirects=allow_redirects,
        )
        return self._check(resp, expected_status)

    def post(self, endpoint, payload=None, expected_status=None):
        """
        Send POST request.

        Oracle Type: Expected Value Comparison
        """
        resp = self.session.post(
            self._url(endpoint), json=payload or {}, timeout=API_TIMEOUT
        )
        return self._check(resp, expected_status)

    def put(self, endpoint, payload=None, expected_status=None):
        """Send PUT request."""
        resp = self.session.put(
            self._url(endpoint), json=payload or {}, timeout=API_TIMEOUT
        )
        return self._check(resp, expected_status)

    def delete(self, endpoint, expected_status=None):
        """Send DELETE request."""
        resp = self.session.delete(self._url(endpoint), timeout=API_TIMEOUT)
        return self._check(resp, expected_status)

    def login(self, username, password):
        """
        Authenticate session via login endpoint.
        Stores session cookie for subsequent requests.
        """
        resp = self.session.post(
            self._url("/login"),
            data={"username": username, "password": password},
            timeout=API_TIMEOUT,
        )
        return resp

    def _check(self, resp, expected_status):
        """Optionally verify status code."""
        if expected_status is not None:
            assert resp.status_code == expected_status, (
                f"Expected {expected_status}, got {resp.status_code}: {resp.text}"
            )
        return resp


def assert_response_keys(resp, expected_keys):
    """
    Verify that a JSON response contains all expected keys.

    Oracle Type: Expected Value Comparison
    Why: Ensures API contract is maintained.
    """
    data = resp.json()
    for key in expected_keys:
        assert key in data, (
            f"Missing key '{key}' in response. Got keys: {list(data.keys())}"
        )


def assert_response_contains(resp, text):
    """
    Verify response text contains expected substring.

    Oracle Type: Expected Value Comparison
    """
    assert text in resp.text, f"Expected '{text}' in response body."


def assert_status_code(resp, expected):
    """
    Verify HTTP status code.

    Oracle Type: Expected Value Comparison
    """
    assert resp.status_code == expected, (
        f"HTTP {resp.status_code} != expected {expected}\nBody: {resp.text}"
    )
