"""
Unit tests for SQLAlchemy models and relationships
"""
import pytest
from datetime import datetime
from models import (
    User, Patient, Doctor, Department, Appointment, Invoice,
    MedicalHistory, LabOrder, LabTest, LabResult, Prescription,
    Medicine, TriageRecord, InvoiceItem, PrescriptionItem
)
from database import get_session


class TestUserModel:
    """Tests for User model"""
    
    def test_user_creation(self, session):
        """Test creating a new user"""
        user = User(
            username='testuser',
            email='test@example.com',
            password_hash='hashed_password',
            role='patient',
            is_active=True
        )
        session.add(user)
        session.commit()
        
        assert user.id is not None
        assert user.username == 'testuser'
        assert user.email == 'test@example.com'
        assert user.role == 'patient'
        assert user.is_active is True
    
    def test_user_unique_username(self, session):
        """Test that username must be unique"""
        user1 = User(
            username='testuser',
            email='test1@example.com',
            password_hash='hash1',
            role='patient'
        )
        user2 = User(
            username='testuser',  # Same username
            email='test2@example.com',
            password_hash='hash2',
            role='patient'
        )
        
        session.add(user1)
        session.add(user2)
        
        with pytest.raises(Exception):
            session.commit()
    
    def test_user_unique_email(self, session):
        """Test that email must be unique"""
        user1 = User(
            username='user1',
            email='test@example.com',
            password_hash='hash1',
            role='patient'
        )
        user2 = User(
            username='user2',
            email='test@example.com',  # Same email
            password_hash='hash2',
            role='patient'
        )
        
        session.add(user1)
        session.add(user2)
        
        with pytest.raises(Exception):
            session.commit()
    
    def test_user_default_created_at(self, session):
        """Test that created_at is set on creation"""
        user = User(
            username='testuser',
            email='test@example.com',
            password_hash='hash',
            role='patient'
        )
        session.add(user)
        session.commit()
        
        assert user.created_at is not None
        assert isinstance(user.created_at, datetime)


class TestPatientModel:
    """Tests for Patient model"""
    
    def test_patient_creation(self, session, user):
        """Test creating a new patient"""
        patient = Patient(
            user_id=user.id,
            first_name='John',
            last_name='Doe',
            date_of_birth='1990-01-15',
            gender='M',
            phone='1234567890',
            email='john@example.com',
            address='123 Main St',
            blood_group='A+',
            emergency_contact='Jane Doe'
        )
        session.add(patient)
        session.commit()
        
        assert patient.id is not None
        assert patient.first_name == 'John'
        assert patient.last_name == 'Doe'
        assert patient.blood_group == 'A+'
    
    def test_patient_user_relationship(self, session, user):
        """Test patient-user relationship"""
        patient = Patient(
            user_id=user.id,
            first_name='John',
            last_name='Doe'
        )
        session.add(patient)
        session.commit()
        
        assert patient.user.id == user.id
    
    def test_patient_appointments_relationship(self, session, user):
        """Test patient can have multiple appointments"""
        patient = Patient(
            user_id=user.id,
            first_name='John',
            last_name='Doe'
        )
        session.add(patient)
        session.commit()
        
        # Create multiple appointments
        from models import Appointment, Doctor
        doctor = Doctor(
            user_id=1,
            specialization='Cardiology',
            license_number='LIC123'
        )
        session.add(doctor)
        session.commit()
        
        appt1 = Appointment(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_date=datetime(2024, 12, 15, 10, 0),
            appointment_time='10:00',
            status='scheduled'
        )
        appt2 = Appointment(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_date=datetime(2024, 12, 16, 11, 0),
            appointment_time='11:00',
            status='scheduled'
        )
        
        session.add(appt1)
        session.add(appt2)
        session.commit()
        
        assert len(patient.appointments) == 2


