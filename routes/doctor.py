"""
Doctor Routes for Hospital Management System
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required, current_user
from sqlalchemy import func

doctor_bp = Blueprint('doctor', __name__)


@doctor_bp.route('/doctors')
@login_required
def list():
    """List all doctors"""
    return render_template('doctors_list.html')


@doctor_bp.route('/doctors/add', methods=['GET', 'POST'])
@login_required
def add():
    """Add new doctor"""
    return render_template('doctor_add.html')


@doctor_bp.route('/doctors/<int:doctor_id>')
@login_required
def view(doctor_id):
    """View doctor details"""
    return render_template('doctor_view.html')


@doctor_bp.route('/doctors/<int:doctor_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(doctor_id):
    """Edit doctor"""
    return render_template('doctor_edit.html')


@doctor_bp.route('/doctors/<int:doctor_id>/delete', methods=['POST'])
@login_required
def delete(doctor_id):
    """Delete doctor"""
    flash('Doctor deleted successfully', 'success')
    return redirect(url_for('doctor.list'))
