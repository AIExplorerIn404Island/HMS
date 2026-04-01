"""
Unit tests for billing, invoice generation, and payment flow
"""
import pytest
from datetime import datetime
from database import get_session
from models import Invoice, InvoiceItem, Patient, Doctor, Appointment


class TestInvoiceGeneration:
    """Tests for invoice generation"""
    
    def test_create_invoice(self, session, patient, doctor, appointment):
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
    
    def test_invoice_patient_relationship(self, session, patient, doctor):
        """Test invoice is linked to patient"""
        invoice = Invoice(
            patient_id=patient.id,
            doctor_id=doctor.id,
            total_amount=100.0,
            status='pending'
        )
        session.add(invoice)
        session.commit()
        
        assert invoice.patient.id == patient.id
    
    def test_invoice_doctor_relationship(self, session, patient, doctor):
        """Test invoice is linked to doctor"""
        invoice = Invoice(
            patient_id=patient.id,
            doctor_id=doctor.id,
            total_amount=100.0,
            status='pending'
        )
        session.add(invoice)
        session.commit()
        
        assert invoice.doctor.id == doctor.id
    
    def test_invoice_with_appointment(self, session, patient, doctor, appointment):
        """Test invoice can be linked to appointment"""
        invoice = Invoice(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_id=appointment.id,
            total_amount=150.0,
            status='pending'
        )
        session.add(invoice)
        session.commit()
        
        assert invoice.appointment.id == appointment.id
    
    def test_invoice_default_amount(self, session, patient, doctor):
        """Test invoice with default amount"""
        invoice = Invoice(
            patient_id=patient.id,
            doctor_id=doctor.id,
            status='pending'
        )
        session.add(invoice)
        session.commit()
        
        assert invoice.total_amount == 0.0  # Default amount
    
    def test_invoice_default_status(self, session, patient, doctor):
        """Test invoice has default status"""
        invoice = Invoice(
            patient_id=patient.id,
            doctor_id=doctor.id,
            total_amount=100.0
        )
        session.add(invoice)
        session.commit()
        
        assert invoice.status == 'pending'  # Default status


class TestInvoiceItems:
    """Tests for invoice items"""
    
    def test_create_invoice_item(self, session, invoice):
        """Test creating an invoice item"""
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
        assert item.description == 'Consultation fee'
    
    def test_invoice_item_calculation(self, session, invoice):
        """Test invoice item total calculation"""
        item = InvoiceItem(
            invoice_id=invoice.id,
            description='Medicine',
            quantity=2,
            unit_price=50.0,
            total=100.0
        )
        session.add(item)
        session.commit()
        
        assert item.total == 100.0
        assert item.quantity == 2
        assert item.unit_price == 50.0
    
    def test_multiple_invoice_items(self, session, invoice):
        """Test invoice can have multiple items"""
        item1 = InvoiceItem(
            invoice_id=invoice.id,
            description='Consultation fee',
            quantity=1,
            unit_price=100.0,
            total=100.0
        )
        item2 = InvoiceItem(
            invoice_id=invoice.id,
            description='Medicine',
            quantity=2,
            unit_price=50.0,
            total=100.0
        )
        
        session.add(item1)
        session.add(item2)
        session.commit()
        
        items = session.query(InvoiceItem).filter(
            InvoiceItem.invoice_id == invoice.id
        ).all()
        
        assert len(items) == 2
    
    def test_invoice_item_patient_relationship(self, session, patient, doctor):
        """Test invoice item is linked to patient through invoice"""
        invoice = Invoice(
            patient_id=patient.id,
            doctor_id=doctor.id,
            total_amount=100.0,
            status='pending'
        )
        session.add(invoice)
        session.commit()
        
        item = InvoiceItem(
            invoice_id=invoice.id,
            description='Consultation',
            quantity=1,
            unit_price=100.0,
            total=100.0
        )
        session.add(item)
        session.commit()
        
        assert item.invoice.patient.id == patient.id