class TestDoctorModel:
    """Tests for Doctor model"""
    
    def test_doctor_creation(self, session):
        """Test creating a new doctor"""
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
        
        assert doctor.id is not None
        assert doctor.specialization == 'Cardiology'
        assert doctor.license_number == 'LIC12345'
        assert doctor.rating == 4.5
    
    def test_doctor_user_relationship(self, session):
        """Test doctor-user relationship"""
        user = User(
            username='dr_test',
            email='dr@test.com',
            password_hash='hash',
            role='doctor'
        )
        session.add(user)
        session.commit()
        
        doctor = Doctor(
            user_id=user.id,
            specialization='Cardiology',
            license_number='LIC123'
        )
        session.add(doctor)
        session.commit()
        
        assert doctor.user.id == user.id
    
    def test_doctor_department_relationship(self, session):
        """Test doctor can belong to a department"""
        department = Department(
            name='Cardiology',
            description='Cardiology department'
        )
        session.add(department)
        session.commit()
        
        doctor = Doctor(
            user_id=1,
            specialization='Cardiology',
            license_number='LIC123',
            department_id=department.id
        )
        session.add(doctor)
        session.commit()
        
        assert doctor.department.id == department.id


class TestDepartmentModel:
    """Tests for Department model"""
    
    def test_department_creation(self, session):
        """Test creating a new department"""
        department = Department(
            name='Cardiology',
            description='Department of Cardiology',
            head_doctor_id=1
        )
        session.add(department)
        session.commit()
        
        assert department.id is not None
        assert department.name == 'Cardiology'


class TestAppointmentModel:
    """Tests for Appointment model"""
    
    def test_appointment_creation(self, session, patient, doctor):
        """Test creating a new appointment"""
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
        
        assert appointment.id is not None
        assert appointment.status == 'scheduled'
        assert appointment.appointment_time == '10:00'
    
    def test_appointment_patient_relationship(self, session, patient):
        """Test appointment-patient relationship"""
        doctor = Doctor(
            user_id=1,
            specialization='Cardiology',
            license_number='LIC123'
        )
        session.add(doctor)
        session.commit()
        
        appointment = Appointment(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_date=datetime(2024, 12, 15, 10, 0),
            appointment_time='10:00',
            status='scheduled'
        )
        session.add(appointment)
        session.commit()
        
        assert appointment.patient.id == patient.id
    
    def test_appointment_doctor_relationship(self, session, doctor):
        """Test appointment-doctor relationship"""
        patient = Patient(
            user_id=1,
            first_name='John',
            last_name='Doe'
        )
        session.add(patient)
        session.commit()
        
        appointment = Appointment(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_date=datetime(2024, 12, 15, 10, 0),
            appointment_time='10:00',
            status='scheduled'
        )
        session.add(appointment)
        session.commit()
        
        assert appointment.doctor.id == doctor.id


class TestMedicalHistoryModel:
    """Tests for MedicalHistory model"""
    
    def test_medical_history_creation(self, session, patient):
        """Test creating a new medical history entry"""
        history = MedicalHistory(
            patient_id=patient.id,
            chief_complaint='Chest pain',
            symptoms='Shortness of breath',
            history_text='Patient has hypertension'
        )
        session.add(history)
        session.commit()
        
        assert history.id is not None
        assert history.chief_complaint == 'Chest pain'


class TestInvoiceModel:
    """Tests for Invoice model"""
    
    def test_invoice_creation(self, session, patient, doctor, appointment):
        """Test creating a new invoice"""
        invoice = Invoice(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_id=appointment.id,
            total_amount=150.0,
            status='pending'
        )
        session.add(invoice)
        session.commit()
        
        assert invoice.id is not None
        assert invoice.total_amount == 150.0
        assert invoice.status == 'pending'
    
    def test_invoice_patient_relationship(self, session, patient):
        """Test invoice-patient relationship"""
        doctor = Doctor(
            user_id=1,
            specialization='Cardiology',
            license_number='LIC123'
        )
        session.add(doctor)
        session.commit()
        
        invoice = Invoice(
            patient_id=patient.id,
            doctor_id=doctor.id,
            total_amount=100.0,
            status='pending'
        )
        session.add(invoice)
        session.commit()
        
        assert invoice.patient.id == patient.id


