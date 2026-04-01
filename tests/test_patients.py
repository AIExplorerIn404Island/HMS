"""
Unit tests for patient CRUD operations and medical history
"""
import pytest
from datetime import datetime
from database import get_session
from models import Patient, MedicalHistory, Appointment, Doctor, Invoice


class TestPatientCRUD:
    """Tests for patient Create, Read, Update, Delete operations"""
    
    def test_create_patient(self, session, user):
        """Test creating a new patient"""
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
        
        assert patient.id is not None
        assert patient.first_name == 'John'
        assert patient.last_name == 'Doe'
    
    def test_read_patient_by_id(self, session, patient):
        """Test reading a patient by ID"""
        session.commit()
        
        retrieved_patient = session.query(Patient).filter(
            Patient.id == patient.id
        ).first()
        
        assert retrieved_patient is not None
        assert retrieved_patient.id == patient.id
        assert retrieved_patient.first_name == 'John'
    
    def test_read_all_patients(self, session, patient):
        """Test reading all patients"""
        # Create another patient
        user2 = User = session.query(User).first()
        if user2 is None:
            user2 = User(
                username='testuser2',
                email='test2@example.com',
                password_hash='hash',
                role='patient'
            )
            session.add(user2)
            session.commit()
        
        patient2 = Patient(
            user_id=user2.id,
            first_name='Jane',
            last_name='Smith',
            date_of_birth='1985-05-20',
            gender='F'
        )
        session.add(patient2)
        session.commit()
        
        all_patients = session.query(Patient).all()
        assert len(all_patients) == 2
    
    def test_update_patient(self, session, patient):
        """Test updating patient information"""
        session.commit()
        
        # Update patient
        patient.phone = '9876543210'
        patient.email = 'john.updated@example.com'
        session.commit()
        
        # Verify update
        updated_patient = session.query(Patient).filter(
            Patient.id == patient.id
        ).first()
        
        assert updated_patient.phone == '9876543210'
        assert updated_patient.email == 'john.updated@example.com'
    
    def test_delete_patient(self, session, patient):
        """Test deleting a patient"""
        session.commit()
        
        # Delete patient
        session.delete(patient)
        session.commit()
        
        # Verify deletion
        deleted_patient = session.query(Patient).filter(
            Patient.id == patient.id
        ).first()
        
        assert deleted_patient is None


class TestMedicalHistory:
    """Tests for medical history functionality"""
    
    def test_create_medical_history(self, session, patient):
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
    
    def test_read_medical_history(self, session, medical_history):
        """Test reading medical history"""
        session.commit()
        
        retrieved_history = session.query(MedicalHistory).filter(
            MedicalHistory.id == medical_history.id
        ).first()
        
        assert retrieved_history is not None
        assert retrieved_history.chief_complaint == 'Chest pain'
    
    def test_patient_has_medical_history(self, session, patient, medical_history):
        """Test that patient can have medical history"""
        session.commit()
        
        patient_history = session.query(MedicalHistory).filter(
            MedicalHistory.patient_id == patient.id
        ).first()
        
        assert patient_history is not None
    
    def test_multiple_medical_histories(self, session, patient):
        """Test that patient can have multiple medical history entries"""
        # Create multiple histories
        history1 = MedicalHistory(
            patient_id=patient.id,
            chief_complaint='Headache',
            symptoms='Mild headache'
        )
        history2 = MedicalHistory(
            patient_id=patient.id,
            chief_complaint='Fever',
            symptoms='High fever'
        )
        
        session.add(history1)
        session.add(history2)
        session.commit()
        
        histories = session.query(MedicalHistory).filter(
            MedicalHistory.patient_id == patient.id
        ).all()
        
        assert len(histories) == 2
    
    def test_update_medical_history(self, session, medical_history):
        """Test updating medical history"""
        session.commit()
        
        medical_history.symptoms = 'Updated symptoms'
        medical_history.history_text = 'Updated history'
        session.commit()
        
        updated_history = session.query(MedicalHistory).filter(
            MedicalHistory.id == medical_history.id
        ).first()
        
        assert updated_history.symptoms == 'Updated symptoms'
        assert updated_history.history_text == 'Updated history'
    
    def test_delete_medical_history(self, session, medical_history):
        """Test deleting medical history"""
        session.commit()
        
        session.delete(medical_history)
        session.commit()
        
        deleted_history = session.query(MedicalHistory).filter(
            MedicalHistory.id == medical_history.id
        ).first()
        
        assert deleted_history is None


