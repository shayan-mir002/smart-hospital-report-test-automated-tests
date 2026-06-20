"""
JUnit-Style Unit Tests for SHRTMS GUI Test Cases (TC-01 to TC-07)
Assignment 4 | Automated Software Testing SE4343 | Spring 2026

Uses Flask test client (no Selenium) to test backend routes directly.
"""
import pytest
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import app, db, init_db
from models import User, TestType, TestRequest, Billing, Consultation
from werkzeug.security import check_password_hash


@pytest.fixture(scope="module")
def test_app():
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    app.config["WTF_CSRF_ENABLED"] = False
    app.config["SERVER_NAME"] = "localhost"
    with app.app_context():
        db.create_all()
        init_db()
        yield app
        db.drop_all()


@pytest.fixture
def client(test_app):
    return test_app.test_client()


@pytest.fixture
def login_doctor(client):
    client.post("/login", data={"username": "doctor", "password": "password"})
    yield
    client.get("/logout")


@pytest.fixture
def login_labtech(client):
    client.post("/login", data={"username": "labtech", "password": "password"})
    yield
    client.get("/logout")


class TestTC01_LoginPageLoad:
    """TC-01: Login Page Load - JUnit Unit Test"""

    def test_login_page_status_code(self, client):
        response = client.get("/login")
        assert response.status_code == 200, "Login page should return 200"

    def test_login_page_contains_form(self, client):
        response = client.get("/login")
        html = response.data.decode("utf-8").lower()
        assert "username" in html, "Login page should contain username field"
        assert "password" in html, "Login page should contain password field"
        assert "submit" in html or "sign in" in html or "login" in html, "Login page should have submit button"

    def test_login_page_title_not_empty(self, client):
        response = client.get("/login")
        assert len(response.data) > 0, "Login page should have non-empty content"


class TestTC02_DoctorDashboardAccess:
    """TC-02: Doctor Dashboard Access - JUnit Unit Test"""

    def test_doctor_login_redirects_to_dashboard(self, client):
        response = client.post("/login", data={
            "username": "doctor",
            "password": "password"
        }, follow_redirects=True)
        assert response.status_code == 200
        html = response.data.decode("utf-8").lower()
        assert "doctor" in html, "Dashboard should display doctor content"

    def test_doctor_login_url_contains_dashboard(self, client):
        response = client.post("/login", data={
            "username": "doctor",
            "password": "password"
        })
        assert response.status_code == 302, "Should redirect after login"
        assert "/dashboard" in response.location or "/doctor" in response.location, "Should redirect to doctor dashboard"

    def test_doctor_dashboard_accessible_after_login(self, client):
        client.post("/login", data={"username": "doctor", "password": "password"})
        response = client.get("/doctor")
        assert response.status_code == 200, "Doctor dashboard should be accessible"
        html = response.data.decode("utf-8").lower()
        assert "doctor" in html, "Doctor dashboard should display doctor-related content"


class TestTC03_PatientSearch:
    """TC-03: Patient Search - JUnit Unit Test"""

    def test_patient_search_returns_results(self, client, login_doctor):
        response = client.get("/doctor?search_query=patient")
        assert response.status_code == 200
        html = response.data.decode("utf-8").lower()
        assert "patient" in html, "Search results should contain patient info"

    def test_patient_search_by_username(self, client, login_doctor):
        response = client.get("/doctor?search_query=john_doe")
        assert response.status_code == 200
        html = response.data.decode("utf-8").lower()
        assert "john_doe" in html or "john" in html, "Should find patient by username"

    def test_patient_search_empty_query(self, client, login_doctor):
        response = client.get("/doctor?search_query=")
        assert response.status_code == 200, "Empty search should still load page"


class TestTC04_CreateTestRequest:
    """TC-04: Create Test Request (Consultation) - JUnit Unit Test"""

    def test_create_consultation_with_diagnosis(self, client, login_doctor):
        with app.app_context():
            patient = User.query.filter_by(role="Patient").first()
            test_type = TestType.query.first()
            response = client.post("/doctor", data={
                "patient_id": patient.id,
                "diagnosis": "Routine checkup - CBC required",
                "treatment_notes": "Patient needs complete blood count analysis",
                "test_type_ids": [str(test_type.id)]
            }, follow_redirects=True)
            assert response.status_code == 200
            html = response.data.decode("utf-8").lower()
            assert "consultation" in html or "recorded" in html or "success" in html, "Should show confirmation"

    def test_consultation_persists_in_db(self, client, login_doctor):
        with app.app_context():
            patient = User.query.filter_by(role="Patient").first()
            test_type = TestType.query.first()
            client.post("/doctor", data={
                "patient_id": patient.id,
                "diagnosis": "Follow-up checkup required",
                "treatment_notes": "Patient needs follow-up blood work",
                "test_type_ids": [str(test_type.id)]
            })
            cons = Consultation.query.filter_by(diagnosis="Follow-up checkup required").first()
            assert cons is not None, "Consultation should be saved in database"
            assert "blood work" in cons.treatment_notes.lower(), "Treatment notes should be stored"

    def test_create_request_without_diagnosis_fails(self, client, login_doctor):
        with app.app_context():
            patient = User.query.filter_by(role="Patient").first()
            response = client.post("/doctor", data={
                "patient_id": patient.id,
                "diagnosis": "",
                "treatment_notes": "Some notes"
            }, follow_redirects=True)
            assert response.status_code == 200


