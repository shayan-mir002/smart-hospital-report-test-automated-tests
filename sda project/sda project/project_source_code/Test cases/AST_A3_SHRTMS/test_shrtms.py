"""
=============================================================
  Smart Hospital Report Test Management System (SHRTMS)
  Capital University of Science & Technology
  Department of Software Engineering

  Course    : SE4343 – Automated Software Testing
  Assignment: 3 | Sprint 1
  Semester  : Spring 2026
  Instructor: Syeda Hafsa Ali

  Group Members:
    Shayan Ahmed Mir  |  BSE233147
    Uzair Shahid      |  BSE233001
    Qasim Zahoor      |  BSE233121

=============================================================
  Unit Test Suite – 4 Modules, 32 Test Cases

  Modules Under Test:
    1. User Module        – Registration & Role Assignment
    2. TestType Module    – Availability Check & Cost Calculation
    3. Billing Module     – Payment Processing Logic
    4. Laboratory Module  – Load Balancing & Capacity Management

  Test Data Entry Strategy:
    JSON -> test_data/users.json       (User module seed data)
    JSON -> test_data/test_types.json  (TestType module seed data)
    XML  -> test_data/laboratories.xml (Laboratory module via ElementTree)

  Source Components:
    src/user_component.py
    src/testtype_component.py
    src/billing_component.py
    src/laboratory_component.py

  Run:
    pip install -r requirements.txt
    pytest test_shrtms.py -v
=============================================================
"""

import os
import sys
import json
import pytest
import xml.etree.ElementTree as ET
from datetime import datetime
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.user_component import UserComponent
from src.testtype_component import TestTypeComponent
from src.billing_component import BillingComponent
from src.laboratory_component import LaboratoryComponent

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "test_data")

def data_path(filename):
    return os.path.join(DATA_DIR, filename)

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["TESTING"] = True
    app.secret_key = "shrtms_test_key"
    db.init_app(app)
    return app

# ── Database Models ─────────────────────────────────────────

class User(db.Model):
    __tablename__ = "user"
    id       = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    role     = db.Column(db.String(20), nullable=False)
    age      = db.Column(db.Integer, nullable=True)
    gender   = db.Column(db.String(10), nullable=True)

class LabTestType(db.Model):
    __tablename__ = "lab_test_type"
    id        = db.Column(db.Integer, primary_key=True)
    name      = db.Column(db.String(100), nullable=False)
    cost      = db.Column(db.Float, nullable=False)
    available = db.Column(db.Boolean, default=True)

class Laboratory(db.Model):
    __tablename__ = "laboratory"
    id           = db.Column(db.Integer, primary_key=True)
    name         = db.Column(db.String(100), nullable=False)
    location     = db.Column(db.String(200), nullable=False)
    capacity     = db.Column(db.Integer, default=50)
    current_load = db.Column(db.Integer, default=0)

class TestRequest(db.Model):
    __tablename__ = "test_request"
    id            = db.Column(db.Integer, primary_key=True)
    patient_id    = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    doctor_id     = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    test_type_id  = db.Column(db.Integer, db.ForeignKey("lab_test_type.id"), nullable=False)
    laboratory_id = db.Column(db.Integer, db.ForeignKey("laboratory.id"), nullable=True)
    status        = db.Column(db.String(20), default="Pending")
    result        = db.Column(db.Text, nullable=True)
    request_date  = db.Column(db.DateTime, default=datetime.utcnow)

class Billing(db.Model):
    __tablename__ = "billing"
    id               = db.Column(db.Integer, primary_key=True)
    test_request_id  = db.Column(db.Integer, db.ForeignKey("test_request.id"), nullable=False)
    amount           = db.Column(db.Float, nullable=False)
    payment_method   = db.Column(db.String(50), nullable=True)
    payment_status   = db.Column(db.String(20), default="Pending")
    transaction_date = db.Column(db.DateTime, nullable=True)

# ── Test Data Loaders ───────────────────────────────────────

def load_users_from_json():
    with open(data_path("users.json"), encoding="utf-8") as f:
        return json.load(f)

def load_test_types_from_json():
    with open(data_path("test_types.json"), encoding="utf-8") as f:
        return json.load(f)

def load_labs_from_xml():
    tree = ET.parse(data_path("laboratories.xml"))
    root = tree.getroot()
    labs = []
    for lab_el in root.findall("lab"):
        labs.append(Laboratory(
            name         = lab_el.find("name").text,
            location     = lab_el.find("location").text,
            capacity     = int(lab_el.find("capacity").text),
            current_load = int(lab_el.find("current_load").text),
        ))
    return labs

