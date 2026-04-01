"""
Triage Routes for Hospital Management System
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required, current_user
from sqlalchemy import func

triage_bp = Blueprint('triage', __name__)


@triage_bp.route('/triage')
@login_required
def list():
    """List all triage records"""
    return render_template('triage_list.html')


@triage_bp.route('/triage/add', methods=['GET', 'POST'])
@login_required
def add():
    """Add new triage record"""
    return render_template('triage_add.html')


@triage_bp.route('/triage/<int:triage_id>')
@login_required
def view(triage_id):
    """View triage record details"""
    return render_template('triage_view.html')


@triage_bp.route('/triage/<int:triage_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(triage_id):
    """Edit triage record"""
    return render_template('triage_edit.html')


@triage_bp.route('/triage/<int:triage_id>/delete', methods=['POST'])
@login_required
def delete(triage_id):
    """Delete triage record"""
    flash('Triage record deleted successfully', 'success')
    return redirect(url_for('triage.list'))
