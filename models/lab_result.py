from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Float
from sqlalchemy.orm import relationship
from .base import Base


class LabResult(Base):
    __tablename__ = 'lab_results'

    id = Column(Integer, primary_key=True, autoincrement=True)
    lab_order_id = Column(Integer, ForeignKey('lab_orders.id'), nullable=False)
    result_text = Column(Text, nullable=True)
    interpreted_by = Column(Integer, ForeignKey('doctors.id'), nullable=True)
    interpreted_date = Column(DateTime, nullable=True)
    status = Column(String(20), nullable=False, default='pending')  # pending, completed, reviewed

    # Relationships
    lab_order = relationship('LabOrder', backref='results')
    interpreted_by_doctor = relationship('Doctor', foreign_keys=[interpreted_by], backref='interpreted_results')
