from datetime import datetime
from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user

from extensions import db
from models import User, TestRequest, PatientProblem, Prescription, LabRequestFromDoctor
from _notification_helpers import create_notification

blueprint = Blueprint('patient', __name__, url_prefix='/patient')


@blueprint.route('')
@login_required
def dashboard():
    if current_user.role != 'Patient':
        return redirect(url_for('core.dashboard_redirect'))
    my_requests = TestRequest.query.filter_by(patient_id=current_user.id).order_by(TestRequest.id.desc()).all()
    my_problems = PatientProblem.query.filter_by(patient_id=current_user.id).order_by(PatientProblem.created_at.desc()).all()
    my_prescriptions = Prescription.query.filter_by(patient_id=current_user.id).order_by(Prescription.created_at.desc()).all()
    my_lab_requests = LabRequestFromDoctor.query.filter_by(patient_id=current_user.id).order_by(LabRequestFromDoctor.created_at.desc()).all()
    doctors = User.query.filter_by(role='Doctor').all()
    return render_template('patient_dashboard.html',
                           my_requests=my_requests,
                           my_problems=my_problems,
                           my_prescriptions=my_prescriptions,
                           my_lab_requests=my_lab_requests,
                           doctors=doctors)


@blueprint.route('/pay/<int:request_id>', methods=['POST'])
@login_required
def pay_request(request_id):
    req = TestRequest.query.get_or_404(request_id)
    if req.patient_id != current_user.id:
        return redirect(url_for('core.dashboard_redirect'))

    if req.billing and req.billing.payment_status == 'Pending':
        payment_method = request.form.get('payment_method')
        if not payment_method:
            flash('Please select a payment method.', 'warning')
            return redirect(url_for('patient.dashboard'))

        req.billing.payment_status = 'Paid'
        req.billing.payment_method = payment_method
        req.billing.transaction_date = datetime.utcnow()
        req.status = 'Paid'

        create_notification(req.patient_id, f"Payment of ${req.billing.amount} for {req.test_type.name} successful via {payment_method}.")
        db.session.commit()
        flash(f'Payment Successful via {payment_method}!', 'success')

    return redirect(url_for('patient.dashboard'))


@blueprint.route('/request_update/<int:request_id>', methods=['POST'])
@login_required
def request_update(request_id):
    req = TestRequest.query.get_or_404(request_id)

    if req.patient_id != current_user.id:
        flash('Unauthorized action.', 'danger')
        return redirect(url_for('core.dashboard_redirect'))

    if req.status not in ['Processing', 'Paid']:
        flash('Updates can only be requested for tests in progress.', 'warning')
        return redirect(url_for('patient.dashboard'))

    if not req.lab_tech_id:
        flash('This test has not been assigned to a lab technician yet.', 'info')
        return redirect(url_for('patient.dashboard'))

    message = f"Patient {current_user.username} is requesting an update for {req.test_type.name} (ID: {req.id})"
    create_notification(req.lab_tech_id, message)

    flash('Update request sent to the assigned Lab Technician.', 'success')
    return redirect(url_for('patient.dashboard'))


@blueprint.route('/submit_problem', methods=['POST'])
@login_required
def submit_problem():
    if current_user.role != 'Patient':
        return redirect(url_for('core.dashboard_redirect'))
    symptoms = request.form.get('symptoms')
    doctor_id = request.form.get('doctor_id')
    if not symptoms or not doctor_id:
        flash('Please describe your problem and select a doctor.', 'warning')
        return redirect(url_for('patient.dashboard'))
    problem = PatientProblem(patient_id=current_user.id, doctor_id=doctor_id, symptoms=symptoms)
    db.session.add(problem)
    doctor = User.query.get(doctor_id)
    create_notification(doctor_id, f"Patient {current_user.username} submitted a health concern: {symptoms[:150]}...")
    db.session.commit()
    flash('Your health concern has been sent to the doctor. You will receive a response soon.', 'success')
    return redirect(url_for('patient.dashboard'))
