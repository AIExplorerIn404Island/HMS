"""
Dashboard Routes for Hospital Management System
Main dashboard and overview pages
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required, current_user
from sqlalchemy import func
from datetime import datetime, timedelta

dashboard_bp = Blueprint('dashboard', __name__)


@dashboard_bp.route('/dashboard')
@login_required
def index():
    """Main dashboard overview"""
    # Get statistics
    stats = {}
    
    # Total patients
    stats['total_patients'] = current_app.db.session.query(func.count(current_app.models.Patient.id)).scalar()
    
    # Total doctors
    stats['total_doctors'] = current_app.db.session.query(func.count(current_app.models.Doctor.id)).scalar()
    
    # Total appointments
    stats['total_appointments'] = current_app.db.session.query(func.count(current_app.models.Appointment.id)).scalar()
    
    # Total revenue
    stats['total_revenue'] = current_app.db.session.query(
        func.sum(current_app.models.Billing.total_amount)
    ).scalar() or 0
    
    # Recent patients
    recent_patients = current_app.db.session.query(current_app.models.Patient).order_by(
        current_app.models.Patient.created_at.desc()
    ).limit(5).all()
    
    # Recent appointments
    recent_appointments = current_app.db.session.query(current_app.models.Appointment).join(
        current_app.models.Patient
    ).order_by(
        current_app.models.Appointment.appointment_date.desc()
    ).limit(5).all()
    
    return render_template('dashboard_content.html', stats=stats, recent_patients=recent_patients, recent_appointments=recent_appointments)


@dashboard_bp.route('/dashboard/statistics')
@login_required
def statistics():
    """Detailed statistics page"""
    # This would show more detailed analytics
    return redirect(url_for('dashboard.index'))


@dashboard_bp.route('/dashboard/reports')
@login_required
def reports():
    """Reports page"""
    return render_template('reports.html')
