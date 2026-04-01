"""
Patient Routes for Hospital Management System
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required, current_user
from sqlalchemy import func

patient_bp = Blueprint('patient', __name__)


@patient_bp.route('/patients')
@login_required
def list():
    """List all patients"""
    return render_template('patients_list.html')


@patient_bp.route('/patients/add', methods=['GET', 'POST'])
@login_required
def add():
    """Add new patient"""
    return render_template('patient_add.html')


@patient_bp.route('/patients/<int:patient_id>')
@login_required
def view(patient_id):
    """View patient details"""
    return render_template('patient_view.html')


@patient_bp.route('/patients/<int:patient_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(patient_id):
    """Edit patient"""
    return render_template('patient_edit.html')


@patient_bp.route('/patients/<int:patient_id>/delete', methods=['POST'])
@login_required
def delete(patient_id):
    """Delete patient"""
    flash('Patient deleted successfully', 'success')
    return redirect(url_for('patient.list'))
