# Hospital Management System - Security Checklist

## Pre-Deployment Security Checklist

### 1. Secrets Management
- [ ] **SECRET_KEY** is set via environment variable (not hardcoded)
- [ ] **JWT_SECRET_KEY** is set via environment variable (not hardcoded)
- [ ] **DATABASE_URL** is set via environment variable
- [ ] `.env` file is added to `.gitignore`
- [ ] No API keys or tokens in source code
- [ ] No `.git` directory exposed in production

### 2. CSRF Protection
- [ ] `WTF_CSRF_ENABLED = True` in ALL configurations (development, production, testing)
- [ ] CSRF tokens are present in all forms
- [ ] CSRF tokens are validated on all POST/PUT/DELETE requests
- [ ] SameSite cookie attribute is set to `Strict` or `Lax`

### 3. Authentication Security
- [ ] Password minimum length: **12 characters** (currently: 6)
- [ ] Password complexity requirements:
  - [ ] At least 1 uppercase letter
  - [ ] At least 1 lowercase letter
  - [ ] At least 1 number
  - [ ] At least 1 special character
- [ ] Password hashing using **bcrypt** with high work factor
- [ ] Rate limiting on login attempts (e.g., 5 attempts per minute)
- [ ] Account lockout after failed attempts (e.g., 30 minutes)
- [ ] Password reset via email with time-limited tokens
- [ ] Session timeout configured (currently: 7 days)
- [ ] Secure cookie flags: `Secure`, `HttpOnly`, `SameSite`

### 4. Authorization & Access Control
- [ ] Role-based access control implemented on ALL routes
- [ ] Patient users can ONLY access patient-related data
- [ ] Doctor users can access patient data for their patients
- [ ] Admin users have full access
- [ ] No privilege escalation possible
- [ ] IDOR (Insecure Direct Object Reference) protection

### 5. Input Validation & Sanitization
- [ ] All user input validated against expected types
- [ ] SQL injection prevented (using SQLAlchemy ORM - ✓)
- [ ] XSS prevention (Jinja2 autoescaping - ✓)
- [ ] File upload validation (if implemented)
- [ ] Email format validation
- [ ] Phone number format validation
- [ ] Date format validation

### 6. Security Headers
- [ ] Content-Security-Policy (CSP) header
- [ ] X-Frame-Options: DENY
- [ ] X-Content-Type-Options: nosniff
- [ ] X-XSS-Protection: 1
- [ ] Strict-Transport-Security (HSTS)
- [ ] Referrer-Policy

### 7. Configuration Security
- [ ] `DEBUG = False` in production
- [ ] `SQLALCHEMY_ECHO = False` in production
- [ ] `SQLALCHEMY_TRACK_MODIFICATIONS = False`
- [ ] Error handlers don't expose stack traces
- [ ] Verbose error messages disabled in production
- [ ] Database connection strings not logged

### 8. Dependency Security
- [ ] All dependencies updated to latest versions
- [ ] No known CVEs in dependencies
- [ ] Regular dependency scanning in CI/CD
- [ ] `pip-audit` or `safety check` run before deployment

### 9. Logging & Monitoring
- [ ] Audit logging for sensitive operations
- [ ] Login attempts logged
- [ ] Failed authentication attempts logged
- [ ] Data access logging
- [ ] No sensitive data (passwords, tokens) logged
- [ ] Log file rotation configured

### 10. Database Security
- [ ] Database credentials not in code
- [ ] Database user has minimal required permissions
- [ ] Sensitive data encrypted at rest (if applicable)
- [ ] SQL injection prevented (ORM - ✓)

### 11. File Upload Security (if applicable)
- [ ] File type validation
- [ ] File size limits enforced
- [ ] Upload directory not web-accessible
- [ ] No executable files allowed
- [ ] Unique filenames for uploads

### 12. API Security (if applicable)
- [ ] API keys not exposed in responses
- [ ] Rate limiting on API endpoints
- [ ] Input validation on all API requests
- [ ] Proper HTTP status codes

### 13. Network Security
- [ ] HTTPS enforced in production
- [ ] Firewall rules configured
- [ ] Only necessary ports open
- [ ] No direct database exposure

