"""
Lab Assistant Blueprint - Routes for Lab Technician Module
Smart Hospital Report Test Management System (SHRTMS)
"""
from datetime import datetime, date, timedelta
from flask import render_template, redirect, url_for, flash, request, jsonify, make_response
from flask_login import login_required, current_user

from flask import Blueprint
from decorators import lab_tech_required

blueprint = Blueprint('lab', __name__, url_prefix='/lab')


# ============================================
# LAB ASSISTANT DASHBOARD
# ============================================

@blueprint.route('/')
@blueprint.route('/dashboard')
@login_required
@lab_tech_required
def dashboard():
    """
    Lab Assistant Dashboard - Main landing page with statistics
    """
    from models import TestRequest, Notification, Laboratory
    from extensions import db
    from _notification_helpers import create_notification
    
    # Get statistics
    pending_count = TestRequest.query.filter_by(status='Paid').count()
    processing_count = TestRequest.query.filter_by(status='Processing', lab_tech_id=current_user.id).count()
    
    # Completed today
    today = date.today()
    completed_today = TestRequest.query.filter(
        TestRequest.status == 'Completed',
        TestRequest.lab_tech_id == current_user.id,
        TestRequest.report_date >= datetime(today.year, today.month, today.day)
    ).count()
    
    # Total completed by this lab tech
    total_completed = TestRequest.query.filter_by(
        status='Completed', 
        lab_tech_id=current_user.id
    ).count()
    
    # Unread notifications
    unread_notifications = Notification.query.filter_by(
        user_id=current_user.id, 
        is_read=False
    ).count()
    
    # Recent pending tests (top 5)
    pending_tests = TestRequest.query.filter_by(status='Paid').order_by(
        TestRequest.request_date.desc()
    ).limit(5).all()
    
    # Processing tests
    processing_tests = TestRequest.query.filter_by(
        status='Processing', 
        lab_tech_id=current_user.id
    ).order_by(TestRequest.request_date.desc()).all()
    
    # Laboratories for assignment
    laboratories = Laboratory.query.all()
    
    # Recent completed tests (for activity feed)
    recent_completed = TestRequest.query.filter_by(
        status='Completed',
        lab_tech_id=current_user.id
    ).order_by(TestRequest.report_date.desc()).limit(5).all()
    
    stats = {
        'pending_count': pending_count,
        'processing_count': processing_count,
        'completed_today': completed_today,
        'total_completed': total_completed,
        'unread_notifications': unread_notifications
    }
    
    return render_template('lab/dashboard.html',
                          stats=stats,
                          pending_tests=pending_tests,
                          processing_tests=processing_tests,
                          laboratories=laboratories,
                          recent_completed=recent_completed)


# ============================================
# PENDING TESTS (PAID)
# ============================================

@blueprint.route('/pending')
@login_required
@lab_tech_required
def pending_tests():
    """
    View all paid test requests awaiting processing
    """
    from models import TestRequest, Laboratory, TestType
    
    # Get filter parameters
    test_type_filter = request.args.get('test_type', '')
    date_from = request.args.get('date_from', '')
    date_to = request.args.get('date_to', '')
    
    # Base query - only paid tests
    query = TestRequest.query.filter_by(status='Paid')
    
    # Apply filters
    if test_type_filter:
        query = query.filter_by(test_type_id=int(test_type_filter))
    
    if date_from:
        try:
            from_date = datetime.strptime(date_from, '%Y-%m-%d')
            query = query.filter(TestRequest.request_date >= from_date)
        except ValueError:
            pass
    
    if date_to:
        try:
            to_date = datetime.strptime(date_to, '%Y-%m-%d')
            to_date = to_date + timedelta(days=1)  # Include the end date
            query = query.filter(TestRequest.request_date < to_date)
        except ValueError:
            pass
    
    # Order by request date (oldest first for FIFO processing)
    pending_tests = query.order_by(TestRequest.request_date.asc()).all()
    
    # Get laboratories and test types for filters
    laboratories = Laboratory.query.all()
    test_types = TestType.query.filter_by(available=True).all()
    
    return render_template('lab/pending_tests.html',
                          pending_tests=pending_tests,
                          laboratories=laboratories,
                          test_types=test_types,
                          filters={
                              'test_type': test_type_filter,
                              'date_from': date_from,
                              'date_to': date_to
                          })