# ── Pytest Fixtures ─────────────────────────────────────────

@pytest.fixture(scope="function")
def app_ctx():
    app = create_app()
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def seeded_db(app_ctx):
    for u in load_users_from_json():
        db.session.add(User(
            username = u["username"],
            password = generate_password_hash(u["password"]),
            role     = u["role"],
            age      = u["age"],
            gender   = u["gender"],
        ))
    for t in load_test_types_from_json():
        db.session.add(LabTestType(
            name      = t["name"],
            cost      = t["cost"],
            available = t["available"],
        ))
    for lab in load_labs_from_xml():
        db.session.add(lab)
    db.session.commit()
    return app_ctx

# ══════════════════════════════════════════════════════════════
#  MODULE 1 — USER MODULE  (TC-U01 to TC-U07)
# ══════════════════════════════════════════════════════════════

class TestUserModule:
    """Registration, role assignment, and password security."""

    def test_TC_U01_all_json_users_persisted(self, seeded_db):
        """TC-U01 [Positive] – All 5 JSON users inserted into DB."""
        assert User.query.count() == 5

    def test_TC_U02_doctor_role_assigned(self, seeded_db):
        """TC-U02 [Positive] – dr_ali stored with role=Doctor."""
        doc = User.query.filter_by(username="dr_ali").first()
        assert doc is not None
        assert doc.role == "Doctor"

    def test_TC_U03_patient_role_assigned(self, seeded_db):
        """TC-U03 [Positive] – pt_sara stored with role=Patient."""
        pat = User.query.filter_by(username="pt_sara").first()
        assert pat is not None
        assert pat.role == "Patient"

    def test_TC_U04_password_hashed_not_plaintext(self, seeded_db):
        """TC-U04 [Positive] – Password is hashed, not plaintext."""
        user = User.query.filter_by(username="dr_ali").first()
        assert user.password != "Ali@1234"
        assert UserComponent.is_password_hashed(user.password)
        assert UserComponent.verify_password(user.password, "Ali@1234") is True

    def test_TC_U05_wrong_password_fails(self, seeded_db):
        """TC-U05 [Negative] – Incorrect password fails hash check."""
        user = User.query.filter_by(username="pt_sara").first()
        assert UserComponent.verify_password(user.password, "WrongPass999") is False

    def test_TC_U06_duplicate_username_rejected(self, seeded_db):
        """TC-U06 [Negative] – Duplicate username raises IntegrityError."""
        from sqlalchemy.exc import IntegrityError
        dup = User(username="dr_ali",
                   password=generate_password_hash("x"),
                   role="Doctor")
        db.session.add(dup)
        with pytest.raises(IntegrityError):
            db.session.commit()
        db.session.rollback()

    def test_TC_U07_all_four_roles_present(self, seeded_db):
        """TC-U07 [Positive] – All 4 roles (Doctor, Patient, LabTech, Admin) in DB."""
        roles = {u.role for u in User.query.all()}
        assert {"Doctor", "Patient", "LabTech", "Admin"}.issubset(roles)

# ══════════════════════════════════════════════════════════════
#  MODULE 2 — TEST TYPE MODULE  (TC-T01 to TC-T07)
# ══════════════════════════════════════════════════════════════

class TestTestTypeModule:
    """Test availability checks and cost calculation."""

    def test_TC_T01_available_test_passes(self, seeded_db):
        """TC-T01 [Positive] – Available test returns Available."""
        blood = LabTestType.query.filter_by(name="Blood Test").first()
        ok, msg = TestTypeComponent.check_availability(blood)
        assert ok is True
        assert msg == "Available"

    def test_TC_T02_unavailable_test_blocked(self, seeded_db):
        """TC-T02 [Negative] – Unavailable test returns blocked message."""
        xray = LabTestType.query.filter_by(name="X-Ray").first()
        ok, msg = TestTypeComponent.check_availability(xray)
        assert ok is False
        assert "unavailable" in msg.lower()

    def test_TC_T03_nonexistent_test_id_rejected(self, seeded_db):
        """TC-T03 [Negative] – Nonexistent test returns 'not found'."""
        ok, msg = TestTypeComponent.check_availability(None)
        assert ok is False
        assert "not found" in msg.lower()

    def test_TC_T04_multi_test_cost_correct(self, seeded_db):
        """TC-T04 [Positive] – Blood Test (50) + Urinalysis (35) = 85.0."""
        blood = LabTestType.query.filter_by(name="Blood Test").first()
        urine = LabTestType.query.filter_by(name="Urinalysis").first()
        assert TestTypeComponent.calculate_total_cost([blood, urine]) == 85.0

    def test_TC_T05_single_expensive_test_cost(self, seeded_db):
        """TC-T05 [Positive] – MRI Scan alone = 500.0."""
        mri = LabTestType.query.filter_by(name="MRI Scan").first()
        assert TestTypeComponent.calculate_total_cost([mri]) == 500.0

    def test_TC_T06_empty_list_zero_cost(self, seeded_db):
        """TC-T06 [Negative] – Empty list gives cost = 0.0."""
        assert TestTypeComponent.calculate_total_cost([]) == 0.0

    def test_TC_T07_all_five_types_seeded(self, seeded_db):
        """TC-T07 [Positive] – Exactly 5 test types from JSON in DB."""
        assert LabTestType.query.count() == 5

