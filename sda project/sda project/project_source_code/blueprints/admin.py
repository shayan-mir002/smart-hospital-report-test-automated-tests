from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user

from extensions import db
from models import User, TestRequest, TestType, Laboratory

blueprint = Blueprint('admin', __name__, url_prefix='/admin')


@blueprint.route('/', methods=['GET', 'POST'])
@login_required
def dashboard():
    if current_user.role != 'Admin':
        return redirect(url_for('core.index'))

    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        role = request.form.get('role')
        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'warning')
        else:
            from werkzeug.security import generate_password_hash
            new_user = User(username=username, password=generate_password_hash(password), role=role)
            db.session.add(new_user)
            db.session.commit()
            flash(f'User {username} ({role}) created successfully', 'success')

    stats = {
        'total_users': User.query.count(),
        'total_tests': TestRequest.query.count(),
        'completed_tests': TestRequest.query.filter_by(status='Completed').count()
    }
    all_users = User.query.all()
    return render_template('admin_dashboard.html', stats=stats, all_users=all_users)


@blueprint.route('/delete_user/<int:user_id>')
@login_required
def delete_user(user_id):
    if current_user.role != 'Admin':
        return redirect(url_for('core.index'))
    user = User.query.get_or_404(user_id)
    if user.id != current_user.id:
        db.session.delete(user)
        db.session.commit()
        flash(f'User {user.username} deleted.', 'warning')
    else:
        flash('Cannot delete yourself.', 'danger')
    return redirect(url_for('admin.dashboard'))


@blueprint.route('/laboratories', methods=['GET', 'POST'])
@login_required
def manage_laboratories():
    if current_user.role != 'Admin':
        return redirect(url_for('core.index'))

    if request.method == 'POST':
        name = request.form.get('name')
        location = request.form.get('location')
        capacity = request.form.get('capacity', 50)
        new_lab = Laboratory(name=name, location=location, capacity=int(capacity))
        db.session.add(new_lab)
        db.session.commit()
        flash(f'Laboratory {name} created successfully', 'success')
        return redirect(url_for('admin.manage_laboratories'))

    laboratories = Laboratory.query.all()
    return render_template('admin_laboratories.html', laboratories=laboratories)


@blueprint.route('/test_types', methods=['GET', 'POST'])
@login_required
def manage_test_types():
    if current_user.role != 'Admin':
        return redirect(url_for('core.index'))

    if request.method == 'POST':
        action = request.form.get('action')

        if action == 'add':
            name = request.form.get('name')
            cost = request.form.get('cost')
            new_test = TestType(name=name, cost=float(cost), available=True)
            db.session.add(new_test)
            flash(f'Test type {name} added', 'success')

        elif action == 'toggle':
            test_id = request.form.get('test_id')
            test = TestType.query.get(test_id)
            if test:
                test.available = not test.available
                status = "enabled" if test.available else "disabled"
                flash(f'{test.name} {status}', 'info')

        db.session.commit()
        return redirect(url_for('admin.manage_test_types'))

    test_types = TestType.query.all()
    return render_template('admin_test_types.html', test_types=test_types)