### 14. Recovery & Backup
- [ ] Regular database backups
- [ ] Backup encryption
- [ ] Disaster recovery plan
- [ ] Security incident response plan

---

## Quick Security Fixes (Priority Order)

### CRITICAL - Fix Immediately

1. **Enable CSRF Protection**
   ```python
   # config.py - ALL config classes
   WTF_CSRF_ENABLED = True
   ```

2. **Remove Hardcoded Secrets**
   ```python
   # config.py
   SECRET_KEY = os.environ.get('SECRET_KEY', 'generate-new-secret')
   JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY', 'generate-new-secret')
   ```

3. **Strengthen Password Policy**
   ```python
   # routes/auth.py
   if len(password) < 12:
       flash('Password must be at least 12 characters', 'danger')
       return render_template('register.html')
   
   # Add complexity check
   import re
   if not re.search(r'[A-Z]', password):
       flash('Password must contain uppercase letter', 'danger')
   if not re.search(r'[a-z]', password):
       flash('Password must contain lowercase letter', 'danger')
   if not re.search(r'\d', password):
       flash('Password must contain a number', 'danger')
   if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
       flash('Password must contain special character', 'danger')
   ```

4. **Implement RBAC**
   ```python
   # Create decorator in utils/auth.py
   def require_role(allowed_roles):
       def decorator(f):
           @wraps(f)
           def decorated_function(*args, **kwargs):
               if current_user.role not in allowed_roles:
                   flash('Access denied', 'danger')
                   return redirect(url_for('auth.index'))
               return f(*args, **kwargs)
           return decorated_function
       return decorator
   
   # Apply to routes
   @pharmacy_bp.route('/pharmacy')
   @login_required
   @require_role(['admin', 'pharmacy_staff'])
   def list():
       ...
   ```

### HIGH - Fix Before Production

5. **Update Dependencies**
   ```bash
   pip install --upgrade cryptography ecdsa flask nltk pillow pyasn1 requests setuptools
   ```

6. **Disable Debug Mode**
   ```python
   # config.py - ProductionConfig
   DEBUG = False
   ```

7. **Add Security Headers**
   ```python
   # app/__init__.py - register_error_handlers or context_processor
   @app.after_request
   def add_security_headers(response):
       response.headers['X-Frame-Options'] = 'DENY'
       response.headers['X-Content-Type-Options'] = 'nosniff'
       response.headers['X-XSS-Protection'] = '1; mode=block'
       response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
       response.headers['Content-Security-Policy'] = "default-src 'self'"
       return response
   ```

### MEDIUM - Fix Before Release

8. **Add Rate Limiting**
   ```python
   # Install: pip install flask-limiter
   from flask_limiter import Limiter
   from flask_limiter.util import get_remote_address
   
   limiter = Limiter(app, key_func=get_remote_address)
   
   @auth_bp.route('/login', methods=['POST'])
   @limiter.limit("5 per minute")
   def login():
       ...
   ```

9. **Improve Error Handling**
   ```python
   # app/__init__.py - error handlers
   @app.errorhandler(500)
   def internal_error(error):
       db.session.rollback()
       return jsonify({
           'error': 'Internal Server Error',
           'message': 'An unexpected error occurred',
           'timestamp': datetime.utcnow().isoformat()
       }), 500
   ```

---

## Testing Checklist

- [ ] Run `bandit -r .` - No critical/high issues
- [ ] Run `pip-audit` - No known CVEs
- [ ] Run `pytest tests/test_security.py` - All tests pass
- [ ] Manual CSRF token validation on all forms
- [ ] Manual RBAC testing with different user roles
- [ ] Manual password strength testing
- [ ] Manual SQL injection testing on all inputs
- [ ] Manual XSS testing on all inputs
- [ ] Review all error messages for information disclosure
- [ ] Verify .env file is in .gitignore
- [ ] Verify no secrets in version control

---

## Sign-off

- [ ] Security Review Completed: _______________ Date: _______________
- [ ] All Critical/High Issues Fixed: _______________ Date: _______________
- [ ] Security Tests Passed: _______________ Date: _______________
- [ ] Approved for Production: _______________ Date: _______________
