"""
Appointment Routes for Hospital Management System
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required, current_user
from sqlalchemy import func

appointment_bp = Blueprint('appointment', __name__)


@appointment_bp.route('/appointments')
@login_required
def list():
    """List all appointments"""
    return render_template('appointments_list.html')


@appointment_bp.route('/appointments/add', methods=['GET', 'POST'])
@login_required
def add():
    """Add new appointment"""
    return render_template('appointment_add.html')


@appointment_bp.route('/appointments/<int:appointment_id>')
@login_required
def view(appointment_id):
    """View appointment details"""
    return render_template('appointment_view.html')


@appointment_bp.route('/appointments/<int:appointment_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(appointment_id):
    """Edit appointment"""
    return render_template('appointment_edit.html')


@appointment_bp.route('/appointments/<int:appointment_id>/cancel', methods=['POST'])
@login_required
def cancel(appointment_id):
    """Cancel appointment"""
    flash('Appointment cancelled successfully', 'success')
    return redirect(url_for('appointment.list'))


@appointment_bp.route('/appointments/<int:appointment_id>/complete', methods=['POST'])
@login_required
def complete(appointment_id):
    """Complete appointment"""
    flash('Appointment completed successfully', 'success')
    return redirect(url_for('appointment.list'))
