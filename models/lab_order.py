from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float
from sqlalchemy.orm import relationship
from .base import Base


class LabOrder(Base):
    __tablename__ = 'lab_orders'

    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_id = Column(Integer, ForeignKey('patients.id'), nullable=False)
    doctor_id = Column(Integer, ForeignKey('doctors.id'), nullable=False)
    appointment_id = Column(Integer, ForeignKey('appointments.id'), nullable=True)
    test_id = Column(Integer, ForeignKey('lab_tests.id'), nullable=False)
    ordered_date = Column(DateTime, default=lambda: __import__('datetime').datetime.now())
    status = Column(String(20), nullable=False, default='ordered')  # ordered, completed, pending

    # Relationships
    patient = relationship('Patient', backref='lab_orders')
    doctor = relationship('Doctor', backref='lab_orders')
    appointment = relationship('Appointment', backref='lab_order')
    lab_test = relationship('LabTest', backref='lab_orders')
    result = relationship('LabResult', backref='lab_order')
