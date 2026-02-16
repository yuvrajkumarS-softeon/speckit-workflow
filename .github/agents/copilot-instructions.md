# SpecKit Development Guidelines

Auto-generated from all feature plans. Last updated: 2026-02-16

## Active Technologies

### Backend

- **Language**: Python 3.11+
- **Framework**: FastAPI 0.104+
- **ORM**: SQLAlchemy 2.0+
- **Database**: SQLite 3.x
- **Testing**: pytest, pytest-asyncio
- **Type Checking**: mypy
- **Validation**: Pydantic 2.x

### Frontend

- **Language**: TypeScript 5.x
- **Framework**: React 18
- **Build Tool**: Vite 5.x
- **Styling**: Tailwind CSS 3.x
- **HTTP Client**: Axios
- **State Management**: TanStack Query (React Query) 5.x
- **Testing**: Vitest, React Testing Library

### Infrastructure

- **ASGI Server**: Uvicorn
- **API Documentation**: OpenAPI 3.0 (automatic with FastAPI)
- **CORS**: FastAPI CORS middleware
- **Development**: Local development environment

## Project Structure

```text
backend/
├── src/
│   ├── main.py                  # FastAPI application entry point, CORS config
│   ├── database.py              # SQLAlchemy engine, session management
│   ├── models/                  # SQLAlchemy ORM models
│   ├── schemas/                 # Pydantic request/response schemas
│   ├── services/                # Business logic layer
│   └── api/                     # API route handlers
├── tests/
│   ├── conftest.py              # Pytest fixtures
│   ├── test_models.py           # Unit tests for models
│   ├── test_services.py         # Unit tests for services
│   └── test_api.py              # Integration tests for endpoints
├── scripts/
│   └── seed_data.py             # Database seeding script
├── requirements.txt             # Python dependencies
└── requirements-dev.txt         # Development dependencies

frontend/
├── src/
│   ├── main.tsx                 # Application entry point
│   ├── App.tsx                  # Root component
│   ├── components/              # React components
│   ├── services/                # API client (Axios)
│   ├── hooks/                   # Custom React hooks (React Query)
│   ├── types/                   # TypeScript interfaces
│   └── utils/                   # Utility functions
├── tests/
│   ├── components/              # Component tests
│   └── services/                # API service tests
├── package.json                 # npm dependencies
├── tsconfig.json                # TypeScript configuration
├── vite.config.ts               # Vite build configuration
├── tailwind.config.js           # Tailwind CSS configuration
└── postcss.config.js            # PostCSS configuration

.specify/                         # SpecKit workflow configuration
├── memory/
│   └── constitution.md          # Project governance
├── templates/                   # Document templates
└── scripts/                     # Workflow automation

specs/                            # Feature specifications and plans
└── [###-feature-name]/
    ├── spec.md                  # Feature specification
    ├── plan.md                  # Implementation plan
    ├── research.md              # Technology research
    ├── data-model.md            # Entity definitions
    ├── quickstart.md            # Setup guide
    ├── contracts/               # API contracts (OpenAPI)
    └── tasks.md                 # Task breakdown
```

## Commands

### Backend Commands

**Development**:
```bash
# From backend/ directory with virtualenv activated
uvicorn src.main:app --reload              # Start dev server with hot reload
python scripts/seed_data.py                # Seed database with demo data
```

**Testing**:
```bash
pytest tests/ -v                           # Run all tests verbosely
pytest tests/ --cov=src --cov-report=html  # Run tests with coverage
mypy src/                                  # Type checking
```

**Database**:
```bash
python scripts/seed_data.py                # Reset and seed database
```

### Frontend Commands

**Development**:
```bash
# From frontend/ directory
npm run dev                                # Start Vite dev server
npm run build                              # Production build
npm run preview                            # Preview production build
```

**Testing**:
```bash
npm run test                               # Run Vitest tests
npm run test:watch                         # Run tests in watch mode
npm run lint                               # TypeScript lint
npm run format                             # Format code
```

### SpecKit Workflow Commands

