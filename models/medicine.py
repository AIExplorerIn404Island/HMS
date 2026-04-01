from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float
from sqlalchemy.orm import relationship
from .base import Base


class Medicine(Base):
    __tablename__ = 'medicines'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    batch_number = Column(String(50), nullable=True)
    expiry_date = Column(DateTime, nullable=True)
    price = Column(Float, nullable=False)
    stock_quantity = Column(Integer, nullable=False, default=0)
    category = Column(String(50), nullable=True)  # e.g., Antibiotic, Painkiller, etc.

    # Relationships
    prescription_items = relationship('PrescriptionItem', backref='medicine')