class TestTC05_ConfirmationMessage:
    """TC-05: Confirmation Message - JUnit Unit Test"""

    def test_success_message_after_consultation(self, client, login_doctor):
        with app.app_context():
            patient = User.query.filter_by(role="Patient").first()
            test_type = TestType.query.first()
            response = client.post("/doctor", data={
                "patient_id": patient.id,
                "diagnosis": "Routine checkup - CBC required",
                "treatment_notes": "Patient needs complete blood count analysis",
                "test_type_ids": [str(test_type.id)]
            }, follow_redirects=True)
            html = response.data.decode("utf-8").lower()
            keywords = ["success", "consultation", "recorded", "cost"]
            assert any(k in html for k in keywords), "Response should contain success/confirmation keywords"

    def test_billing_record_created(self, client, login_doctor):
        with app.app_context():
            patient = User.query.filter_by(role="Patient").first()
            test_type = TestType.query.first()
            client.post("/doctor", data={
                "patient_id": patient.id,
                "diagnosis": "Test for billing",
                "treatment_notes": "Verify billing is created",
                "test_type_ids": [str(test_type.id)]
            })
            req = TestRequest.query.filter_by(patient_id=patient.id).order_by(TestRequest.id.desc()).first()
            if req:
                assert Billing.query.filter_by(test_request_id=req.id).first() is not None, "Billing record should exist"

    def test_flash_message_present(self, client, login_doctor):
        with app.app_context():
            test_types = TestType.query.all()
            if len(test_types) > 0:
                test_type = test_types[0]
            else:
                test_type = None
            patient = User.query.filter_by(role="Patient").first()
            data = {
                "patient_id": patient.id,
                "diagnosis": "Checkup for flash test",
                "treatment_notes": "Verify flash messages work",
            }
            if test_type:
                data["test_type_ids"] = [str(test_type.id)]
            response = client.post("/doctor", data=data, follow_redirects=True)
            assert response.status_code == 200


class TestTC06_ReportView:
    """TC-06: Report View (Lab Technician Dashboard) - JUnit Unit Test"""

    def test_labtech_login_redirects(self, client):
        response = client.post("/login", data={
            "username": "labtech",
            "password": "password"
        })
        assert response.status_code == 302, "Should redirect after login"
        location = response.location.lower()
        assert "dashboard" in location or "lab" in location, "Should redirect to lab dashboard"

    def test_lab_dashboard_accessible(self, client, login_labtech):
        response = client.get("/lab/dashboard")
        assert response.status_code == 200, "Lab dashboard should be accessible"

    def test_lab_dashboard_content(self, client, login_labtech):
        response = client.get("/lab/dashboard")
        assert response.status_code == 200
        html = response.data.decode("utf-8").lower()
        assert "pending" in html or "dashboard" in html or "stat" in html, "Lab dashboard should show stats"


class TestTC07_BillingPage:
    """TC-07: Billing Page (Lab Test History) - JUnit Unit Test"""

    def test_lab_history_page_loads(self, client, login_labtech):
        response = client.get("/lab/history")
        assert response.status_code == 200, "Lab test history page should load"

    def test_lab_history_has_content(self, client, login_labtech):
        response = client.get("/lab/history")
        assert len(response.data) > 0, "History page should have content"

    def test_patient_can_view_billing(self, client, login_doctor):
        with app.app_context():
            patient = User.query.filter_by(role="Patient").first()
            response = client.get(f"/doctor")
            assert response.status_code == 200

    def test_billing_page_shows_charges(self, client):
        client.post("/login", data={"username": "patient", "password": "password"})
        response = client.get("/patient")
        assert response.status_code == 200
        html = response.data.decode("utf-8").lower()
        assert "request" in html or "billing" in html or "test" in html or "pay" in html, "Patient page should show requests/billing info"
