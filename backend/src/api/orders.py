"""Orders API routes."""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional

from ..database import get_db
from ..schemas.orders import OrderListResponse, OrderSchema, OrderItemSchema, ErrorResponse
from ..services.order_service import get_user_orders

router = APIRouter()


@router.get(
    "/{username}/orders",
    response_model=OrderListResponse,
    responses={
        400: {"model": ErrorResponse, "description": "Bad request - invalid parameters"},
        404: {"model": ErrorResponse, "description": "User not found"},
        500: {"model": ErrorResponse, "description": "Internal server error"},
    },
    summary="Get all orders for a specific user",
    description="Retrieves all orders associated with the specified username, with optional filtering by status",
)
async def get_user_orders_endpoint(
    username: str,
    status: Optional[str] = Query("all", description="Filter by order status"),
    page: int = Query(1, ge=1, description="Page number (1-indexed)"),
    limit: int = Query(100, ge=1, le=100, description="Items per page"),
    db: Session = Depends(get_db),
):
    """Get orders for a user with optional status filtering and pagination."""
    try:
        # Validate username format (basic validation)
        if not username or not username.strip():
            raise HTTPException(
                status_code=400,
                detail="Invalid username format. Username cannot be empty."
            )
        
        # Validate status parameter
        valid_statuses = ["all", "pending", "shipped", "delivered"]
        if status.lower() not in valid_statuses:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid status value. Must be one of: {', '.join(valid_statuses)}"
            )
        
        # Get orders from service
        orders, total = get_user_orders(db, username, status, page, limit)
        
        # Convert to response schema
        orders_response = []
        for order in orders:
            # Map items
            items = [
                OrderItemSchema(
                    product_name=item.product_name,
                    quantity=item.quantity
                )
                for item in order.order_items
            ]
            
            # Get handler name from shipment (if exists)
            handler_name = order.shipment.handler_name if order.shipment else None
            
            # Create order schema
            order_schema = OrderSchema(
                id=order.id,
                order_type=order.order_type,
                placement_date=order.placement_date,
                expected_delivery_date=order.expected_delivery_date,
                status=order.status.value,  # Convert enum to string
                items=items,
                handler_name=handler_name,
            )
            orders_response.append(order_schema)
        
        return OrderListResponse(
            orders=orders_response,
            total=total,
            page=page,
            limit=limit,
        )
    
    except ValueError as e:
        # User not found or invalid status
        error_msg = str(e)
        if "not found" in error_msg:
            raise HTTPException(status_code=404, detail=error_msg)
        else:
            raise HTTPException(status_code=400, detail=error_msg)
    
    except Exception as e:
        # Unexpected error
        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred. Please try again later."
        )
