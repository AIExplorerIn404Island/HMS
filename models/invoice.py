from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float, Text
from sqlalchemy.orm import relationship
from .base import Base


class Invoice(Base):
    __tablename__ = 'invoices'

    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_id = Column(Integer, ForeignKey('patients.id'), nullable=False)
    doctor_id = Column(Integer, ForeignKey('doctors.id'), nullable=False)
    appointment_id = Column(Integer, ForeignKey('appointments.id'), nullable=True)
    total_amount = Column(Float, nullable=False, default=0.0)
    status = Column(String(20), nullable=False, default='pending')  # pending, paid
    created_at = Column(DateTime, default=lambda: __import__('datetime').datetime.now())
    payment_date = Column(DateTime, nullable=True)

    # Relationships
    patient = relationship('Patient')
    doctor = relationship('Doctor', backref='invoices')
    appointment = relationship('Appointment', backref='invoice')
    items = relationship('InvoiceItem', backref='invoice')

    def __repr__(self):
        return f'<Invoice {self.id}: {self.total_amount} - {self.status}>'


class InvoiceItem(Base):
    __tablename__ = 'invoice_items'

    id = Column(Integer, primary_key=True, autoincrement=True)
    invoice_id = Column(Integer, ForeignKey('invoices.id'), nullable=False)
    description = Column(String(255), nullable=False)
    quantity = Column(Integer, nullable=False, default=1)
    unit_price = Column(Float, nullable=False)
    total = Column(Float, nullable=False)

    # Relationships
    invoice = relationship('Invoice', backref='items')
