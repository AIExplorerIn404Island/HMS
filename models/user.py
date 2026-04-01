from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(80), nullable=False, unique=True)
    email = Column(String(120), nullable=False, unique=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False, default='patient')  # admin, doctor, staff, patient
    department_id = Column(Integer, ForeignKey('departments.id'), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=lambda: __import__('datetime').datetime.now())

    # Relationships
    department = relationship('Department', backref='users')
    doctor = relationship('Doctor', uselist=False, primaryjoin='Doctor.user_id == User.id')
    patient = relationship('Patient', uselist=False, primaryjoin='Patient.user_id == User.id')
