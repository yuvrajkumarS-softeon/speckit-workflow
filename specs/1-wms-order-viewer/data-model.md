# Data Model: WMS Order Viewer Web App

**Feature**: WMS Order Viewer Web App  
**Date**: 2026-02-16  
**Purpose**: Define entities, relationships, fields, and validation rules for the application

## Entity Overview

The application uses four core entities with clear relationships:

```
User (1) ──< orders >── (N) Order (1) ──< order_items >── (N) OrderItem
                         Order (1) ──< shipment >── (0..1) Shipment
```

- One User has many Orders
- One Order has many OrderItems
- One Order has zero or one Shipment (optional handler assignment)

## Entity Definitions

### Entity: User

**Purpose**: Represents a customer or account holder who places orders

**Fields**:

| Field Name | Type | Constraints | Description |
|------------|------|-------------|-------------|
| id | Integer | Primary Key, Auto-increment | Unique identifier |
| username | String(50) | Unique, Not Null | User's login/identifier name |
| created_at | DateTime | Not Null, Default: NOW() | Account creation timestamp |

**Validation Rules**:
- `username`: Must match pattern `^[a-zA-Z0-9._-]+$` (alphanumeric, dot, underscore, hyphen only)
- `username`: Length 3-50 characters
- `username`: Case-sensitive unique constraint

**Relationships**:
- `orders`: One-to-Many with Order entity (cascade delete orders if user deleted)

**Indexes**:
- Primary index on `id`
- Unique index on `username` (for fast lookup by username)

**Sample Data**:
```json
{
  "id": 1,
  "username": "john.doe",
  "created_at": "2025-11-01T10:00:00"
}
```

---

### Entity: Order

**Purpose**: Represents a purchase or shipment request placed by a user

**Fields**:

| Field Name | Type | Constraints | Description |
|------------|------|-------------|-------------|
| id | Integer | Primary Key, Auto-increment | Unique order identifier |
| user_id | Integer | Foreign Key → User.id, Not Null | Owner of the order |
| order_type | String(50) | Not Null | Type/classification of order |
| placement_date | DateTime | Not Null | When order was placed |
| expected_delivery_date | DateTime | Not Null | Expected delivery date |
| status | String(20) | Not Null, Enum | Current order status |
| created_at | DateTime | Not Null, Default: NOW() | Record creation timestamp |

**Validation Rules**:
- `order_type`: One of ["Purchase Order", "Return Order", "Transfer Order", "Service Order"]
- `status`: Enum ["pending", "shipped", "delivered"] (lowercase canonical values)
- `expected_delivery_date`: Must be >= `placement_date`
- `placement_date`: Cannot be in the future (business rule: orders placed in past)
- `user_id`: Must reference valid User.id

**Relationships**:
- `user`: Many-to-One with User entity
- `order_items`: One-to-Many with OrderItem entity (cascade delete items if order deleted)
- `shipment`: One-to-Zero-or-One with Shipment entity (optional, cascade delete if order deleted)

**Indexes**:
- Primary index on `id`
- Foreign key index on `user_id` (for fast user order queries)
- Index on `status` (for filtering queries)
- Index on `placement_date` (for sorting queries)

**Sample Data**:
```json
{
  "id": 101,
  "user_id": 1,
  "order_type": "Purchase Order",
  "placement_date": "2026-01-15T09:30:00",
  "expected_delivery_date": "2026-02-20T17:00:00",
  "status": "shipped",
  "created_at": "2026-01-15T09:30:00"
}
```

---

### Entity: OrderItem

**Purpose**: Represents a product included in an order with its quantity

**Fields**:

| Field Name | Type | Constraints | Description |
|------------|------|-------------|-------------|
| id | Integer | Primary Key, Auto-increment | Unique item identifier |
| order_id | Integer | Foreign Key → Order.id, Not Null | Parent order |
| product_name | String(100) | Not Null | Name of the product |
| quantity | Integer | Not Null, > 0 | Number of units ordered |
| created_at | DateTime | Not Null, Default: NOW() | Record creation timestamp |

**Validation Rules**:
- `product_name`: Length 1-100 characters, non-empty after trimming
- `quantity`: Must be positive integer (>= 1)
- `order_id`: Must reference valid Order.id
- Unique constraint on (`order_id`, `product_name`) to prevent duplicate products in same order

**Relationships**:
- `order`: Many-to-One with Order entity

**Indexes**:
- Primary index on `id`
- Foreign key index on `order_id` (for fast order item queries)
- Composite unique index on (`order_id`, `product_name`)

**Sample Data**:
```json
{
  "id": 501,
  "order_id": 101,
  "product_name": "Laptop",
  "quantity": 2,
  "created_at": "2026-01-15T09:30:00"
},
{
  "id": 502,
  "order_id": 101,
  "product_name": "Mouse",
  "quantity": 5,
  "created_at": "2026-01-15T09:30:00"
}
```

---

### Entity: Shipment

**Purpose**: Represents shipment information for an order, including the assigned handler

**Fields**:

| Field Name | Type | Constraints | Description |
|------------|------|-------------|-------------|
| id | Integer | Primary Key, Auto-increment | Unique shipment identifier |
| order_id | Integer | Foreign Key → Order.id, Unique, Not Null | Associated order |
| handler_name | String(100) | Nullable | Warehouse staff assigned to shipment |
| created_at | DateTime | Not Null, Default: NOW() | Record creation timestamp |

**Validation Rules**:
- `handler_name`: If provided, length 1-100 characters, non-empty after trimming
- `handler_name`: Can be NULL (order placed but handler not yet assigned)
- `order_id`: Must reference valid Order.id, unique (one shipment per order max)

