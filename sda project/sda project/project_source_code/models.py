from datetime import datetime
from flask_login import UserMixin
from extensions import db
from sqlalchemy.orm import backref

# --- Models ---
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False) # Increased length for Hash
    role = db.Column(db.String(20), nullable=False)  # 'Admin', 'Doctor', 'Patient', 'LabTech'
    age = db.Column(db.Integer, nullable=True)
    gender = db.Column(db.String(10), nullable=True)

    # Relationships
    notifications = db.relationship('Notification', backref='user', lazy=True)

class TestType(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    cost = db.Column(db.Float, nullable=False)
    available = db.Column(db.Boolean, default=True)  # Availability flag

class Laboratory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(200), nullable=False)
    capacity = db.Column(db.Integer, default=50)  # Max concurrent tests
    current_load = db.Column(db.Integer, default=0)  # Current pending tests

class Consultation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    doctor_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    patient_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    diagnosis = db.Column(db.Text, nullable=False)
    treatment_notes = db.Column(db.Text, nullable=False)
    consultation_date = db.Column(db.DateTime, default=datetime.utcnow)

    doctor = db.relationship('User', foreign_keys=[doctor_id])
    patient = db.relationship('User', foreign_keys=[patient_id])

class Billing(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    test_request_id = db.Column(db.Integer, db.ForeignKey('test_request.id'), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    payment_method = db.Column(db.String(50), nullable=True)
    payment_status = db.Column(db.String(20), default='Pending') # 'Pending', 'Paid'
    transaction_date = db.Column(db.DateTime, nullable=True)

class Notification(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    message = db.Column(db.String(255), nullable=False)
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class TestRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    test_type_id = db.Column(db.Integer, db.ForeignKey('test_type.id'), nullable=False)
    consultation_id = db.Column(db.Integer, db.ForeignKey('consultation.id'), nullable=True) # Linked to Consultation
    lab_tech_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True) # Lab Tech assignment
    laboratory_id = db.Column(db.Integer, db.ForeignKey('laboratory.id'), nullable=True) # Laboratory assignment
    
    status = db.Column(db.String(20), default='Pending')  # 'Pending', 'Paid', 'Processing', 'Completed'
    result = db.Column(db.Text, nullable=True)
    remarks = db.Column(db.Text, nullable=True)
    report_date = db.Column(db.DateTime, nullable=True)
    request_date = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    patient = db.relationship('User', foreign_keys=[patient_id], backref='test_requests_as_patient')
    doctor = db.relationship('User', foreign_keys=[doctor_id], backref='test_requests_as_doctor')
    test_type = db.relationship('TestType', backref='test_requests')
    billing = db.relationship('Billing', backref='test_request', uselist=False)
    lab_tech = db.relationship('User', foreign_keys=[lab_tech_id])
    laboratory = db.relationship('Laboratory', backref='test_requests')

class PatientProblem(db.Model):
    __tablename__ = 'patient_problem'
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    symptoms = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), default='Pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    patient = db.relationship('User', foreign_keys=[patient_id], backref='problems_as_patient')
    doctor = db.relationship('User', foreign_keys=[doctor_id], backref='problems_as_doctor')

class Prescription(db.Model):
    __tablename__ = 'prescription'
    id = db.Column(db.Integer, primary_key=True)
    problem_id = db.Column(db.Integer, db.ForeignKey('patient_problem.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    patient_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    diagnosis = db.Column(db.Text, nullable=False)
    medicines = db.Column(db.Text, nullable=True)
    notes = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    problem = db.relationship('PatientProblem', backref=backref('prescription', uselist=False))
    doctor = db.relationship('User', foreign_keys=[doctor_id])
    patient = db.relationship('User', foreign_keys=[patient_id])

class LabRequestFromDoctor(db.Model):
    __tablename__ = 'lab_request_from_doctor'
    id = db.Column(db.Integer, primary_key=True)
    problem_id = db.Column(db.Integer, db.ForeignKey('patient_problem.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    patient_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    test_description = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), default='Pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    problem = db.relationship('PatientProblem', backref='lab_requests')
    doctor = db.relationship('User', foreign_keys=[doctor_id])
    patient = db.relationship('User', foreign_keys=[patient_id])
