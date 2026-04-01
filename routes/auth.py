"""
Authentication Routes for Hospital Management System
Handles user login, registration, and profile management
"""

from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/')
def index():
    """Landing page"""
    return render_template('index.html')


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.index'))
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        remember = request.form.get('remember') == 'on'
        
        # Find user by username or email
        user = current_app.db.session.query(current_app.models.User).filter(
            (current_app.models.User.username == username) | 
            (current_app.models.User.email == username)
        ).first()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user, remember=remember)
            next_page = request.args.get('next')
            flash('Login successful!', 'success')
            return redirect(next_page or url_for('dashboard.index'))
        else:
            flash('Invalid username or password', 'danger')
    
    return render_template('login.html')


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.index'))
    
    if request.method == 'POST':
        first_name = request.form.get('first_name', '').strip()
        last_name = request.form.get('last_name', '').strip()
        email = request.form.get('email', '').strip().lower()
        username = request.form.get('username', '').strip()
        phone = request.form.get('phone', '').strip()
        role = request.form.get('role', 'patient')
        department = request.form.get('department', '')
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        terms = request.form.get('terms') == 'on'
        
        # Validation
        if not first_name or not last_name or not email or not username or not password:
            flash('Please fill in all required fields', 'danger')
            return render_template('register.html')
        
        if password != confirm_password:
            flash('Passwords do not match', 'danger')
            return render_template('register.html')
        
        if len(password) < 6:
            flash('Password must be at least 6 characters', 'danger')
            return render_template('register.html')
        
        if not terms:
            flash('You must agree to the Terms and Conditions', 'danger')
            return render_template('register.html')
        
        # Check if user already exists
        existing_user = current_app.db.session.query(current_app.models.User).filter(
            (current_app.models.User.email == email) | 
            (current_app.models.User.username == username)
        ).first()
        
        if existing_user:
            flash('User with this email or username already exists', 'danger')
            return render_template('register.html')
        
        # Create new user
        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')
        user = current_app.models.User(
            first_name=first_name,
            last_name=last_name,
            email=email,
            username=username,
            phone=phone,
            role=role,
            department_id=department,
            password_hash=hashed_password,
            is_active=True
        )
        
        current_app.db.session.add(user)
        current_app.db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('register.html')


@auth_bp.route('/logout')
@login_required
def logout():
    """User logout"""
    logout_user()
    flash('You have been logged out successfully', 'info')
    return redirect(url_for('auth.index'))


@auth_bp.route('/profile')
@login_required
def profile():
    """User profile"""
    return render_template('profile.html')


@auth_bp.route('/settings', methods=['GET', 'POST'])
@login_required
def settings():
    """User settings"""
    if request.method == 'POST':
        # Handle settings updates
        current_user.phone = request.form.get('phone', '').strip()
        current_user.department = request.form.get('department', '')
        current_app.db.session.commit()
        flash('Settings updated successfully', 'success')
        return redirect(url_for('auth.settings'))
    
    return render_template('settings.html')