# ============================================
# ASSIGN TEST TO LABORATORY
# ============================================

@blueprint.route('/assign/<int:request_id>', methods=['POST'])
@login_required
@lab_tech_required
def assign_test(request_id):
    """
    Assign a paid test to a laboratory unit
    """
    from models import TestRequest, Laboratory
    from extensions import db
    from _notification_helpers import create_notification
    
    test_request = TestRequest.query.get_or_404(request_id)
    
    # Verify test is in Paid status
    if test_request.status != 'Paid':
        flash('This test cannot be assigned. Current status: ' + test_request.status, 'warning')
        return redirect(url_for('lab.pending_tests'))
    
    laboratory_id = request.form.get('laboratory_id')
    
    if not laboratory_id:
        flash('Please select a laboratory.', 'warning')
        return redirect(url_for('lab.pending_tests'))
    
    # Get laboratory and check capacity
    laboratory = Laboratory.query.get(laboratory_id)
    
    if not laboratory:
        flash('Laboratory not found.', 'danger')
        return redirect(url_for('lab.pending_tests'))
    
    if laboratory.current_load >= laboratory.capacity:
        flash(f'{laboratory.name} is at full capacity. Please select another laboratory.', 'warning')
        return redirect(url_for('lab.pending_tests'))
    
    # Assign test to laboratory and lab technician
    test_request.laboratory_id = laboratory_id
    test_request.lab_tech_id = current_user.id
    test_request.status = 'Processing'
    
    # Update laboratory load
    laboratory.current_load += 1
    
    # Create notification for patient
    create_notification(
        test_request.patient_id,
        f"Your {test_request.test_type.name} test has been assigned to {laboratory.name}. Processing will begin shortly."
    )
    
    db.session.commit()
    
    flash(f'Test successfully assigned to {laboratory.name}. Ready for processing.', 'success')
    return redirect(url_for('lab.dashboard'))


# ============================================
# PROCESSING TESTS
# ============================================

@blueprint.route('/processing')
@login_required
@lab_tech_required
def processing_tests():
    """
    View tests currently being processed by this lab technician
    """
    from models import TestRequest
    
    processing_tests = TestRequest.query.filter_by(
        status='Processing',
        lab_tech_id=current_user.id
    ).order_by(TestRequest.request_date.asc()).all()
    
    return render_template('lab/processing_tests.html',
                          processing_tests=processing_tests)


# ============================================
# ENTER TEST RESULTS
# ============================================

@blueprint.route('/result/<int:request_id>', methods=['GET', 'POST'])
@login_required
@lab_tech_required
def enter_result(request_id):
    """
    Enter test results for a processing test
    """
    from models import TestRequest, Laboratory
    from extensions import db
    from _notification_helpers import create_notification
    
    test_request = TestRequest.query.get_or_404(request_id)
    
    # Verify ownership and status
    if test_request.lab_tech_id != current_user.id:
        flash('You can only enter results for tests assigned to you.', 'warning')
        return redirect(url_for('lab.processing_tests'))
    
    if test_request.status != 'Processing':
        flash('Results can only be entered for tests in Processing status.', 'warning')
        return redirect(url_for('lab.processing_tests'))
    
    if request.method == 'POST':
        result = request.form.get('result', '').strip()
        remarks = request.form.get('remarks', '').strip()
        
        if not result:
            flash('Test results are required.', 'warning')
            return render_template('lab/result_entry.html', test_request=test_request)
        
        # Save results
        test_request.result = result
        test_request.remarks = remarks
        test_request.status = 'Completed'
        test_request.report_date = datetime.utcnow()
        
        # Decrease laboratory load
        if test_request.laboratory:
            test_request.laboratory.current_load = max(0, test_request.laboratory.current_load - 1)
        
        # Create notifications
        create_notification(
            test_request.patient_id,
            f"Your {test_request.test_type.name} test report is ready! View it in your dashboard."
        )
        
        create_notification(
            test_request.doctor_id,
            f"Test report ready for patient {test_request.patient.username}: {test_request.test_type.name}"
        )
        
        db.session.commit()
        
        flash('Test completed successfully! Report has been generated.', 'success')
        return redirect(url_for('lab.dashboard'))
    
    # Get laboratories for display
    laboratories = Laboratory.query.all()
    
    return render_template('lab/result_entry.html',
                          test_request=test_request,
                          laboratories=laboratories)


