from datetime import datetime
from flask import current_app
from flask_mail import Message

from extensions import db, mail
from models import Notification, TestType


def create_notification(user_id, message):
    notif = Notification(user_id=user_id, message=message)
    db.session.add(notif)


def send_email_notification(recipient_email, subject, body):
    try:
        if current_app.config.get('MAIL_USERNAME'):
            msg = Message(subject=subject, recipients=[recipient_email], body=body)
            mail.send(msg)
            return True
    except Exception as e:
        print(f"Email sending failed: {e}")
    return False


def check_test_availability(test_type_id):
    test_type = TestType.query.get(test_type_id)
    if not test_type:
        return False, "Test type not found"
    if not test_type.available:
        return False, f"{test_type.name} is currently unavailable"
    return True, "Available"
