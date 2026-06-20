from datetime import datetime
from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user

from extensions import db
from models import User, TestType, TestRequest, Consultation, Billing, Notification, PatientProblem, Prescription, LabRequestFromDoctor
from _notification_helpers import create_notification, check_test_availability
from decorators import doctor_required

blueprint = Blueprint('doctor', __name__, url_prefix='/doctor')


@blueprint.route('', methods=['GET', 'POST'])
@login_required
def dashboard():
    if current_user.role != 'Doctor':
        return redirect(url_for('core.dashboard_redirect'))

    searched_patient = None
    patient_history = []

    if 'search_query' in request.args:
        query = request.args.get('search_query').strip()
        if query.isdigit():
            searched_patient = User.query.filter_by(id=int(query), role='Patient').first()
        else:
            searched_patient = User.query.filter_by(username=query, role='Patient').first()
        if searched_patient:
            patient_history = TestRequest.query.filter_by(patient_id=searched_patient.id, status='Completed').order_by(TestRequest.report_date.desc()).all()

    if request.method == 'POST':
        patient_id = request.form.get('patient_id')
        diagnosis = request.form.get('diagnosis')
        notes = request.form.get('treatment_notes')
        test_type_ids = request.form.getlist('test_type_ids')

        if patient_id and diagnosis:
            cons = Consultation(doctor_id=current_user.id, patient_id=patient_id, diagnosis=diagnosis, treatment_notes=notes)
            db.session.add(cons)
            db.session.flush()

            total_cost = 0
            unavailable_tests = []

            if test_type_ids:
                for test_type_id in test_type_ids:
                    available, msg = check_test_availability(test_type_id)
                    if not available:
                        unavailable_tests.append(msg)
                        continue

                    test_type = TestType.query.get(test_type_id)
                    new_req = TestRequest(
                        patient_id=patient_id,
                        doctor_id=current_user.id,
                        test_type_id=test_type_id,
                        consultation_id=cons.id,
                        status='Pending'
                    )
                    db.session.add(new_req)
                    db.session.flush()

                    bill = Billing(test_request_id=new_req.id, amount=test_type.cost)
                    db.session.add(bill)
                    total_cost += test_type.cost

                    create_notification(patient_id, f"Dr. {current_user.username} prescribed a {test_type.name}. Cost: ${test_type.cost}")

            db.session.commit()

            if unavailable_tests:
                flash(f"Some tests unavailable: {', '.join(unavailable_tests)}", 'warning')
            if total_cost > 0:
                flash(f'Consultation Recorded. Total test cost: ${total_cost}', 'success')
            else:
                flash('Consultation Recorded', 'success')
            return redirect(url_for('doctor.dashboard'))

    test_types = TestType.query.all()
    recent_requests = TestRequest.query.filter_by(doctor_id=current_user.id).order_by(TestRequest.request_date.desc()).limit(10).all()

    pending_problems = PatientProblem.query.filter_by(doctor_id=current_user.id, status='Pending').order_by(PatientProblem.created_at.desc()).all()
    reviewed_problems = PatientProblem.query.filter_by(doctor_id=current_user.id, status='Reviewed').order_by(PatientProblem.created_at.desc()).all()

    selected_problem = None
    respond_to_id = request.args.get('respond_to')
    if respond_to_id:
        selected_problem = PatientProblem.query.get(int(respond_to_id))

    request_lab_for = request.args.get('request_lab_for')
    selected_lab_problem = None
    if request_lab_for:
        selected_lab_problem = PatientProblem.query.get(int(request_lab_for))

    return render_template('doctor_dashboard.html',
                           searched_patient=searched_patient,
                           test_types=test_types,
                           recent_requests=recent_requests,
                           patient_history=patient_history,
                           pending_problems=pending_problems,
                           reviewed_problems=reviewed_problems,
                           selected_problem=selected_problem,
                           selected_lab_problem=selected_lab_problem)


@blueprint.route('/respond_problem/<int:problem_id>', methods=['POST'])
@login_required
def respond_problem(problem_id):
    if current_user.role != 'Doctor':
        return redirect(url_for('core.dashboard_redirect'))
    problem = PatientProblem.query.get_or_404(problem_id)
    diagnosis = request.form.get('diagnosis')
    medicines = request.form.get('medicines')
    notes = request.form.get('notes')
    if not diagnosis:
        flash('Please enter a diagnosis.', 'warning')
        return redirect(url_for('doctor.dashboard'))
    prescription = Prescription(
        problem_id=problem.id,
        doctor_id=current_user.id,
        patient_id=problem.patient_id,
        diagnosis=diagnosis,
        medicines=medicines,
        notes=notes
    )
    db.session.add(prescription)
    problem.status = 'Reviewed'
    create_notification(problem.patient_id, f"Dr. {current_user.username} has responded to your health concern. Diagnosis: {diagnosis}")
    db.session.commit()
    flash('Your response has been sent to the patient.', 'success')
    return redirect(url_for('doctor.dashboard'))


@blueprint.route('/request_lab_test/<int:problem_id>', methods=['POST'])
@login_required
def request_lab_test(problem_id):
    if current_user.role != 'Doctor':
        return redirect(url_for('core.dashboard_redirect'))
    problem = PatientProblem.query.get_or_404(problem_id)
    test_description = request.form.get('test_description')
    if not test_description:
        flash('Please describe the required tests.', 'warning')
        return redirect(url_for('doctor.dashboard'))
    lab_req = LabRequestFromDoctor(
        problem_id=problem.id,
        doctor_id=current_user.id,
        patient_id=problem.patient_id,
        test_description=test_description
    )
    db.session.add(lab_req)
    lab_techs = User.query.filter_by(role='LabTech').all()
    for lt in lab_techs:
        create_notification(lt.id, f"Dr. {current_user.username} requests lab tests for {problem.patient.username}: {test_description}")
    create_notification(problem.patient_id, f"Dr. {current_user.username} has requested lab tests for you. The laboratory will contact you soon.")
    db.session.commit()
    flash('Lab test request sent to laboratory. They will contact the patient.', 'success')
    return redirect(url_for('doctor.dashboard'))