**Relationships**:
- `order`: One-to-One with Order entity

**Indexes**:
- Primary index on `id`
- Unique foreign key index on `order_id`

**Sample Data**:
```json
{
  "id": 301,
  "order_id": 101,
  "handler_name": "Michael Santos",
  "created_at": "2026-01-16T08:00:00"
}
```

**Edge Case**: Order without shipment (handler not assigned yet):
```json
// Order 102 exists but has no corresponding Shipment record
// Frontend must handle null handler_name gracefully
```

---

## Entity Relationships Diagram

```
┌──────────────┐
│    User      │
│──────────────│
│ id (PK)      │
│ username     │
│ created_at   │
└──────┬───────┘
       │ 1
       │
       │ N
┌──────▼───────────────────────┐
│         Order                │
│──────────────────────────────│
│ id (PK)                      │
│ user_id (FK)                 │
│ order_type                   │
│ placement_date               │
│ expected_delivery_date       │
│ status (pending/shipped/del.)│
│ created_at                   │
└──────┬───────────────────┬───┘
       │ 1                 │ 1
       │                   │
       │ N                 │ 0..1
┌──────▼───────────┐  ┌────▼─────────────┐
│   OrderItem      │  │    Shipment      │
│──────────────────│  │──────────────────│
│ id (PK)          │  │ id (PK)          │
│ order_id (FK)    │  │ order_id (FK,UQ) │
│ product_name     │  │ handler_name     │
│ quantity         │  │ created_at       │
│ created_at       │  └──────────────────┘
└──────────────────┘
```

---

## State Transitions

### Order Status Lifecycle

```
[pending] ──(assign handler & ship)──> [shipped] ──(customer receives)──> [delivered]

Note: No reverse transitions in this demo (no cancellations or returns tracking)
```

**Business Rules**:
- New orders always created with status "pending"
- Status changes must follow lifecycle direction (cannot go from shipped → pending)
- This demo implements read-only view (no status update API), so seed data includes all statuses

---

## Validation Summary

### Required Validations (Backend - Pydantic)

**User**:
- Username format: `^[a-zA-Z0-9._-]+$`
- Username length: 3-50 characters
- Username uniqueness (database constraint)

**Order**:
- Status enum: ["pending", "shipped", "delivered"]
- Order type from allowed list
- Expected delivery >= placement date
- Valid user_id reference

**OrderItem**:
- Quantity > 0
- Product name non-empty (after trim)
- Valid order_id reference

**Shipment**:
- Handler name non-empty if provided (after trim)
- Valid order_id reference (unique)

### Frontend Validations (TypeScript)

**Search Input**:
- Username non-empty before search
- Trim whitespace
- Display error if empty submission

**Display Validations**:
- Handle missing handler_name (display "Not assigned" or "—")
- Handle empty product list (should not occur with seed data)
- Handle invalid dates (fallback to raw string or "Invalid date")

---

## Demo Data Specification

### Seed Data Requirements

**Users** (4 total):
1. john.doe
2. jane.smith
3. bob.wilson
4. alice.chen

**Orders per User**: 7 orders each (28 total)

**Status Distribution** (across all orders):
- ~33% pending (9-10 orders)
- ~33% shipped (9-10 orders)
- ~34% delivered (10 orders)

**Order Types Distribution**:
- 60% Purchase Order
- 20% Return Order
- 15% Transfer Order
- 5% Service Order

**Products** (realistic WMS inventory):
- Laptop, Desktop Computer, Monitor, Keyboard, Mouse, Webcam
- Docking Station, USB-C Hub, HDMI Cable, Ethernet Cable
- Headset, Microphone, Speakers, External Hard Drive, SSD Drive
- Office Chair, Desk Lamp, Cable Management Kit

**Quantities**: Random 1-10 per product

**Products per Order**: Random 1-5 items

**Dates**:
- Placement dates: Random within last 90 days from current date
- Expected delivery: Placement date + random(5-21) days

**Handlers** (realistic names):
- Michael Santos, Sarah Johnson, David Kim, Emma Rodriguez
- ~80% of orders have assigned handler (shipment record exists)
- ~20% of orders have no handler yet (no shipment record)

---

## API Response Format

### Order Response Object

When fetching orders, the API returns a denormalized structure for frontend convenience:

```json
{
  "orders": [
    {
      "id": 101,
      "order_type": "Purchase Order",
      "placement_date": "2026-01-15T09:30:00",
      "expected_delivery_date": "2026-02-20T17:00:00",
      "status": "shipped",
      "items": [
        {
          "product_name": "Laptop",
          "quantity": 2
        },
        {
          "product_name": "Mouse",
          "quantity": 5
        }
      ],
      "handler_name": "Michael Santos"  // or null if unassigned
    }
  ],
  "total": 7,
  "page": 1,
  "limit": 100
}
```

**Denormalization Notes**:
- `items`: Array of {product_name, quantity} embedded in order (no item IDs exposed)
- `handler_name`: Directly in order object (fetched via join), null if no shipment
- `user_id`, `created_at`, shipment ID: Not included in response (internal only)

---

## Database Creation Script (SQLAlchemy Models)

The SQLAlchemy models implementing this data model will be located in:
- `backend/src/models/user.py`
- `backend/src/models/order.py`
- `backend/src/models/order_item.py`
- `backend/src/models/shipment.py`

Each model will include:
- Table name
- Column definitions with types and constraints
- Relationships using `relationship()` and `backref`
- `__repr__` for debugging

---

## Next Steps

1. ✅ Data model defined (this document)
2. → Generate API contract in `contracts/api-spec.yaml`
3. → Generate quickstart guide in `quickstart.md`
4. → Update agent context files
