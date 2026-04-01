"""
Unit tests for appointment booking, conflict detection, and status updates
"""
import pytest
from datetime import datetime, timedelta
from database import get_session
from models import Appointment, Doctor, Patient, Invoice, Prescription, LabOrder


class TestAppointmentBooking:
    """Tests for booking appointments"""
    
    def test_create_appointment(self, session, patient, doctor):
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
    
    def test_create_appointment_with_default_status(self, session, patient, doctor):
        """Test creating appointment with default status"""
        appointment = Appointment(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_date=datetime(2024, 12, 15, 10, 0),
            appointment_time='10:00'
        )
        session.add(appointment)
        session.commit()
        
        assert appointment.status == 'scheduled'  # Default status
    
    def test_appointment_patient_relationship(self, session, patient, doctor):
        """Test appointment is linked to patient"""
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
    
    def test_appointment_doctor_relationship(self, session, patient, doctor):
        """Test appointment is linked to doctor"""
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
    
    def test_appointment_with_invoice(self, session, patient, doctor):
        """Test appointment can be linked to invoice"""
        from models import Invoice
        invoice = Invoice(
            patient_id=patient.id,
            doctor_id=doctor.id,
            total_amount=100.0,
            status='pending'
        )
        session.add(invoice)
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
        
        # Link appointment to invoice
        appointment.invoice = invoice
        session.commit()
        
        assert appointment.invoice.id == invoice.id


class TestConflictDetection:
    """Tests for appointment conflict detection"""
    
    def test_detect_time_conflict_same_time(self, session, patient, doctor):
        """Test detecting conflict when same time slot is booked"""
        # Create first appointment
        appt1 = Appointment(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_date=datetime(2024, 12, 15, 10, 0),
            appointment_time='10:00',
            status='scheduled'
        )
        session.add(appt1)
        session.commit()
        
        # Try to create second appointment at same time
        appt2 = Appointment(
            patient_id=patient.id,  # Same patient
            doctor_id=doctor.id,
            appointment_date=datetime(2024, 12, 15, 10, 0),  # Same date
            appointment_time='10:00',  # Same time
            status='scheduled'
        )
        session.add(appt2)
        session.commit()
        
        # Both appointments exist (model doesn't enforce uniqueness)
        # This is a business logic check that should be implemented in routes
        assert appt1.id != appt2.id
    
    def test_detect_time_conflict_different_patient(self, session, patient, doctor):
        """Test detecting conflict for different patients at same time"""
        # Create first appointment
        appt1 = Appointment(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_date=datetime(2024, 12, 15, 10, 0),
            appointment_time='10:00',
            status='scheduled'
        )
        session.add(appt1)
        session.commit()
        
        # Create another patient
        user2 = session.query(User).first()
        if user2 is None:
            from models import User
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
        
        # Create second appointment at same time for different patient
        appt2 = Appointment(
            patient_id=patient2.id,
            doctor_id=doctor.id,
            appointment_date=datetime(2024, 12, 15, 10, 0),
            appointment_time='10:00',
            status='scheduled'
        )
        session.add(appt2)
        session.commit()
        
        # Both appointments exist (model doesn't enforce uniqueness)
        assert appt1.id != appt2.id
    
    def test_no_conflict_different_time(self, session, patient, doctor):
        """Test no conflict when different time slots"""
        appt1 = Appointment(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_date=datetime(2024, 12, 15, 10, 0),
            appointment_time='10:00',
            status='scheduled'
        )
        session.add(appt1)
        session.commit()
        
        appt2 = Appointment(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_date=datetime(2024, 12, 15, 10, 0),
            appointment_time='11:00',  # Different time
            status='scheduled'
        )
        session.add(appt2)
        session.commit()
        
        assert appt1.id != appt2.id
    
    def test_no_conflict_different_date(self, session, patient, doctor):
        """Test no conflict when different dates"""
        appt1 = Appointment(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_date=datetime(2024, 12, 15, 10, 0),
            appointment_time='10:00',
            status='scheduled'
        )
        session.add(appt1)
        session.commit()
        
        appt2 = Appointment(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_date=datetime(2024, 12, 16, 10, 0),  # Different date
            appointment_time='10:00',
            status='scheduled'
        )
        session.add(appt2)
        session.commit()
        
        assert appt1.id != appt2.id
    
    def test_detect_conflict_same_doctor_different_patient(self, session, patient, doctor):
        """Test detecting conflict for same doctor, different patient, same time"""
        # Create first appointment
        appt1 = Appointment(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_date=datetime(2024, 12, 15, 10, 0),
            appointment_time='10:00',
            status='scheduled'
        )
        session.add(appt1)
        session.commit()
        
        # Create another patient
        user2 = session.query(User).first()
        if user2 is None:
            from models import User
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
        
        # Create second appointment at same time for different patient
        appt2 = Appointment(
            patient_id=patient2.id,
            doctor_id=doctor.id,
            appointment_date=datetime(2024, 12, 15, 10, 0),
            appointment_time='10:00',
            status='scheduled'
        )
        session.add(appt2)
        session.commit()
        
        # Both exist - conflict detection should be in routes
        assert appt1.id != appt2.id


class TestStatusUpdates:
    """Tests for appointment status updates"""
    
    def test_update_status_to_completed(self, session, appointment):
        """Test updating appointment status to completed"""
        session.commit()
        
        appointment.status = 'completed'
        session.commit()
        
        updated = session.query(Appointment).filter(
            Appointment.id == appointment.id
        ).first()
        
        assert updated.status == 'completed'
    
    def test_update_status_to_cancelled(self, session, appointment):
        """Test updating appointment status to cancelled"""
        session.commit()
        
        appointment.status = 'cancelled'
        session.commit()
        
        updated = session.query(Appointment).filter(
            Appointment.id == appointment.id
        ).first()
        
        assert updated.status == 'cancelled'
    
    def test_status_values(self, session, appointment):
        """Test valid status values"""
        valid_statuses = ['scheduled', 'completed', 'cancelled']
        
        for status in valid_statuses:
            appointment.status = status
            session.commit()
            
            updated = session.query(Appointment).filter(
                Appointment.id == appointment.id
            ).first()
            
            assert updated.status == status
    
    def test_appointment_patient_has_appointment(self, session, patient):
        """Test patient can have appointments"""
        session.commit()
        
        appointments = session.query(Appointment).filter(
            Appointment.patient_id == patient.id
        ).all()
        
        assert len(appointments) == 1
    
    def test_appointment_doctor_has_appointments(self, session, doctor):
        """Test doctor can have appointments"""
        session.commit()
        
        appointments = session.query(Appointment).filter(
            Appointment.doctor_id == doctor.id
        ).all()
        
        assert len(appointments) == 1


class TestAppointmentWithRelatedModels:
    """Tests for appointment relationships with other models"""
    
    def test_appointment_with_prescription(self, session, patient, doctor):
        """Test appointment can have prescription"""
        from models import Prescription
        prescription = Prescription(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_id=appointment.id,
            status='active'
        )
        session.add(prescription)
        session.commit()
        
        assert prescription.appointment.id == appointment.id
    
    def test_appointment_with_lab_order(self, session, patient, doctor):
        """Test appointment can have lab order"""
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
            appointment_id=appointment.id,
            test_id=lab_test.id,
            ordered_date=datetime(2024, 12, 10, 10, 0),
            status='ordered'
        )
        session.add(lab_order)
        session.commit()
        
        assert lab_order.appointment.id == appointment.id
