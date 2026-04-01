from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from .base import Base


class Department(Base):
    __tablename__ = 'departments'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    head_doctor_id = Column(Integer, ForeignKey('doctors.id'), nullable=True)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=lambda: __import__('datetime').datetime.now())

    # Relationships
    head_doctor = relationship('Doctor', foreign_keys=[head_doctor_id])
    doctors = relationship('Doctor', foreign_keys='Doctor.department_id', back_populates='department')
