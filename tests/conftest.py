"""
Pytest fixtures for Hospital Management System tests
"""
import pytest
import os
import sys
from datetime import datetime

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import TestingConfig
from app import create_app
from database import init_db, get_session
from models import User, Patient, Doctor, Department, Appointment, Invoice, MedicalHistory, LabOrder, LabTest, LabResult, Prescription, Medicine, TriageRecord


@pytest.fixture
def app():
    """Create a test application instance"""
    app = create_app(TestingConfig)
    with app.app_context():
        init_db()
        yield app


@pytest.fixture
def client(app):
    """Create a test client"""
    return app.test_client()


@pytest.fixture
def session(app):
    """Get a database session"""
    return get_session()


@pytest.fixture
def cleanup_db(session):
    """Clean up database after each test"""
    yield
    # Drop all tables
    from models.base import Base
    Base.metadata.drop_all(bind=session.bind)


@pytest.fixture
def user(session):
    """Create a test user"""
    user = User(
        username='testuser',
        email='test@example.com',
        password_hash='test_password_hash',
        role='patient',
        is_active=True
    )
    session.add(user)
    session.commit()
    yield user
    session.delete(user)
    session.commit()


@pytest.fixture
def doctor(session):
    """Create a test doctor"""
    doctor = Doctor(
        user_id=1,
        specialization='Cardiology',
        license_number='LIC12345',
        department_id=1,
        years_experience=10,
        rating=4.5
    )
    session.add(doctor)
    session.commit()
    yield doctor
    session.delete(doctor)
    session.commit()


@pytest.fixture
def department(session):
    """Create a test department"""
    department = Department(
        name='Cardiology',
        description='Department of Cardiology',
        head_doctor_id=1
    )
    session.add(department)
    session.commit()
    yield department
    session.delete(department)
    session.commit()


@pytest.fixture
def patient(session, user):
    """Create a test patient"""
    patient = Patient(
        user_id=user.id,
        first_name='John',
        last_name='Doe',
        date_of_birth='1990-01-15',
        gender='M',
        phone='1234567890',
        email='john.doe@example.com',
        address='123 Main St',
        blood_group='A+',
        emergency_contact='Jane Doe'
    )
    session.add(patient)
    session.commit()
    yield patient
    session.delete(patient)
    session.commit()


@pytest.fixture
def medical_history(session, patient):
    """Create a test medical history"""
    history = MedicalHistory(
        patient_id=patient.id,
        chief_complaint='Chest pain',
        symptoms='Shortness of breath, dizziness',
        history_text='Patient has a history of hypertension'
    )
    session.add(history)
    session.commit()
    yield history
    session.delete(history)
    session.commit()


@pytest.fixture
def lab_test(session):
    """Create a test lab test"""
    lab_test = LabTest(
        name='Complete Blood Count',
        price=50.0,
        turnaround_time=24,
        category='Blood'
    )
    session.add(lab_test)
    session.commit()
    yield lab_test
    session.delete(lab_test)
    session.commit()


@pytest.fixture
def appointment(session, patient, doctor):
    """Create a test appointment"""
    appointment = Appointment(
        patient_id=patient.id,
        doctor_id=doctor.id,
        appointment_date=datetime(2024, 12, 15, 10, 0),
        appointment_time='10:00',
        status='scheduled',
        reason='Regular checkup',
        notes='Patient is a regular visitor'
    )
    session.add(appointment)
    session.commit()
    yield appointment
    session.delete(appointment)
    session.commit()


@pytest.fixture
def invoice(session, patient, doctor, appointment):
    """Create a test invoice"""
    invoice = Invoice(
        patient_id=patient.id,
        doctor_id=doctor.id,
        appointment_id=appointment.id,
        total_amount=150.0,
        status='pending'
    )
    session.add(invoice)
    session.commit()
    yield invoice
    session.delete(invoice)
    session.commit()


@pytest.fixture
def prescription(session, patient, doctor, appointment):
    """Create a test prescription"""
    prescription = Prescription(
        patient_id=patient.id,
        doctor_id=doctor.id,
        appointment_id=appointment.id,
        status='active'
    )
    session.add(prescription)
    session.commit()
    yield prescription
    session.delete(prescription)
    session.commit()


@pytest.fixture
def medicine(session):
    """Create a test medicine"""
    medicine = Medicine(
        name='Paracetamol',
        batch_number='BATCH001',
        expiry_date=datetime(2025, 12, 31),
        price=10.0,
        stock_quantity=100,
        category='Painkiller'
    )
    session.add(medicine)
    session.commit()
    yield medicine
    session.delete(medicine)
    session.commit()


@pytest.fixture
def triage_record(session, patient):
    """Create a test triage record"""
    triage = TriageRecord(
        patient_id=patient.id,
        triage_date=datetime(2024, 12, 10, 9, 0),
        triage_level=2,
        symptoms='High fever',
        bp='120/80',
        pulse=85,
        temp=39.5,
        sp02=98.0,
        status='completed'
    )
    session.add(triage)
    session.commit()
    yield triage
    session.delete(triage)
    session.commit()


@pytest.fixture
def lab_order(session, patient, doctor, appointment, lab_test):
    """Create a test lab order"""
    lab_order = LabOrder(
        patient_id=patient.id,
        doctor_id=doctor.id,
        appointment_id=appointment.id,
        test_id=lab_test.id,
        ordered_date=datetime(2024, 12, 10, 10, 0),
        status='ordered'
    )
    session.add(lab_order)
    session.commit()
    yield lab_order
    session.delete(lab_order)
    session.commit()


@pytest.fixture
def lab_result(session, lab_order, doctor):
    """Create a test lab result"""
    result = LabResult(
        lab_order_id=lab_order.id,
        result_text='All values within normal range',
        interpreted_by=doctor.id,
        interpreted_date=datetime(2024, 12, 11, 14, 0),
        status='completed'
    )
    session.add(result)
    session.commit()
    yield result
    session.delete(result)
    session.commit()