# ============================================
# COMPLETE TEST (Quick Complete from Dashboard)
# ============================================

@blueprint.route('/complete/<int:request_id>', methods=['POST'])
@login_required
@lab_tech_required
def complete_test(request_id):
    """
    Quick complete a test from dashboard modal
    """
    from models import TestRequest
    from extensions import db
    from _notification_helpers import create_notification
    
    test_request = TestRequest.query.get_or_404(request_id)
    
    # Verify ownership
    if test_request.lab_tech_id != current_user.id:
        flash('You can only complete tests assigned to you.', 'warning')
        return redirect(url_for('lab.dashboard'))
    
    if test_request.status != 'Processing':
        flash('Only tests in Processing status can be completed.', 'warning')
        return redirect(url_for('lab.dashboard'))
    
    result = request.form.get('result', '').strip()
    remarks = request.form.get('remarks', '').strip()
    
    if not result:
        flash('Test results are required.', 'warning')
        return redirect(url_for('lab.dashboard'))
    
    # Update laboratory override if provided
    laboratory_id = request.form.get('laboratory_id')
    if laboratory_id:
        test_request.laboratory_id = int(laboratory_id)
    
    # Save results
    test_request.result = result
    test_request.remarks = remarks
    test_request.status = 'Completed'
    test_request.report_date = datetime.utcnow()
    
    # Decrease laboratory load
    if test_request.laboratory:
        test_request.laboratory.current_load = max(0, test_request.laboratory.current_load - 1)
    
    # Create notifications
    create_notification(
        test_request.patient_id,
        f"Your {test_request.test_type.name} test report is ready! View it in your dashboard."
    )
    
    create_notification(
        test_request.doctor_id,
        f"Test report ready for patient {test_request.patient.username}: {test_request.test_type.name}"
    )
    
    db.session.commit()
    
    flash('Test completed successfully! Notifications sent to patient and doctor.', 'success')
    return redirect(url_for('lab.dashboard'))


# ============================================
# TEST HISTORY
# ============================================

@blueprint.route('/history')
@login_required
@lab_tech_required
def test_history():
    """
    View completed tests history with filters
    """
    from models import TestRequest, TestType
    
    # Get filter parameters
    test_type_filter = request.args.get('test_type', '')
    date_from = request.args.get('date_from', '')
    date_to = request.args.get('date_to', '')
    status_filter = request.args.get('status', '')  # 'Completed' or 'all'
    
    # Base query - tests processed by this lab tech
    query = TestRequest.query.filter_by(lab_tech_id=current_user.id)
    
    # Status filter
    if status_filter == 'Completed':
        query = query.filter_by(status='Completed')
    elif status_filter == 'Processing':
        query = query.filter_by(status='Processing')
    else:
        # Default: show completed tests
        query = query.filter(TestRequest.status.in_(['Completed', 'Processing']))
    
    # Test type filter
    if test_type_filter:
        query = query.filter_by(test_type_id=int(test_type_filter))
    
    # Date filters
    if date_from:
        try:
            from_date = datetime.strptime(date_from, '%Y-%m-%d')
            query = query.filter(TestRequest.report_date >= from_date)
        except ValueError:
            pass
    
    if date_to:
        try:
            to_date = datetime.strptime(date_to, '%Y-%m-%d')
            to_date = to_date + timedelta(days=1)
            query = query.filter(TestRequest.report_date < to_date)
        except ValueError:
            pass
    
    # Order by most recent
    tests = query.order_by(TestRequest.report_date.desc()).all()
    
    # Get test types for filter dropdown
    test_types = TestType.query.filter_by(available=True).all()
    
    return render_template('lab/test_history.html',
                          tests=tests,
                          test_types=test_types,
                          filters={
                              'test_type': test_type_filter,
                              'date_from': date_from,
                              'date_to': date_to,
                              'status': status_filter
                          })


# ============================================
# VIEW REPORT
# ============================================

