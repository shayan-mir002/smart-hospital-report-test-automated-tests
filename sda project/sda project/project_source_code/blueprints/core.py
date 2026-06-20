import io
from datetime import datetime
from flask import Blueprint, render_template, redirect, url_for, flash, request, send_file
from flask_login import login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash

from extensions import db
from models import User, Notification, TestRequest
from _notification_helpers import create_notification

blueprint = Blueprint('core', __name__)


@blueprint.route('/')
def index():
    return render_template('index.html')


@blueprint.route('/dashboard')
@login_required
def dashboard_redirect():
    if current_user.role == 'Admin':
        return redirect(url_for('admin.dashboard'))
    elif current_user.role == 'Doctor':
        return redirect(url_for('doctor.dashboard'))
    elif current_user.role == 'LabTech':
        return redirect(url_for('lab.dashboard'))
    elif current_user.role == 'Patient':
        return redirect(url_for('patient.dashboard'))
    return redirect(url_for('core.index'))


@blueprint.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            flash('Login Successful!', 'success')
            return redirect(url_for('core.dashboard_redirect'))
        else:
            flash('Invalid username or password', 'danger')
    return render_template('login.html')


@blueprint.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        age = request.form.get('age')
        gender = request.form.get('gender')

        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'warning')
        else:
            new_user = User(username=username, password=generate_password_hash(password), role='Patient', age=age, gender=gender)
            db.session.add(new_user)
            db.session.commit()
            flash('Registration Successful! Please login.', 'success')
            return redirect(url_for('core.login'))

    return render_template('register.html')


@blueprint.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('core.index'))


@blueprint.route('/notifications')
@login_required
def notifications():
    notifs = Notification.query.filter_by(user_id=current_user.id).order_by(Notification.created_at.desc()).all()
    for n in notifs:
        n.is_read = True
    db.session.commit()
    return render_template('notifications.html', notifications=notifs)


@blueprint.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    if request.method == 'POST':
        if 'password' in request.form and request.form['password']:
            current_user.password = generate_password_hash(request.form['password'])
        if 'age' in request.form:
            current_user.age = request.form['age']
        if 'gender' in request.form:
            current_user.gender = request.form['gender']
        db.session.commit()
        flash('Profile Updated', 'success')
    return render_template('profile.html')


@blueprint.route('/report/<int:request_id>')
@login_required
def view_report(request_id):
    req = TestRequest.query.get_or_404(request_id)
    if current_user.role != 'Admin' and current_user.id not in [req.patient_id, req.doctor_id]:
        return redirect(url_for('core.dashboard_redirect'))
    return render_template('report.html', req=req)


@blueprint.route('/report/<int:request_id>/pdf')
@login_required
def download_pdf(request_id):
    req = TestRequest.query.get_or_404(request_id)

    if current_user.role != 'Admin' and current_user.id not in [req.patient_id, req.doctor_id]:
        flash('Unauthorized access to report.', 'danger')
        return redirect(url_for('core.dashboard_redirect'))

    if req.status != 'Completed':
        flash('Report is not yet ready for download.', 'warning')
        return redirect(url_for('core.dashboard_redirect'))

    try:
        from xhtml2pdf import pisa
        html = render_template('report_pdf.html', req=req)
        pdf_stream = io.BytesIO()

        pisa_status = pisa.CreatePDF(
            io.BytesIO(html.encode("utf-8")),
            dest=pdf_stream
        )

        if pisa_status.err:
            flash('Error generating PDF report.', 'danger')
            return redirect(url_for('core.view_report', request_id=request_id))

        pdf_stream.seek(0)

        return send_file(
            pdf_stream,
            mimetype='application/pdf',
            as_attachment=True,
            download_name=f'Medical_Report_{req.id}_{req.test_type.name.replace(" ", "_")}.pdf'
        )
    except ImportError:
        flash('PDF generation library not available.', 'danger')
        return redirect(url_for('core.view_report', request_id=request_id))
