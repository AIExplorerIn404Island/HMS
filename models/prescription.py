from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base


class Prescription(Base):
    __tablename__ = 'prescriptions'

    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_id = Column(Integer, ForeignKey('patients.id'), nullable=False)
    doctor_id = Column(Integer, ForeignKey('doctors.id'), nullable=False)
    appointment_id = Column(Integer, ForeignKey('appointments.id'), nullable=True)
    created_at = Column(DateTime, default=lambda: __import__('datetime').datetime.now())
    status = Column(String(20), nullable=False, default='active')  # active, completed, cancelled

    # Relationships
    patient = relationship('Patient', backref='prescriptions')
    doctor = relationship('Doctor', backref='prescriptions')
    appointment = relationship('Appointment', backref='prescription')
    items = relationship('PrescriptionItem', backref='prescription')

    def __repr__(self):
        return f'<Prescription {self.id}: {self.status}>'


class PrescriptionItem(Base):
    __tablename__ = 'prescription_items'

    id = Column(Integer, primary_key=True, autoincrement=True)
    prescription_id = Column(Integer, ForeignKey('prescriptions.id'), nullable=False)
    medicine_id = Column(Integer, ForeignKey('medicines.id'), nullable=False)
    dosage = Column(String(50), nullable=True)  # e.g., 500mg
    frequency = Column(String(50), nullable=True)  # e.g., 3 times daily
    duration = Column(String(50), nullable=True)  # e.g., 7 days

    # Relationships
    prescription = relationship('Prescription', backref='items')
    medicine = relationship('Medicine', backref='prescription_items')
