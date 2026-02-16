"""OrderItem model."""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from datetime import datetime
from ..database import Base


class OrderItem(Base):
    """OrderItem entity representing a product included in an order."""
    
    __tablename__ = "order_items"
    
    # Fields
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False, index=True)
    product_name = Column(String(100), nullable=False)
    quantity = Column(Integer, nullable=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    
    # Relationships
    order = relationship("Order", back_populates="order_items")
    
    # Constraints
    __table_args__ = (
        UniqueConstraint('order_id', 'product_name', name='uq_order_product'),
    )
    
    def __repr__(self):
        return f"<OrderItem(id={self.id}, order_id={self.order_id}, product='{self.product_name}', qty={self.quantity})>"
