from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float, Text
from sqlalchemy.orm import relationship
from .base import Base


class TriageRecord(Base):
    __tablename__ = 'triage_records'

    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_id = Column(Integer, ForeignKey('patients.id'), nullable=False)
    triage_date = Column(DateTime, default=lambda: __import__('datetime').datetime.now())
    triage_level = Column(Integer, nullable=False)  # 1-5 (1 = most urgent, 5 = least urgent)
    symptoms = Column(Text, nullable=True)
    bp = Column(String(10), nullable=True)  # Blood pressure
    pulse = Column(Integer, nullable=True)  # Heart rate
    temp = Column(Float, nullable=True)  # Temperature in Celsius
    sp02 = Column(Float, nullable=True)  # SpO2 percentage
    assigned_to = Column(Integer, ForeignKey('doctors.id'), nullable=True)
    status = Column(String(20), nullable=False, default='pending')  # pending, in_progress, completed

    # Relationships
    patient = relationship('Patient', backref='triage_records')
    assigned_doctor = relationship('Doctor', foreign_keys=[assigned_to], backref='assigned_triage')
