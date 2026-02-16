"""Order service - business logic for order operations."""
from sqlalchemy.orm import Session, joinedload
from typing import List, Optional
from ..models import User, Order, OrderStatus


def get_user_orders(
    db: Session,
    username: str,
    status: Optional[str] = None,
    page: int = 1,
    limit: int = 100,
) -> tuple[List[Order], int]:
    """
    Get all orders for a user with optional status filtering.
    
    This function performs eager loading of relationships to minimize database queries.
    Without eager loading, accessing order.order_items or order.shipment would trigger
    separate queries for each order (N+1 problem).
    
    Eager Loading Strategy:
    - Uses joinedload() to fetch related OrderItem and Shipment records in the same query
    - This results in a single JOIN query instead of N+1 separate queries
    - Critical for performance when fetching multiple orders
    
    Filtering Logic:
    - If status is None or 'all', returns all orders for the user
    - Otherwise, filters by the OrderStatus enum value
    - Validates status parameter and raises ValueError if invalid
    
    Args:
        db: Database session
        username: Username to query orders for
        status: Optional status filter ('all', 'pending', 'shipped', 'delivered')
        page: Page number (1-indexed)
        limit: Items per page
    
    Returns:
        Tuple of (orders list, total count)
    
    Raises:
        ValueError: If user not found or status is invalid
    """
    # Lookup user by username
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise ValueError(f"User '{username}' not found")
    
    # Build base query for user's orders
    query = db.query(Order).filter(Order.user_id == user.id)
    
    # Apply eager loading to prevent N+1 queries
    # joinedload generates a LEFT OUTER JOIN to fetch related data
    query = query.options(
        joinedload(Order.order_items),  # Fetch all items for each order
        joinedload(Order.shipment)       # Fetch shipment (if exists) for each order
    )
    
    # Apply status filter if provided and not 'all'
    if status and status.lower() != 'all':
        try:
            # Convert string status to enum for type safety
            status_enum = OrderStatus(status.lower())
            query = query.filter(Order.status == status_enum)
        except ValueError:
            raise ValueError(f"Invalid status value: {status}")
    
    # Get total count before pagination (for frontend pagination UI)
    total = query.count()
    
    # Apply pagination and sorting
    # Default sort: newest orders first (by placement_date descending)
    offset = (page - 1) * limit
    orders = query.order_by(Order.placement_date.desc()).offset(offset).limit(limit).all()
    
    return orders, total