```bash
# From repository root
.specify/scripts/powershell/create-new-feature.ps1 "Feature description" -ShortName "feature-name"
# Creates feature branch and spec directory

# Run agents (from VS Code)
/speckit.clarify      # Refine requirements
/speckit.specify      # Generate feature spec
/speckit.plan         # Create implementation plan
/speckit.tasks        # Generate task breakdown
/speckit.implement    # Execute implementation
/speckit.checklist    # Quality validation
```

## Code Style

### Python (Backend)

**Type Hints**: Mandatory in all function signatures
```python
from typing import List, Optional
from pydantic import BaseModel

def get_orders(username: str, status: Optional[str] = None) -> List[Order]:
    """Retrieve orders with type-safe parameters and return value."""
    pass
```

**Pydantic Models**: Use for all request/response validation
```python
class OrderResponse(BaseModel):
    id: int
    order_type: str
    status: str
    items: List[OrderItem]
    handler_name: Optional[str] = None
```

**SQLAlchemy Models**: Use declarative base with relationships
```python
class Order(Base):
    __tablename__ = "orders"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")
```

**Async Routes**: Use async/await for FastAPI endpoints
```python
@router.get("/users/{username}/orders")
async def get_user_orders(
    username: str,
    status: Optional[str] = None,
    db: Session = Depends(get_db)
) -> OrderListResponse:
    pass
```

### TypeScript (Frontend)

**Interfaces**: Define all data structures
```typescript
interface Order {
  id: number;
  order_type: string;
  placement_date: string;
  expected_delivery_date: string;
  status: 'pending' | 'shipped' | 'delivered';
  items: OrderItem[];
  handler_name: string | null;
}
```

**React Components**: Use functional components with TypeScript
```typescript
interface OrderCardProps {
  order: Order;
  onRefresh?: () => void;
}

export const OrderCard: React.FC<OrderCardProps> = ({ order, onRefresh }) => {
  // Component implementation
};
```

**React Query**: Use for all API data fetching
```typescript
export const useOrders = (username: string, status?: string) => {
  return useQuery({
    queryKey: ['orders', username, status],
    queryFn: () => fetchOrders(username, status),
    enabled: !!username,
  });
};
```

**Tailwind CSS**: Use utility classes, mobile-first responsive design
```typescript
<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 p-4">
  <div className="bg-white rounded-lg shadow-md hover:shadow-lg transition-shadow">
    {/* Card content */}
  </div>
</div>
```

### General Guidelines

**Error Handling**: Comprehensive at all layers
```python
# Backend
try:
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail=f"Order {order_id} not found")
except SQLAlchemyError as e:
    logger.error(f"Database error: {e}")
    raise HTTPException(status_code=500, detail="Internal server error")
```

```typescript
// Frontend
const { data, error, isLoading } = useOrders(username);

if (error) {
  return <ErrorMessage message={error.message} />;
}
```

**Input Validation**: At API boundaries
```python
# Backend Pydantic validation
class OrderQueryParams(BaseModel):
    status: Optional[Literal["all", "pending", "shipped", "delivered"]] = "all"
    page: int = Field(default=1, ge=1)
    limit: int = Field(default=100, ge=1, le=100)
```

**Separation of Concerns**: Layered architecture
- API routes call services, not models directly
- Services contain business logic
- Models are data definitions only
- Components are presentational or container (not both)

## Recent Changes

### Feature 1: WMS Order Viewer Web App (2026-02-16)

**Technologies Added**:
- FastAPI + SQLAlchemy + SQLite backend stack
- React 18 + TypeScript + Tailwind CSS frontend stack
- React Query for server state management
- Vite for frontend build tooling

**Architecture Decisions**:
- Full-stack web application (backend/ + frontend/)
- RESTful API with OpenAPI 3.0 documentation
- SQLite for local development (no external database)
- CORS-enabled for localhost development
- Layered backend (models → services → API)
- Component-based frontend with custom hooks

**Key Files Created**:
- Backend: `src/main.py`, `src/models/`, `src/services/`, `src/api/`
- Frontend: `src/components/`, `src/hooks/useOrders.ts`, `src/services/api.ts`
- Database seed script: `backend/scripts/seed_data.py`
- API contract: `specs/1-wms-order-viewer/contracts/api-spec.yaml`

<!-- MANUAL ADDITIONS START -->
<!-- MANUAL ADDITIONS END -->
