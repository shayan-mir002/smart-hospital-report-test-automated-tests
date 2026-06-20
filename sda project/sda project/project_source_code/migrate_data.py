import os
import sqlite3
from app import app, db, User, Laboratory, TestType, Consultation, Notification, TestRequest, Billing
from dotenv import load_dotenv

# Load env to get Supabase URL
load_dotenv('shrms.env')

def migrate_data():
    # 1. Ensure Supabase tables exist
    print("Creating tables in Supabase...")
    with app.app_context():
        db.create_all()
        print("Tables created (if they didn't exist).")

    # 2. Connect to local SQLite
    db_path = 'hospital.db'
    if not os.path.exists(db_path):
        db_path = os.path.join('instance', 'hospital.db')
    
    if not os.path.exists(db_path):
        print(f"Error: {db_path} not found. No data to migrate.")
        return

    print(f"Connecting to local SQLite database at {db_path}...")
    local_conn = sqlite3.connect(db_path)
    local_conn.row_factory = sqlite3.Row
    cursor = local_conn.cursor()

    with app.app_context():
        # Clean destination? (Optional, maybe dangerous)
        # db.drop_all() 
        # db.create_all()

        try:
            # --- 1. Users ---
            print("Migrating Users...")
            cursor.execute("SELECT * FROM user")
            users = cursor.fetchall()
            for u in users:
                if not User.query.get(u['id']):
                    new_user = User(
                        id=u['id'],
                        username=u['username'],
                        password=u['password'],
                        role=u['role'],
                        age=u['age'],
                        gender=u['gender']
                    )
                    db.session.add(new_user)
            db.session.commit()
            print(f"Migrated {len(users)} users.")

            # --- 2. Laboratories ---
            print("Migrating Laboratories...")
            cursor.execute("SELECT * FROM laboratory")
            labs = cursor.fetchall()
            for l in labs:
                if not Laboratory.query.get(l['id']):
                    new_lab = Laboratory(
                        id=l['id'],
                        name=l['name'],
                        location=l['location'],
                        capacity=l['capacity'],
                        current_load=l['current_load']
                    )
                    db.session.add(new_lab)
            db.session.commit()
            print(f"Migrated {len(labs)} laboratories.")

            # --- 3. Test Types ---
            print("Migrating Test Types...")
            cursor.execute("SELECT * FROM test_type")
            tests = cursor.fetchall()
            for t in tests:
                if not TestType.query.get(t['id']):
                    new_test = TestType(
                        id=t['id'],
                        name=t['name'],
                        cost=t['cost'],
                        available=bool(t['available'])
                    )
                    db.session.add(new_test)
            db.session.commit()
            print(f"Migrated {len(tests)} test types.")

            # --- 4. Notifications ---
            print("Migrating Notifications...")
            cursor.execute("SELECT * FROM notification")
            notifs = cursor.fetchall()
            for n in notifs:
                if not Notification.query.get(n['id']):
                   new_n = Notification(
                       id=n['id'],
                       user_id=n['user_id'],
                       message=n['message'],
                       is_read=bool(n['is_read']),
                       created_at=datetime.datetime.strptime(n['created_at'], '%Y-%m-%d %H:%M:%S.%f') if isinstance(n['created_at'], str) else n['created_at']
                   )
                   db.session.add(new_n)
            db.session.commit()
            print(f"Migrated {len(notifs)} notifications.")

            # --- 5. Consultations ---
            print("Migrating Consultations...")
            cursor.execute("SELECT * FROM consultation")
            consults = cursor.fetchall()
            for c in consults:
                if not Consultation.query.get(c['id']):
                    cid = c['id']
                    # Handle dates
                    c_date = c['consultation_date']
                    if isinstance(c_date, str):
                        try:
                            c_date = datetime.datetime.strptime(c_date, '%Y-%m-%d %H:%M:%S.%f')
                        except:
                            try:
                                c_date = datetime.datetime.strptime(c_date, '%Y-%m-%d %H:%M:%S')
                            except:
                                c_date = datetime.datetime.utcnow()

                    new_c = Consultation(
                        id=cid,
                        doctor_id=c['doctor_id'],
                        patient_id=c['patient_id'],
                        diagnosis=c['diagnosis'],
                        treatment_notes=c['treatment_notes'],
                        consultation_date=c_date
                    )
                    db.session.add(new_c)
            db.session.commit()
            print(f"Migrated {len(consults)} consultations.")

            # --- 6. Test Requests ---
            print("Migrating Test Requests...")
            cursor.execute("SELECT * FROM test_request")
            reqs = cursor.fetchall()
            for r in reqs:
                if not TestRequest.query.get(r['id']):
                    # Handle dates
                    r_date = r['request_date']
                    if isinstance(r_date, str):
                        try:
                            r_date = datetime.datetime.strptime(r_date, '%Y-%m-%d %H:%M:%S.%f')
                        except:
                            r_date = datetime.datetime.utcnow()
                    
                    rep_date = r.get('report_date')
                    if rep_date and isinstance(rep_date, str):
                        try:
                             rep_date = datetime.datetime.strptime(rep_date, '%Y-%m-%d %H:%M:%S.%f')
                        except:
                             rep_date = None

                    new_r = TestRequest(
                        id=r['id'],
                        patient_id=r['patient_id'],
                        doctor_id=r['doctor_id'],
                        test_type_id=r['test_type_id'],
                        status=r['status'],
                        request_date=r_date,
                        lab_tech_id=r['lab_tech_id'],
                        laboratory_id=r['laboratory_id'],
                        result=r['result'],
                        remarks=r['remarks'],
                        report_date=rep_date
                    )
                    db.session.add(new_r)
            db.session.commit()
            print(f"Migrated {len(reqs)} test requests.")

            # --- 7. Billing ---
            print("Migrating Billings...")
            cursor.execute("SELECT * FROM billing")
            bills = cursor.fetchall()
            for b in bills:
                if not Billing.query.get(b['id']):
                    t_date = b.get('transaction_date')
                    if t_date and isinstance(t_date, str):
                        try:
                             t_date = datetime.datetime.strptime(t_date, '%Y-%m-%d %H:%M:%S.%f')
                        except:
                             t_date = None

                    new_b = Billing(
                        id=b['id'],
                        test_request_id=b['test_request_id'],
                        amount=b['amount'],
                        payment_method=b['payment_method'],
                        payment_status=b['payment_status'],
                        transaction_date=t_date
                    )
                    db.session.add(new_b)
            db.session.commit()
            print(f"Migrated {len(bills)} billings.")
            
            print("\n✅ DATA MIGRATION COMPLETE!")

        except Exception as e:
            print(f"\n❌ ERROR during migration: {e}")
            db.session.rollback()
        finally:
            local_conn.close()

if __name__ == '__main__':
    import datetime
    migrate_data()
