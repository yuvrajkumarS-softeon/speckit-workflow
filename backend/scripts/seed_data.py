"""Database seed script - populates demo data for WMS Order Viewer."""
import sys
import os
from pathlib import Path

# Add backend root to path for imports
backend_root = Path(__file__).parent.parent
sys.path.insert(0, str(backend_root))

# Set environment for database
os.chdir(backend_root)

from datetime import datetime, timedelta
import random
from src.database import SessionLocal, init_db
from src.models import User, Order, OrderItem, Shipment, OrderStatus

# Demo data configuration
USERS = ["john.doe", "jane.smith", "bob.wilson", "alice.chen"]
ORDERS_PER_USER = 7

ORDER_TYPES = [
    ("Purchase Order", 0.60),
    ("Return Order", 0.20),
    ("Transfer Order", 0.15),
    ("Service Order", 0.05),
]

PRODUCTS = [
    "Laptop", "Desktop Computer", "Monitor", "Keyboard", "Mouse", "Webcam",
    "Docking Station", "USB-C Hub", "HDMI Cable", "Ethernet Cable",
    "Headset", "Microphone", "Speakers", "External Hard Drive", "SSD Drive",
    "Office Chair", "Desk Lamp", "Cable Management Kit"
]

HANDLERS = ["Michael Santos", "Sarah Johnson", "David Kim", "Emma Rodriguez"]

STATUSES = [
    (OrderStatus.PENDING, 0.33),
    (OrderStatus.SHIPPED, 0.33),
    (OrderStatus.DELIVERED, 0.34),
]


def weighted_choice(choices):
    """Select item from weighted choices [(item, weight), ...]."""
    total = sum(weight for _, weight in choices)
    r = random.random() * total
    cumulative = 0
    for item, weight in choices:
        cumulative += weight
        if r < cumulative:
            return item
    return choices[-1][0]


def generate_orders_for_user(user_id, order_count):
    """Generate demo orders for a user."""
    orders = []
    now = datetime.utcnow()
    
    for i in range(order_count):
        # Random placement date (last 90 days)
        days_ago = random.randint(1, 90)
        placement_date = now - timedelta(days=days_ago)
        
        # Expected delivery (5-21 days after placement)
        delivery_days = random.randint(5, 21)
        expected_delivery_date = placement_date + timedelta(days=delivery_days)
        
        # Select order type and status
        order_type = weighted_choice(ORDER_TYPES)
        status = weighted_choice(STATUSES)
        
        order = Order(
            user_id=user_id,
            order_type=order_type,
            placement_date=placement_date,
            expected_delivery_date=expected_delivery_date,
            status=status,
            created_at=placement_date,
        )
        orders.append(order)
    
    return orders


def generate_order_items(order_id):
    """Generate 1-5 random items for an order."""
    items_count = random.randint(1, 5)
    selected_products = random.sample(PRODUCTS, items_count)
    
    items = []
    for product_name in selected_products:
        quantity = random.randint(1, 10)
        item = OrderItem(
            order_id=order_id,
            product_name=product_name,
            quantity=quantity,
        )
        items.append(item)
    
    return items


def generate_shipment(order_id):
    """Generate shipment with 80% probability of having a handler."""
    if random.random() < 0.80:  # 80% have assigned handler
        handler_name = random.choice(HANDLERS)
        return Shipment(
            order_id=order_id,
            handler_name=handler_name,
        )
    else:  # 20% no handler assigned yet
        return Shipment(
            order_id=order_id,
            handler_name=None,
        )


def seed_database():
    """Populate database with demo data."""
    print("Initializing database...")
    init_db()
    
    db = SessionLocal()
    
    try:
        # Check if data already exists
        existing_users = db.query(User).count()
        if existing_users > 0:
            print(f"Database already contains {existing_users} users. Skipping seed.")
            print("To reseed, delete the database file and run again.")
            return
        
        print("Creating users...")
        users = []
        for username in USERS:
            user = User(username=username)
            db.add(user)
            users.append(user)
        
        db.commit()
        print(f"Created {len(users)} users")
        
        print("Creating orders...")
        total_orders = 0
        total_items = 0
        total_shipments = 0
        
        for user in users:
            orders = generate_orders_for_user(user.id, ORDERS_PER_USER)
            
            for order in orders:
                db.add(order)
                db.flush()  # Get order ID
                
                # Generate items
                items = generate_order_items(order.id)
                for item in items:
                    db.add(item)
                    total_items += 1
                
                # Generate shipment
                shipment = generate_shipment(order.id)
                db.add(shipment)
                total_shipments += 1
                
                total_orders += 1
        
        db.commit()
        
        print(f"\n✓ Seed complete!")
        print(f"  - Users: {len(users)}")
        print(f"  - Orders: {total_orders}")
        print(f"  - Order Items: {total_items}")
        print(f"  - Shipments: {total_shipments}")
        print(f"\nDemo users:")
        for username in USERS:
            user = db.query(User).filter(User.username == username).first()
            order_count = db.query(Order).filter(Order.user_id == user.id).count()
            print(f"  - {username}: {order_count} orders")
        
    except Exception as e:
        db.rollback()
        print(f"Error seeding database: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
