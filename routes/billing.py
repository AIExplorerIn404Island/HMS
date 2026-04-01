"""
Billing Routes for Hospital Management System
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required, current_user
from sqlalchemy import func

billing_bp = Blueprint('billing', __name__)


@billing_bp.route('/billing')
@login_required
def list():
    """List all invoices"""
    return render_template('billing_list.html')


@billing_bp.route('/billing/add', methods=['GET', 'POST'])
@login_required
def add():
    """Create new invoice"""
    return render_template('billing_add.html')


@billing_bp.route('/billing/<int:invoice_id>')
@login_required
def view(invoice_id):
    """View invoice details"""
    return render_template('billing_view.html')


@billing_bp.route('/billing/<int:invoice_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(invoice_id):
    """Edit invoice"""
    return render_template('billing_edit.html')


@billing_bp.route('/billing/<int:invoice_id>/delete', methods=['POST'])
@login_required
def delete(invoice_id):
    """Delete invoice"""
    flash('Invoice deleted successfully', 'success')
    return redirect(url_for('billing.list'))
