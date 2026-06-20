import os
from app import app
from extensions import db
from models import User, TestType, Laboratory

def init_db():
    with app.app_context():
        # Create tables
        print("Creating database tables...")
        db.create_all()
        
        # Check if Admin exists, otherwise create demo users
        if not User.query.filter_by(username='admin').first():
            print("Initializing demo data...")
            
            from werkzeug.security import generate_password_hash
            
            # Create Users
            admin = User(username='admin', password=generate_password_hash('admin123'), role='Admin')
            doctor = User(username='doctor', password=generate_password_hash('doctor123'), role='Doctor')
            labtech = User(username='labtech', password=generate_password_hash('labtech123'), role='LabTech')
            patient = User(username='patient', password=generate_password_hash('patient123'), role='Patient', age=30, gender='Male')
            
            db.session.add_all([admin, doctor, labtech, patient])
            
            # Create Test Types
            tests = [
                TestType(name='Complete Blood Count (CBC)', cost=50.0, available=True),
                TestType(name='Blood Glucose', cost=30.0, available=True),
                TestType(name='Lipid Profile', cost=75.0, available=True),
                TestType(name='Liver Function Test', cost=90.0, available=True),
                TestType(name='Kidney Function Test', cost=85.0, available=True),
                TestType(name='Thyroid Profile', cost=110.0, available=True),
                TestType(name='Urine Analysis', cost=25.0, available=True),
                TestType(name='X-Ray Chest', cost=120.0, available=True),
                TestType(name='ECG', cost=60.0, available=True)
            ]
            db.session.add_all(tests)
            
            # Create Laboratories
            labs = [
                Laboratory(name='Main Clinical Lab', location='Building A, 1st Floor', capacity=50),
                Laboratory(name='Pathology Wing', location='Building B, Ground Floor', capacity=30),
                Laboratory(name='Radiology Dept', location='Building A, Basement', capacity=20)
            ]
            db.session.add_all(labs)
            
            db.session.commit()
            print("Database initialized successfully with demo data.")
        else:
            print("Database already exists and contains data.")

if __name__ == "__main__":
    init_db()
