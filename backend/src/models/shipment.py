"""Shipment model."""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from ..database import Base


class Shipment(Base):
    """Shipment entity representing shipment information for an order."""
    
    __tablename__ = "shipments"
    
    # Fields
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    order_id = Column(Integer, ForeignKey("orders.id"), unique=True, nullable=False, index=True)
    handler_name = Column(String(100), nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    
    # Relationships
    order = relationship("Order", back_populates="shipment")
    
    def __repr__(self):
        return f"<Shipment(id={self.id}, order_id={self.order_id}, handler='{self.handler_name}')>"
