from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from .base import Base


class Appointment(Base):
    __tablename__ = 'appointments'

    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_id = Column(Integer, ForeignKey('patients.id'), nullable=False)
    doctor_id = Column(Integer, ForeignKey('doctors.id'), nullable=False)
    appointment_date = Column(DateTime, nullable=False)
    appointment_time = Column(String(50), nullable=False)  # HH:MM format
    status = Column(String(20), nullable=False, default='scheduled')  # scheduled, completed, cancelled
    reason = Column(Text, nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=lambda: __import__('datetime').datetime.now())

    # Relationships
    patient = relationship('Patient')
    doctor = relationship('Doctor', backref='appointments')
    invoice = relationship('Invoice', backref='appointment')
    prescription = relationship('Prescription', backref='appointment')
    lab_order = relationship('LabOrder', backref='appointment')