class TestLabOrderModel:
    """Tests for LabOrder model"""
    
    def test_lab_order_creation(self, session, patient, doctor, appointment, lab_test):
        """Test creating a new lab order"""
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
        
        assert lab_order.id is not None
        assert lab_order.status == 'ordered'
    
    def test_lab_order_patient_relationship(self, session, patient):
        """Test lab order-patient relationship"""
        doctor = Doctor(
            user_id=1,
            specialization='Cardiology',
            license_number='LIC123'
        )
        session.add(doctor)
        session.commit()
        
        lab_test = LabTest(
            name='CBC',
            price=50.0,
            turnaround_time=24
        )
        session.add(lab_test)
        session.commit()
        
        lab_order = LabOrder(
            patient_id=patient.id,
            doctor_id=doctor.id,
            test_id=lab_test.id,
            ordered_date=datetime(2024, 12, 10, 10, 0),
            status='ordered'
        )
        session.add(lab_order)
        session.commit()
        
        assert lab_order.patient.id == patient.id


class TestLabTestModel:
    """Tests for LabTest model"""
    
    def test_lab_test_creation(self, session):
        """Test creating a new lab test"""
        lab_test = LabTest(
            name='Complete Blood Count',
            price=50.0,
            turnaround_time=24,
            category='Blood'
        )
        session.add(lab_test)
        session.commit()
        
        assert lab_test.id is not None
        assert lab_test.name == 'Complete Blood Count'
        assert lab_test.price == 50.0


class TestLabResultModel:
    """Tests for LabResult model"""
    
    def test_lab_result_creation(self, session, lab_order, doctor):
        """Test creating a new lab result"""
        result = LabResult(
            lab_order_id=lab_order.id,
            result_text='All values within normal range',
            interpreted_by=doctor.id,
            interpreted_date=datetime(2024, 12, 11, 14, 0),
            status='completed'
        )
        session.add(result)
        session.commit()
        
        assert result.id is not None
        assert result.status == 'completed'


class TestPrescriptionModel:
    """Tests for Prescription model"""
    
    def test_prescription_creation(self, session, patient, doctor, appointment):
        """Test creating a new prescription"""
        prescription = Prescription(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_id=appointment.id,
            status='active'
        )
        session.add(prescription)
        session.commit()
        
        assert prescription.id is not None
        assert prescription.status == 'active'
    
    def test_prescription_patient_relationship(self, session, patient):
        """Test prescription-patient relationship"""
        doctor = Doctor(
            user_id=1,
            specialization='Cardiology',
            license_number='LIC123'
        )
        session.add(doctor)
        session.commit()
        
        prescription = Prescription(
            patient_id=patient.id,
            doctor_id=doctor.id,
            status='active'
        )
        session.add(prescription)
        session.commit()
        
        assert prescription.patient.id == patient.id


class TestMedicineModel:
    """Tests for Medicine model"""
    
    def test_medicine_creation(self, session):
        """Test creating a new medicine"""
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
        
        assert medicine.id is not None
        assert medicine.name == 'Paracetamol'
        assert medicine.stock_quantity == 100


class TestTriageRecordModel:
    """Tests for TriageRecord model"""
    
    def test_triage_record_creation(self, session, patient):
        """Test creating a new triage record"""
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
        
        assert triage.id is not None
        assert triage.triage_level == 2
        assert triage.status == 'completed'


class TestInvoiceItemModel:
    """Tests for InvoiceItem model"""
    
    def test_invoice_item_creation(self, session, invoice):
        """Test creating a new invoice item"""
        item = InvoiceItem(
            invoice_id=invoice.id,
            description='Consultation fee',
            quantity=1,
            unit_price=100.0,
            total=100.0
        )
        session.add(item)
        session.commit()
        
        assert item.id is not None
        assert item.total == 100.0


class TestPrescriptionItemModel:
    """Tests for PrescriptionItem model"""
    
    def test_prescription_item_creation(self, session, prescription, medicine):
        """Test creating a new prescription item"""
        item = PrescriptionItem(
            prescription_id=prescription.id,
            medicine_id=medicine.id,
            dosage='500mg',
            frequency='3 times daily',
            duration='7 days'
        )
        session.add(item)
        session.commit()
        
        assert item.id is not None
        assert item.dosage == '500mg'
