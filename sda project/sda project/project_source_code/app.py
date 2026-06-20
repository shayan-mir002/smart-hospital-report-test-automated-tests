import os
from datetime import datetime
from flask import Flask, render_template
from flask_login import current_user
from werkzeug.security import generate_password_hash

from dotenv import load_dotenv

from extensions import db, login_manager, mail
from models import User, TestType, Laboratory, TestRequest, Billing, PatientProblem, Prescription, LabRequestFromDoctor, Notification
from _notification_helpers import create_notification

load_dotenv()
load_dotenv('shrms.env')

app = Flask(__name__)

# Database Configuration
MYSQL_USER = os.getenv('MYSQL_USER', 'root')
MYSQL_PASSWORD = os.getenv('MYSQL_PASSWORD', '')
MYSQL_HOST = os.getenv('MYSQL_HOST', 'localhost')
MYSQL_DB = os.getenv('MYSQL_DB', 'hospital_db')

if os.getenv('SUPABASE_DB_URL'):
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('SUPABASE_DB_URL')
elif os.getenv('MYSQL_URL'):
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('MYSQL_URL')
elif os.getenv('USE_MYSQL') == 'true':
    app.config['SQLALCHEMY_DATABASE_URI'] = f'mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}/{MYSQL_DB}'
else:
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = os.getenv('SECRET_KEY', 'dev_secret_key')

# Email Configuration
app.config['MAIL_SERVER'] = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
app.config['MAIL_PORT'] = int(os.getenv('MAIL_PORT', 587))
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME', '')
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD', '')
app.config['MAIL_DEFAULT_SENDER'] = os.getenv('MAIL_DEFAULT_SENDER', 'noreply@hospital.com')

# Initialize Extensions
db.init_app(app)
login_manager.init_app(app)
mail.init_app(app)
login_manager.login_view = 'core.login'

# Register Blueprints
from blueprints import lab_bp, admin_bp, doctor_bp, patient_bp, core_bp
app.register_blueprint(lab_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(doctor_bp)
app.register_blueprint(patient_bp)
app.register_blueprint(core_bp)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


@app.context_processor
def inject_notifications():
    if current_user.is_authenticated:
        unread = Notification.query.filter_by(user_id=current_user.id, is_read=False).count()
        return {'unread_notifications': unread}
    return {'unread_notifications': 0}


def init_db():
    with app.app_context():
        db.create_all()
        if not User.query.first():
            print("Initializing dummy data...")
            admin = User(username='admin', password=generate_password_hash('password'), role='Admin')
            doctor = User(username='doctor', password=generate_password_hash('password'), role='Doctor')
            doctor2 = User(username='dr_smith', password=generate_password_hash('password'), role='Doctor')
            patient = User(username='patient', password=generate_password_hash('password'), role='Patient', age=30, gender='Male')
            patient2 = User(username='john_doe', password=generate_password_hash('password'), role='Patient', age=45, gender='Male')
            patient3 = User(username='jane_smith', password=generate_password_hash('password'), role='Patient', age=28, gender='Female')
            labtech = User(username='labtech', password=generate_password_hash('password'), role='LabTech')
            labtech2 = User(username='lab_maria', password=generate_password_hash('password'), role='LabTech')

            db.session.add_all([admin, doctor, doctor2, patient, patient2, patient3, labtech, labtech2])
            db.session.flush()

            test_types = [
                TestType(name='Blood Test', cost=50.0, available=True),
                TestType(name='X-Ray', cost=150.0, available=True),
                TestType(name='MRI', cost=500.0, available=True),
                TestType(name='CT Scan', cost=350.0, available=True),
                TestType(name='Ultrasound', cost=100.0, available=True),
                TestType(name='Urinalysis', cost=35.0, available=True),
                TestType(name='Liver Function Test', cost=75.0, available=True),
            ]
            db.session.add_all(test_types)
            db.session.flush()
            t1, t2, t3, t4, t5, t6, t7 = test_types

            labs = [
                Laboratory(name='Central Laboratory', location='Building A, Floor 1', capacity=50, current_load=0),
                Laboratory(name='Radiology Lab', location='Building B, Floor 2', capacity=30, current_load=0),
                Laboratory(name='Pathology Lab', location='Building A, Floor 3', capacity=40, current_load=0),
            ]
            db.session.add_all(labs)
            db.session.flush()

            req1 = TestRequest(patient_id=patient.id, doctor_id=doctor.id, test_type_id=t1.id, status='Paid', request_date=datetime.utcnow())
            db.session.add(req1)
            db.session.flush()
            db.session.add(Billing(test_request_id=req1.id, amount=t1.cost, payment_status='Paid', payment_method='Credit Card', transaction_date=datetime.utcnow()))

            req2 = TestRequest(patient_id=patient2.id, doctor_id=doctor.id, test_type_id=t2.id, status='Paid', request_date=datetime.utcnow())
            db.session.add(req2)
            db.session.flush()
            db.session.add(Billing(test_request_id=req2.id, amount=t2.cost, payment_status='Paid', payment_method='Debit Card', transaction_date=datetime.utcnow()))

            req3 = TestRequest(patient_id=patient3.id, doctor_id=doctor2.id, test_type_id=t5.id, status='Paid', request_date=datetime.utcnow())
            db.session.add(req3)
            db.session.flush()
            db.session.add(Billing(test_request_id=req3.id, amount=t5.cost, payment_status='Paid', payment_method='Cash', transaction_date=datetime.utcnow()))

            req4 = TestRequest(patient_id=patient.id, doctor_id=doctor2.id, test_type_id=t3.id, status='Pending', request_date=datetime.utcnow())
            db.session.add(req4)
            db.session.flush()
            db.session.add(Billing(test_request_id=req4.id, amount=t3.cost, payment_status='Pending'))

            create_notification(labtech.id, "Welcome to Lab Dashboard! You have new paid test requests.")
            create_notification(labtech.id, "3 new paid tests are waiting for laboratory assignment.")

            prob1 = PatientProblem(patient_id=patient.id, doctor_id=doctor.id, symptoms="I have been having severe headaches and dizziness for the past week. Sometimes I feel lightheaded when standing up.", status='Pending')
            db.session.add(prob1)
            db.session.flush()

            prob2 = PatientProblem(patient_id=patient2.id, doctor_id=doctor.id, symptoms="Persistent cough and fever for 3 days.", status='Reviewed')
            db.session.add(prob2)
            db.session.flush()

            db.session.add(Prescription(problem_id=prob2.id, doctor_id=doctor.id, patient_id=patient2.id, diagnosis="Common cold with mild respiratory infection", medicines="Amoxicillin 500mg - 3 times a day for 5 days\nParacetamol 650mg - as needed for fever\nCough syrup - 2 teaspoons at bedtime", notes="Rest for 2 days, drink plenty of fluids. Follow up if fever persists."))

            lab_req = LabRequestFromDoctor(problem_id=prob2.id, doctor_id=doctor.id, patient_id=patient2.id, test_description="Blood test required - Complete Blood Count (CBC) and Malaria Parasite test", status='Pending')
            db.session.add(lab_req)
            create_notification(labtech.id, f"Dr. {doctor.username} has requested lab tests for patient {patient2.username}: Blood test required")

            db.session.commit()
            print("Dummy data initialized with sample test requests.")


if __name__ == '__main__':
    init_db()
    app.run(debug=True)
