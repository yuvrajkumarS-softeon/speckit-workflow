"""Pydantic schemas for API request/response validation."""
from pydantic import BaseModel, Field, field_validator
from typing import List, Optional
from datetime import datetime
from enum import Enum


class OrderStatus(str, Enum):
    """Order status enumeration."""
    PENDING = "pending"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    ALL = "all"  # For query parameter


class OrderItemSchema(BaseModel):
    """Schema for order item in API response."""
    product_name: str = Field(..., min_length=1, max_length=100, description="Name of the product")
    quantity: int = Field(..., ge=1, description="Number of units ordered")

    class Config:
        from_attributes = True


class OrderSchema(BaseModel):
    """Schema for order in API response."""
    id: int = Field(..., description="Unique order identifier")
    order_type: str = Field(..., description="Classification/type of the order")
    placement_date: datetime = Field(..., description="When the order was placed")
    expected_delivery_date: datetime = Field(..., description="Expected delivery date")
    status: str = Field(..., description="Current order status")
    items: List[OrderItemSchema] = Field(..., min_length=1, description="List of products in the order")
    handler_name: Optional[str] = Field(None, description="Name of warehouse staff assigned (null if unassigned)")

    class Config:
        from_attributes = True


class OrderListResponse(BaseModel):
    """Schema for paginated order list response."""
    orders: List[OrderSchema] = Field(..., description="List of orders for the user")
    total: int = Field(..., description="Total number of orders matching the query")
    page: int = Field(..., ge=1, description="Current page number (1-indexed)")
    limit: int = Field(..., ge=1, le=100, description="Number of orders per page")


class OrderQueryParams(BaseModel):
    """Schema for order query parameters validation."""
    status: str = Field("all", description="Filter by order status")
    page: int = Field(1, ge=1, description="Page number (1-indexed)")
    limit: int = Field(100, ge=1, le=100, description="Items per page")

    @field_validator("status")
    @classmethod
    def validate_status(cls, v: str) -> str:
        """Validate status is a valid enum value."""
        valid_statuses = ["all", "pending", "shipped", "delivered"]
        if v.lower() not in valid_statuses:
            raise ValueError(f"Invalid status value. Must be one of: {', '.join(valid_statuses)}")
        return v.lower()


class ErrorResponse(BaseModel):
    """Schema for error response."""
    detail: str = Field(..., description="Human-readable error message")


class HealthResponse(BaseModel):
    """Schema for health check response."""
    status: str = Field(..., description="API health status")
    timestamp: datetime = Field(..., description="Current server timestamp")