@blueprint.route('/report/<int:request_id>')
@login_required
@lab_tech_required
def view_report(request_id):
    """
    View a completed test report
    """
    from models import TestRequest
    
    test_request = TestRequest.query.get_or_404(request_id)
    
    # Lab tech can view reports for tests they processed
    if test_request.lab_tech_id != current_user.id:
        flash('You can only view reports for tests you processed.', 'warning')
        return redirect(url_for('lab.test_history'))
    
    if test_request.status != 'Completed':
        flash('Report is only available for completed tests.', 'warning')
        return redirect(url_for('lab.test_history'))
    
    return render_template('lab/report_view.html', test_request=test_request)


# ============================================
# DOWNLOAD PDF REPORT
# ============================================

@blueprint.route('/report/<int:request_id>/pdf')
@login_required
@lab_tech_required
def download_report_pdf(request_id):
    """
    Download test report as PDF
    """
    from models import TestRequest
    
    test_request = TestRequest.query.get_or_404(request_id)
    
    if test_request.status != 'Completed':
        flash('PDF is only available for completed tests.', 'warning')
        return redirect(url_for('lab.test_history'))
    
    # Generate print-friendly HTML
    html = render_template('lab/report_pdf.html', test_request=test_request)
    
    response = make_response(html)
    response.headers['Content-Type'] = 'text/html'
    response.headers['Content-Disposition'] = f'inline; filename=test_report_{request_id}.html'
    
    return response


# ============================================
# API ENDPOINTS FOR AJAX
# ============================================

@blueprint.route('/api/statistics')
@login_required
@lab_tech_required
def api_statistics():
    """
    Get real-time statistics for dashboard
    """
    from models import TestRequest, Notification
    
    today = date.today()
    
    stats = {
        'pending_count': TestRequest.query.filter_by(status='Paid').count(),
        'processing_count': TestRequest.query.filter_by(
            status='Processing', 
            lab_tech_id=current_user.id
        ).count(),
        'completed_today': TestRequest.query.filter(
            TestRequest.status == 'Completed',
            TestRequest.lab_tech_id == current_user.id,
            TestRequest.report_date >= datetime(today.year, today.month, today.day)
        ).count(),
        'unread_notifications': Notification.query.filter_by(
            user_id=current_user.id, 
            is_read=False
        ).count()
    }
    
    return jsonify(stats)


@blueprint.route('/api/lab-capacity')
@login_required
@lab_tech_required
def api_lab_capacity():
    """
    Get laboratory capacity information
    """
    from models import Laboratory
    
    laboratories = Laboratory.query.all()
    
    lab_data = [{
        'id': lab.id,
        'name': lab.name,
        'location': lab.location,
        'capacity': lab.capacity,
        'current_load': lab.current_load,
        'available': lab.current_load < lab.capacity,
        'utilization': round((lab.current_load / lab.capacity) * 100, 1) if lab.capacity > 0 else 0
    } for lab in laboratories]
    
    return jsonify(lab_data)


# ============================================
# DOCTOR LAB REQUESTS
# ============================================

@blueprint.route('/doctor_requests')
@login_required
@lab_tech_required
def doctor_requests():
    """
    View lab test requests sent by doctors
    """
    from models import LabRequestFromDoctor, PatientProblem
    from extensions import db
    from _notification_helpers import create_notification

    requests = LabRequestFromDoctor.query.order_by(LabRequestFromDoctor.created_at.desc()).all()

    return render_template('lab/lab_requests.html', requests=requests)


@blueprint.route('/contact_patient/<int:request_id>', methods=['POST'])
@login_required
@lab_tech_required
def contact_patient(request_id):
    """
    Mark that lab has contacted the patient about required tests
    """
    from models import LabRequestFromDoctor
    from extensions import db
    from _notification_helpers import create_notification

    lab_req = LabRequestFromDoctor.query.get_or_404(request_id)
    lab_req.status = 'Contacted'

    message = request.form.get('message', 'Please visit the laboratory for the required tests.')
    create_notification(
        lab_req.patient_id,
        f"🔬 Laboratory Request: {lab_req.test_description}. {message}"
    )

    db.session.commit()
    flash(f'Patient {lab_req.patient.username} has been notified about the required lab tests.', 'success')
    return redirect(url_for('lab.doctor_requests'))
