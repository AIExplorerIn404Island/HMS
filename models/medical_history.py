from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base


class MedicalHistory(Base):
    __tablename__ = 'medical_history'

    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_id = Column(Integer, ForeignKey('patients.id'), nullable=False)
    chief_complaint = Column(String(500), nullable=True)
    symptoms = Column(Text, nullable=True)
    history_text = Column(Text, nullable=True)
    created_at = Column(DateTime, default=lambda: __import__('datetime').datetime.now())

    # Relationships
    patient = relationship('Patient', backref='medical_histories')