# ══════════════════════════════════════════════════════════════
#  MODULE 3 — BILLING MODULE  (TC-B01 to TC-B08)
# ══════════════════════════════════════════════════════════════

class TestBillingModule:
    """Payment processing, status updates, and validation."""

    @pytest.fixture(autouse=True)
    def create_pending_billing(self, seeded_db):
        doc  = User.query.filter_by(role="Doctor").first()
        pat  = User.query.filter_by(role="Patient").first()
        test = LabTestType.query.filter_by(name="Blood Test").first()
        req  = TestRequest(patient_id=pat.id, doctor_id=doc.id,
                           test_type_id=test.id, status="Pending")
        db.session.add(req)
        db.session.flush()
        bill = Billing(test_request_id=req.id, amount=test.cost,
                       payment_status="Pending")
        db.session.add(bill)
        db.session.commit()
        self.bill_id = bill.id
        self.amount  = test.cost

    def test_TC_B01_valid_payment_succeeds(self, seeded_db):
        """TC-B01 [Positive] – Valid payment method returns success."""
        bill = Billing.query.get(self.bill_id)
        ok, msg = BillingComponent.process_payment(bill, "Credit Card", db.session)
        assert ok is True
        assert "successful" in msg.lower()

    def test_TC_B02_status_set_to_paid(self, seeded_db):
        """TC-B02 [Positive] – Payment status becomes 'Paid'."""
        bill = Billing.query.get(self.bill_id)
        BillingComponent.process_payment(bill, "Cash", db.session)
        assert BillingComponent.get_billing_status(bill) == "Paid"

    def test_TC_B03_transaction_date_populated(self, seeded_db):
        """TC-B03 [Positive] – Transaction date is set after payment."""
        bill = Billing.query.get(self.bill_id)
        BillingComponent.process_payment(bill, "Debit Card", db.session)
        assert bill.transaction_date is not None

    def test_TC_B04_payment_method_persisted(self, seeded_db):
        """TC-B04 [Positive] – Payment method stored correctly."""
        bill = Billing.query.get(self.bill_id)
        BillingComponent.process_payment(bill, "Online Transfer", db.session)
        assert bill.payment_method == "Online Transfer"

    def test_TC_B05_double_payment_rejected(self, seeded_db):
        """TC-B05 [Negative] – Already-paid bill returns False."""
        bill = Billing.query.get(self.bill_id)
        BillingComponent.process_payment(bill, "Cash", db.session)
        ok, msg = BillingComponent.process_payment(bill, "Cash", db.session)
        assert ok is False
        assert "already paid" in msg.lower()

    def test_TC_B06_empty_method_rejected(self, seeded_db):
        """TC-B06 [Negative] – Empty payment method rejected."""
        bill = Billing.query.get(self.bill_id)
        ok, msg = BillingComponent.process_payment(bill, "", db.session)
        assert ok is False
        assert "payment method required" in msg.lower()

    def test_TC_B07_invalid_billing_id_rejected(self, seeded_db):
        """TC-B07 [Negative] – Nonexistent billing returns not found."""
        ok, msg = BillingComponent.process_payment(None, "Cash", db.session)
        assert ok is False
        assert "not found" in msg.lower()

    def test_TC_B08_amount_matches_test_cost(self, seeded_db):
        """TC-B08 [Positive] – Billed amount equals Blood Test cost (50.0)."""
        bill = Billing.query.get(self.bill_id)
        assert bill.amount == 50.0

