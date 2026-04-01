"""
Lab Routes for Hospital Management System
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required, current_user
from sqlalchemy import func

lab_bp = Blueprint('lab', __name__)


@lab_bp.route('/labs')
@login_required
def list():
    """List all lab tests"""
    return render_template('lab_list.html')


@lab_bp.route('/labs/add', methods=['GET', 'POST'])
@login_required
def add():
    """Add new lab test"""
    return render_template('lab_add.html')


@lab_bp.route('/labs/<int:lab_id>')
@login_required
def view(lab_id):
    """View lab test details"""
    return render_template('lab_view.html')


@lab_bp.route('/labs/<int:lab_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(lab_id):
    """Edit lab test"""
    return render_template('lab_edit.html')


@lab_bp.route('/labs/<int:lab_id>/delete', methods=['POST'])
@login_required
def delete(lab_id):
    """Delete lab test"""
    flash('Lab test deleted successfully', 'success')
    return redirect(url_for('lab.list'))