class TestPaymentFlow:
    """Tests for payment flow"""
    
    def test_mark_invoice_paid(self, session, invoice):
        """Test marking invoice as paid"""
        session.commit()
        
        invoice.status = 'paid'
        invoice.payment_date = datetime(2024, 12, 15, 10, 0)
        session.commit()
        
        updated = session.query(Invoice).filter(
            Invoice.id == invoice.id
        ).first()
        
        assert updated.status == 'paid'
        assert updated.payment_date is not None
    
    def test_invoice_payment_date(self, session, invoice):
        """Test invoice payment date is set when paid"""
        session.commit()
        
        invoice.status = 'paid'
        invoice.payment_date = datetime(2024, 12, 15, 10, 0)
        session.commit()
        
        updated = session.query(Invoice).filter(
            Invoice.id == invoice.id
        ).first()
        
        assert updated.payment_date == datetime(2024, 12, 15, 10, 0)
    
    def test_invoice_status_values(self, session, invoice):
        """Test valid invoice status values"""
        valid_statuses = ['pending', 'paid']
        
        for status in valid_statuses:
            invoice.status = status
            session.commit()
            
            updated = session.query(Invoice).filter(
                Invoice.id == invoice.id
            ).first()
            
            assert updated.status == status
    
    def test_patient_has_invoices(self, session, patient, doctor):
        """Test patient can have invoices"""
        invoice = Invoice(
            patient_id=patient.id,
            doctor_id=doctor.id,
            total_amount=100.0,
            status='pending'
        )
        session.add(invoice)
        session.commit()
        
        patient_invoices = session.query(Invoice).filter(
            Invoice.patient_id == patient.id
        ).all()
        
        assert len(patient_invoices) == 1
    
    def test_doctor_has_invoices(self, session, doctor, patient):
        """Test doctor can have invoices"""
        invoice = Invoice(
            patient_id=patient.id,
            doctor_id=doctor.id,
            total_amount=100.0,
            status='pending'
        )
        session.add(invoice)
        session.commit()
        
        doctor_invoices = session.query(Invoice).filter(
            Invoice.doctor_id == doctor.id
        ).all()
        
        assert len(doctor_invoices) == 1


class TestInvoiceTotalAmount:
    """Tests for invoice total amount calculations"""
    
    def test_invoice_total_amount(self, session, patient, doctor):
        """Test invoice total amount"""
        invoice = Invoice(
            patient_id=patient.id,
            doctor_id=doctor.id,
            total_amount=250.50,
            status='pending'
        )
        session.add(invoice)
        session.commit()
        
        assert invoice.total_amount == 250.50
    
    def test_invoice_zero_amount(self, session, patient, doctor):
        """Test invoice with zero amount"""
        invoice = Invoice(
            patient_id=patient.id,
            doctor_id=doctor.id,
            total_amount=0.0,
            status='pending'
        )
        session.add(invoice)
        session.commit()
        
        assert invoice.total_amount == 0.0
    
    def test_invoice_negative_amount(self, session, patient, doctor):
        """Test invoice with negative amount (should be allowed in model)"""
        invoice = Invoice(
            patient_id=patient.id,
            doctor_id=doctor.id,
            total_amount=-50.0,
            status='pending'
        )
        session.add(invoice)
        session.commit()
        
        assert invoice.total_amount == -50.0


class TestInvoiceDeletion:
    """Tests for invoice deletion"""
    
    def test_delete_invoice(self, session, invoice):
        """Test deleting an invoice"""
        session.commit()
        
        session.delete(invoice)
        session.commit()
        
        deleted = session.query(Invoice).filter(
            Invoice.id == invoice.id
        ).first()
        
        assert deleted is None
    
    def test_delete_invoice_items_with_invoice(self, session, invoice):
        """Test that invoice items are deleted when invoice is deleted"""
        item = InvoiceItem(
            invoice_id=invoice.id,
            description='Test',
            quantity=1,
            unit_price=100.0,
            total=100.0
        )
        session.add(item)
        session.commit()
        
        # Delete invoice
        session.delete(invoice)
        session.commit()
        
        # Check invoice is gone
        invoice_gone = session.query(Invoice).filter(
            Invoice.id == invoice.id
        ).first()
        assert invoice_gone is None
        
        # Check item is also gone (cascade delete)
        item_gone = session.query(InvoiceItem).filter(
            InvoiceItem.id == item.id
        ).first()
        assert item_gone is None


class TestInvoiceWithAppointment:
    """Tests for invoice-appointment relationship"""
    
    def test_invoice_linked_to_appointment(self, session, patient, doctor, appointment):
        """Test invoice can be linked to appointment"""
        invoice = Invoice(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_id=appointment.id,
            total_amount=150.0,
            status='pending'
        )
        session.add(invoice)
        session.commit()
        
        assert invoice.appointment.id == appointment.id
    
    def test_appointment_has_invoice(self, session, patient, doctor, appointment):
        """Test appointment can have invoice"""
        invoice = Invoice(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_id=appointment.id,
            total_amount=150.0,
            status='pending'
        )
        session.add(invoice)
        session.commit()
        
        appointment_invoice = session.query(Invoice).filter(
            Invoice.appointment_id == appointment.id
        ).first()
        
        assert appointment_invoice is not None