# ══════════════════════════════════════════════════════════════
#  MODULE 4 — LABORATORY MODULE  (TC-L01 to TC-L10)
# ══════════════════════════════════════════════════════════════

class TestLaboratoryModule:
    """Lab assignment, load balancing, and capacity management."""

    @pytest.fixture(autouse=True)
    def create_test_request(self, seeded_db):
        doc  = User.query.filter_by(role="Doctor").first()
        pat  = User.query.filter_by(role="Patient").first()
        test = LabTestType.query.filter_by(name="MRI Scan").first()
        req  = TestRequest(patient_id=pat.id, doctor_id=doc.id,
                           test_type_id=test.id, status="Paid")
        db.session.add(req)
        db.session.commit()
        self.req_id = req.id

    def test_TC_L01_xml_loads_three_labs(self, seeded_db):
        """TC-L01 [Positive] – XML file yields 3 Laboratory records."""
        assert Laboratory.query.count() == 3

    def test_TC_L02_central_lab_values_from_xml(self, seeded_db):
        """TC-L02 [Positive] – Central Lab values match XML."""
        lab = Laboratory.query.filter_by(name="Central Lab").first()
        assert lab.capacity == 5
        assert lab.current_load == 0

    def test_TC_L03_radiology_lab_is_full(self, seeded_db):
        """TC-L03 [Positive] – Radiology Lab load equals capacity."""
        lab = Laboratory.query.filter_by(name="Radiology Lab").first()
        assert LaboratoryComponent.is_lab_full(lab) is True

    def test_TC_L04_least_loaded_lab_assigned(self, seeded_db):
        """TC-L04 [Positive] – Least-loaded lab (Central Lab) is assigned."""
        labs = Laboratory.query.all()
        req = TestRequest.query.get(self.req_id)
        ok, name = LaboratoryComponent.assign_lab(req, labs, db.session)
        assert ok is True
        assert name == "Central Lab"

    def test_TC_L05_load_increments_after_assignment(self, seeded_db):
        """TC-L05 [Positive] – Lab load increases after assignment."""
        central = Laboratory.query.filter_by(name="Central Lab").first()
        before = central.current_load
        labs = Laboratory.query.all()
        req = TestRequest.query.get(self.req_id)
        LaboratoryComponent.assign_lab(req, labs, db.session)
        db.session.refresh(central)
        assert central.current_load == before + 1

    def test_TC_L06_request_gets_laboratory_id(self, seeded_db):
        """TC-L06 [Positive] – TestRequest.laboratory_id is set after assignment."""
        labs = Laboratory.query.all()
        req = TestRequest.query.get(self.req_id)
        LaboratoryComponent.assign_lab(req, labs, db.session)
        assert req.laboratory_id is not None

    def test_TC_L07_full_lab_never_assigned(self, seeded_db):
        """TC-L07 [Negative] – Full lab never assigned."""
        labs = Laboratory.query.all()
        req = TestRequest.query.get(self.req_id)
        LaboratoryComponent.assign_lab(req, labs, db.session)
        lab = Laboratory.query.get(req.laboratory_id)
        assert lab.name != "Radiology Lab"

    def test_TC_L08_zero_capacity_lab_excluded(self, seeded_db):
        """TC-L08 [Negative] – Zero-capacity lab never assigned."""
        labs = Laboratory.query.all()
        req = TestRequest.query.get(self.req_id)
        LaboratoryComponent.assign_lab(req, labs, db.session)
        lab = Laboratory.query.get(req.laboratory_id)
        assert lab.name != "Pathology Lab"

    def test_TC_L09_all_labs_full_returns_false(self, seeded_db):
        """TC-L09 [Negative] – All labs full returns graceful failure."""
        central = Laboratory.query.filter_by(name="Central Lab").first()
        central.current_load = central.capacity
        db.session.commit()
        labs = Laboratory.query.all()
        req = TestRequest.query.get(self.req_id)
        ok, msg = LaboratoryComponent.assign_lab(req, labs, db.session)
        assert ok is False
        assert "no lab available" in msg.lower()

    def test_TC_L10_invalid_request_id_fails_gracefully(self, seeded_db):
        """TC-L10 [Negative] – Invalid request ID returns 'not found'."""
        labs = Laboratory.query.all()
        ok, msg = LaboratoryComponent.assign_lab(None, labs, db.session)
        assert ok is False
        assert "not found" in msg.lower()
