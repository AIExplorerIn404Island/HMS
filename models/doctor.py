from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float
from sqlalchemy.orm import relationship
from .base import Base


class Doctor(Base):
    __tablename__ = 'doctors'

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False, unique=True)
    specialization = Column(String(100), nullable=False)
    license_number = Column(String(50), nullable=True, unique=True)
    department_id = Column(Integer, ForeignKey('departments.id'), nullable=True)
    years_experience = Column(Integer, nullable=True)
    rating = Column(Float, nullable=True, default=0.0)
    created_at = Column(DateTime, default=lambda: __import__('datetime').datetime.now())

    # Relationships
    user = relationship('User', uselist=False, primaryjoin='Doctor.user_id == User.id')
    department = relationship('Department', foreign_keys=[department_id])
    appointments = relationship('Appointment', backref='doctor')
    invoices = relationship('Invoice', backref='doctor')
    prescriptions = relationship('Prescription', backref='doctor')
    lab_orders = relationship('LabOrder', backref='doctor')
    triage_records = relationship('TriageRecord', backref='doctor')
