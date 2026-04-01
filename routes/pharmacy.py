"""
Pharmacy Routes for Hospital Management System
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required, current_user
from sqlalchemy import func

pharmacy_bp = Blueprint('pharmacy', __name__)


@pharmacy_bp.route('/pharmacy')
@login_required
def list():
    """List all medicines"""
    return render_template('pharmacy_list.html')


@pharmacy_bp.route('/pharmacy/add', methods=['GET', 'POST'])
@login_required
def add():
    """Add new medicine"""
    return render_template('pharmacy_add.html')


@pharmacy_bp.route('/pharmacy/<int:medicine_id>')
@login_required
def view(medicine_id):
    """View medicine details"""
    return render_template('pharmacy_view.html')


@pharmacy_bp.route('/pharmacy/<int:medicine_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(medicine_id):
    """Edit medicine"""
    return render_template('pharmacy_edit.html')


@pharmacy_bp.route('/pharmacy/<int:medicine_id>/delete', methods=['POST'])
@login_required
def delete(medicine_id):
    """Delete medicine"""
    flash('Medicine deleted successfully', 'success')
    return redirect(url_for('pharmacy.list'))
