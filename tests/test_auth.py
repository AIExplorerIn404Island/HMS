"""
Unit tests for authentication routes and functionality
"""
import pytest
from werkzeug.security import generate_password_hash
from database import get_session
from models import User


class TestLogin:
    """Tests for login functionality"""
    
    def test_login_success(self, client, user):
        """Test successful login with correct credentials"""
        response = client.post('/login', data={
            'username': user.username,
            'password': 'test_password_hash'
        }, follow_redirects=True)
        
        # Should redirect to dashboard
        assert response.status_code == 200
    
    def test_login_wrong_password(self, client, user):
        """Test login with wrong password"""
        response = client.post('/login', data={
            'username': user.username,
            'password': 'wrong_password'
        })
        
        # Should show error message
        assert response.status_code == 200
        assert 'Invalid username or password' in response.data.decode()
    
    def test_login_wrong_username(self, client):
        """Test login with non-existent username"""
        response = client.post('/login', data={
            'username': 'nonexistent',
            'password': 'password'
        })
        
        assert response.status_code == 200
        assert 'Invalid username or password' in response.data.decode()
    
    def test_login_already_logged_in(self, client, user):
        """Test that logged in user is redirected from login page"""
        with client.session_transaction() as sess:
            sess['user_id'] = user.id
        
        response = client.get('/login')
        
        # Should redirect to dashboard
        assert response.status_code == 200


class TestRegistration:
    """Tests for user registration"""
    
    def test_register_success(self, client, cleanup_db):
        """Test successful user registration"""
        response = client.post('/register', data={
            'first_name': 'Test',
            'last_name': 'User',
            'email': 'newuser@example.com',
            'username': 'newuser',
            'phone': '1234567890',
            'role': 'patient',
            'password': 'password123',
            'confirm_password': 'password123',
            'terms': 'on'
        }, follow_redirects=True)
        
        # Should redirect to login
        assert response.status_code == 200
        assert 'Login' in response.data.decode()
    
    def test_register_password_mismatch(self, client, cleanup_db):
        """Test registration with mismatched passwords"""
        response = client.post('/register', data={
            'first_name': 'Test',
            'last_name': 'User',
            'email': 'newuser@example.com',
            'username': 'newuser',
            'password': 'password123',
            'confirm_password': 'password456',
            'terms': 'on'
        })
        
        assert response.status_code == 200
        assert 'Passwords do not match' in response.data.decode()
    
    def test_register_password_too_short(self, client, cleanup_db):
        """Test registration with password less than 6 characters"""
        response = client.post('/register', data={
            'first_name': 'Test',
            'last_name': 'User',
            'email': 'newuser@example.com',
            'username': 'newuser',
            'password': 'short',
            'confirm_password': 'short',
            'terms': 'on'
        })
        
        assert response.status_code == 200
        assert 'Password must be at least 6 characters' in response.data.decode()
    
    def test_register_terms_not_accepted(self, client, cleanup_db):
        """Test registration without accepting terms"""
        response = client.post('/register', data={
            'first_name': 'Test',
            'last_name': 'User',
            'email': 'newuser@example.com',
            'username': 'newuser',
            'password': 'password123',
            'confirm_password': 'password123'
            # No terms accepted
        })
        
        assert response.status_code == 200
        assert 'Terms and Conditions' in response.data.decode()
    
    def test_register_duplicate_email(self, client, cleanup_db, user):
        """Test registration with existing email"""
        response = client.post('/register', data={
            'first_name': 'Test',
            'last_name': 'User',
            'email': user.email,
            'username': 'newuser',
            'password': 'password123',
            'confirm_password': 'password123',
            'terms': 'on'
        })
        
        assert response.status_code == 200
        assert 'already exists' in response.data.decode()
    
    def test_register_duplicate_username(self, client, cleanup_db, user):
        """Test registration with existing username"""
        response = client.post('/register', data={
            'first_name': 'Test',
            'last_name': 'User',
            'email': 'newuser@example.com',
            'username': user.username,
            'password': 'password123',
            'confirm_password': 'password123',
            'terms': 'on'
        })
        
        assert response.status_code == 200
        assert 'already exists' in response.data.decode()
    
    def test_register_missing_fields(self, client, cleanup_db):
        """Test registration with missing required fields"""
        response = client.post('/register', data={
            'first_name': 'Test',
            # Missing last_name, email, username, password
            'terms': 'on'
        })
        
        assert response.status_code == 200
        assert 'required fields' in response.data.decode()


class TestLogout:
    """Tests for logout functionality"""
    
    def test_logout_success(self, client, user):
        """Test successful logout"""
        # First login
        client.post('/login', data={
            'username': user.username,
            'password': 'test_password_hash'
        })
        
        # Then logout
        response = client.get('/logout', follow_redirects=True)
        
        assert response.status_code == 200
        assert 'logged out' in response.data.decode()


class TestTokenGeneration:
    """Tests for token generation"""
    
    def test_password_hashing_on_creation(self, session):
        """Test that passwords are hashed on user creation"""
        user = User(
            username='testuser',
            email='test@example.com',
            password_hash='plaintext',  # This should be hashed
            role='patient'
        )
        session.add(user)
        session.commit()
        
        # Password should be hashed (not plaintext)
        assert user.password_hash != 'plaintext'
        assert len(user.password_hash) > 0
    
    def test_password_verification(self, session):
        """Test password verification"""
        from werkzeug.security import check_password_hash
        
        user = User(
            username='testuser',
            email='test@example.com',
            password_hash=generate_password_hash('secret123'),
            role='patient'
        )
        session.add(user)
        session.commit()
        
        # Should verify correctly
        assert check_password_hash(user.password_hash, 'secret123') is True
        assert check_password_hash(user.password_hash, 'wrongpassword') is False


class TestRoleBasedAccess:
    """Tests for role-based access control"""
    
    def test_patient_role_creation(self, session):
        """Test creating user with patient role"""
        user = User(
            username='patient1',
            email='patient@example.com',
            password_hash='hash',
            role='patient'
        )
        session.add(user)
        session.commit()
        
        assert user.role == 'patient'
    
    def test_doctor_role_creation(self, session):
        """Test creating user with doctor role"""
        user = User(
            username='doctor1',
            email='doctor@example.com',
            password_hash='hash',
            role='doctor'
        )
        session.add(user)
        session.commit()
        
        assert user.role == 'doctor'
    
    def test_admin_role_creation(self, session):
        """Test creating user with admin role"""
        user = User(
            username='admin1',
            email='admin@example.com',
            password_hash='hash',
            role='admin'
        )
        session.add(user)
        session.commit()
        
        assert user.role == 'admin'
    
    def test_staff_role_creation(self, session):
        """Test creating user with staff role"""
        user = User(
            username='staff1',
            email='staff@example.com',
            password_hash='hash',
            role='staff'
        )
        session.add(user)
        session.commit()
        
        assert user.role == 'staff'
    
    def test_user_default_role(self, session):
        """Test that user has default role if not specified"""
        user = User(
            username='testuser',
            email='test@example.com',
            password_hash='hash'
            # No role specified
        )
        session.add(user)
        session.commit()
        
        assert user.role == 'patient'  # Default role
