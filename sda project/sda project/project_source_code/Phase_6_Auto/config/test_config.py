"""
test_config.py - Test Environment & Scenario Configuration
===========================================================
"""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class LoginScenario:
    username: str
    password: str
    expected_success: bool
    expected_redirect: Optional[str] = None
    expected_error: Optional[str] = None


@dataclass
class RegistrationScenario:
    username: str
    password: str
    age: int = 25
    gender: str = "Male"
    expected_success: bool = True
    expected_error: Optional[str] = None


@dataclass
class APIEndpoint:
    method: str
    endpoint: str
    payload: Optional[dict] = None
    expected_status: int = 200
    expected_keys: list = field(default_factory=list)


LOGIN_SCENARIOS = {
    "valid_admin": LoginScenario(
        username="admin", password="password",
        expected_success=True, expected_redirect="/admin",
    ),
    "valid_doctor": LoginScenario(
        username="doctor", password="password",
        expected_success=True, expected_redirect="/doctor",
    ),
    "valid_patient": LoginScenario(
        username="patient", password="password",
        expected_success=True, expected_redirect="/patient",
    ),
    "valid_labtech": LoginScenario(
        username="labtech", password="password",
        expected_success=True, expected_redirect="/lab",
    ),
    "wrong_password": LoginScenario(
        username="admin", password="wrongpass",
        expected_success=False, expected_error="Invalid username or password",
    ),
    "nonexistent_user": LoginScenario(
        username="ghost_user_404", password="anything",
        expected_success=False,
    ),
    "blank_credentials": LoginScenario(
        username="", password="",
        expected_success=False,
    ),
}

REGISTRATION_SCENARIOS = {
    "valid_new_patient": RegistrationScenario(
        username="new_patient_phase6", password="SecurePass123!",
        age=25, gender="Male", expected_success=True,
    ),
    "duplicate_username": RegistrationScenario(
        username="admin", password="SecurePass123!",
        expected_success=False, expected_error="Username already exists",
    ),
    "weak_password": RegistrationScenario(
        username="weak_pwd_user", password="12",
        expected_success=False,
    ),
}

API_ENDPOINTS = {
    "health_check": APIEndpoint(
        method="GET", endpoint="/",
        expected_status=200,
    ),
    "login_page": APIEndpoint(
        method="GET", endpoint="/login",
        expected_status=200,
    ),
    "api_statistics": APIEndpoint(
        method="GET", endpoint="/lab/api/statistics",
        expected_status=302,  # redirects to login when not authenticated
    ),
    "api_lab_capacity": APIEndpoint(
        method="GET", endpoint="/lab/api/lab-capacity",
        expected_status=302,
    ),
}
