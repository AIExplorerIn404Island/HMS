from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import relationship
from .base import Base


class LabTest(Base):
    __tablename__ = 'lab_tests'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    price = Column(Float, nullable=False)
    turnaround_time = Column(Integer, nullable=True)  # in hours
    category = Column(String(50), nullable=True)  # e.g., Blood, Urine, X-Ray, etc.

    # Relationships
    lab_orders = relationship('LabOrder', backref='lab_test')