class TestPatientFilters:
    """Tests for patient filtering functionality"""
    
    def test_filter_by_gender(self, session, patient):
        """Test filtering patients by gender"""
        # Create another patient with different gender
        user2 = session.query(User).first()
        if user2 is None:
            user2 = User(
                username='testuser2',
                email='test2@example.com',
                password_hash='hash',
                role='patient'
            )
            session.add(user2)
            session.commit()
        
        patient2 = Patient(
            user_id=user2.id,
            first_name='Jane',
            last_name='Smith',
            date_of_birth='1985-05-20',
            gender='F'
        )
        session.add(patient2)
        session.commit()
        
        # Filter by gender
        male_patients = session.query(Patient).filter(
            Patient.gender == 'M'
        ).all()
        
        assert len(male_patients) == 1
        assert male_patients[0].id == patient.id
    
    def test_filter_by_blood_group(self, session, patient):
        """Test filtering patients by blood group"""
        # Create another patient with different blood group
        user2 = session.query(User).first()
        if user2 is None:
            user2 = User(
                username='testuser2',
                email='test2@example.com',
                password_hash='hash',
                role='patient'
            )
            session.add(user2)
            session.commit()
        
        patient2 = Patient(
            user_id=user2.id,
            first_name='Jane',
            last_name='Smith',
            date_of_birth='1985-05-20',
            gender='F',
            blood_group='O+'
        )
        session.add(patient2)
        session.commit()
        
        # Filter by blood group
        a_plus_patients = session.query(Patient).filter(
            Patient.blood_group == 'A+'
        ).all()
        
        assert len(a_plus_patients) == 1
        assert a_plus_patients[0].id == patient.id
    
    def test_filter_by_date_of_birth_range(self, session, patient):
        """Test filtering patients by date of birth range"""
        # Create another patient
        user2 = session.query(User).first()
        if user2 is None:
            user2 = User(
                username='testuser2',
                email='test2@example.com',
                password_hash='hash',
                role='patient'
            )
            session.add(user2)
            session.commit()
        
        patient2 = Patient(
            user_id=user2.id,
            first_name='Jane',
            last_name='Smith',
            date_of_birth='1985-05-20',
            gender='F'
        )
        session.add(patient2)
        session.commit()
        
        # Filter by date range
        patients = session.query(Patient).filter(
            Patient.date_of_birth >= '1985-01-01',
            Patient.date_of_birth <= '1995-12-31'
        ).all()
        
        assert len(patients) == 2
    
    def test_filter_by_phone(self, session, patient):
        """Test filtering patients by phone number"""
        session.commit()
        
        filtered = session.query(Patient).filter(
            Patient.phone == '1234567890'
        ).first()
        
        assert filtered is not None
        assert filtered.id == patient.id


class TestPatientRelationships:
    """Tests for patient relationships with other models"""
    
    def test_patient_appointments(self, session, patient, doctor):
        """Test patient has appointments"""
        appointment = Appointment(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_date=datetime(2024, 12, 15, 10, 0),
            appointment_time='10:00',
            status='scheduled'
        )
        session.add(appointment)
        session.commit()
        
        assert len(patient.appointments) == 1
    
    def test_patient_invoices(self, session, patient, doctor):
        """Test patient has invoices"""
        invoice = Invoice(
            patient_id=patient.id,
            doctor_id=doctor.id,
            total_amount=150.0,
            status='pending'
        )
        session.add(invoice)
        session.commit()
        
        assert len(patient.invoices) == 1
    
    def test_patient_prescriptions(self, session, patient, doctor):
        """Test patient has prescriptions"""
        from models import Prescription
        prescription = Prescription(
            patient_id=patient.id,
            doctor_id=doctor.id,
            status='active'
        )
        session.add(prescription)
        session.commit()
        
        assert len(patient.prescriptions) == 1
    
    def test_patient_lab_orders(self, session, patient, doctor):
        """Test patient has lab orders"""
        from models import LabOrder, LabTest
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
        
        assert len(patient.lab_orders) == 1
    
    def test_patient_triage_records(self, session, patient):
        """Test patient has triage records"""
        from models import TriageRecord
        triage = TriageRecord(
            patient_id=patient.id,
            triage_date=datetime(2024, 12, 10, 9, 0),
            triage_level=2,
            symptoms='High fever',
            status='completed'
        )
        session.add(triage)
        session.commit()
        
        assert len(patient.triage_records) == 1
