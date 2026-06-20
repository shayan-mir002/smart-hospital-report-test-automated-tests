"""
Role-based access control decorators for SHRTMS
"""
from functools import wraps
from flask import redirect, url_for, flash
from flask_login import current_user


def role_required(*roles):
    """
    Decorator to restrict access to users with specific roles.
    Usage: @role_required('LabTech', 'Admin')
    """
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                flash('Please login to access this page.', 'warning')
                return redirect(url_for('core.login'))
            
            if current_user.role not in roles:
                flash('You do not have permission to access this page.', 'danger')
                return redirect(url_for('core.dashboard_redirect'))
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator


def lab_tech_required(f):
    """
    Decorator to restrict access to Lab Technicians only.
    Usage: @lab_tech_required
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('Please login to access this page.', 'warning')
            return redirect(url_for('core.login'))
        
        if current_user.role != 'LabTech':
            flash('Access denied. Lab Technician role required.', 'danger')
            return redirect(url_for('core.dashboard_redirect'))
        
        return f(*args, **kwargs)
    return decorated_function


def admin_required(f):
    """
    Decorator to restrict access to Admins only.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('Please login to access this page.', 'warning')
            return redirect(url_for('core.login'))
        
        if current_user.role != 'Admin':
            flash('Access denied. Admin role required.', 'danger')
            return redirect(url_for('core.dashboard_redirect'))
        
        return f(*args, **kwargs)
    return decorated_function


def doctor_required(f):
    """
    Decorator to restrict access to Doctors only.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('Please login to access this page.', 'warning')
            return redirect(url_for('core.login'))
        
        if current_user.role != 'Doctor':
            flash('Access denied. Doctor role required.', 'danger')
            return redirect(url_for('core.dashboard_redirect'))
        
        return f(*args, **kwargs)
    return decorated_function
