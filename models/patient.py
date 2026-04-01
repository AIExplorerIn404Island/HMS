from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base


class Patient(Base):
    __tablename__ = 'patients'

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False, unique=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    date_of_birth = Column(String(10), nullable=True)  # YYYY-MM-DD format
    gender = Column(String(10), nullable=True)  # M, F, O
    phone = Column(String(20), nullable=True)
    email = Column(String(120), nullable=True, unique=True)
    address = Column(String(500), nullable=True)
    blood_group = Column(String(5), nullable=True)  # A+, A-, B+, B-, AB+, AB-, O+, O-
    emergency_contact = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=lambda: __import__('datetime').datetime.now())

    # Relationships
    user = relationship('User', uselist=False, primaryjoin='Patient.user_id == User.id')
    medical_history = relationship('MedicalHistory')
    appointments = relationship('Appointment')
    invoices = relationship('Invoice')
    prescriptions = relationship('Prescription')
    lab_orders = relationship('LabOrder')
    triage_records = relationship('TriageRecord')
