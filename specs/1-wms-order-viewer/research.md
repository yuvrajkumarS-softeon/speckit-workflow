# Research: WMS Order Viewer Web App

**Feature**: WMS Order Viewer Web App  
**Date**: 2026-02-16  
**Purpose**: Document key technology decisions, best practices, and patterns for implementation

## Technology Stack Decisions

### Decision 1: FastAPI + SQLAlchemy for Backend

**What was chosen**: FastAPI web framework with SQLAlchemy 2.0 ORM and SQLite database

**Rationale**:
- FastAPI provides automatic OpenAPI documentation, async support, and excellent type safety with Pydantic
- SQLAlchemy ORM simplifies database operations and provides type-safe query building
- SQLite requires no separate database server, perfect for local demo/development
- Python type hints throughout enable better IDE support and catch errors early

**Alternatives considered**:
- Flask + raw SQL: More manual work, no automatic API documentation
- Django + DRF: Heavier framework with more boilerplate than needed for this scope
- Express.js + Prisma: Would require Node.js for both frontend and backend, but less suitable for data-heavy operations

**Best practices**:
- Use Pydantic schemas to validate all API inputs/outputs
- Separate database session management from route handlers
- Use dependency injection for database sessions (`Depends(get_db)`)
- Enable CORS middleware with explicit allowed origins for security
- Structure as models → services → API layers for separation of concerns

### Decision 2: React 18 + TypeScript + Vite

**What was chosen**: React 18 with TypeScript, Vite as build tool, Tailwind CSS for styling

**Rationale**:
- React 18 provides modern hooks API and excellent component composition
- TypeScript adds compile-time type safety, catching errors before runtime
- Vite offers extremely fast hot module replacement (HMR) for better development experience
- Tailwind CSS enables rapid UI development with utility-first approach and built-in responsive design

**Alternatives considered**:
- Vue 3 + TypeScript: Less widespread in enterprise, smaller ecosystem
- Create React App: Slower build times, being deprecated by React team
- Angular: Much heavier framework with steeper learning curve
- Plain CSS/SCSS: More verbose than Tailwind, slower iteration

**Best practices**:
- Use functional components with hooks exclusively (no class components)
- Organize components by feature and responsibility
- Use TypeScript interfaces for all props and data structures
- Leverage Tailwind's responsive prefixes (sm:, md:, lg:) for mobile-first design
- Use Vite's environment variables for API base URL configuration

### Decision 3: React Query for Data Fetching

**What was chosen**: TanStack Query (React Query) 5.x for server state management

**Rationale**:
- Automatic caching reduces unnecessary API calls
- Built-in loading and error states eliminate boilerplate
- Automatic background refetching keeps data fresh
- Query invalidation makes refresh functionality trivial
- Eliminates need for global state management (Redux) for server data

**Alternatives considered**:
- Redux Toolkit Query: More complex setup, overkill for this simple use case
- SWR: Similar to React Query but less feature-rich
- Plain Axios with useState: Would require manual loading/error/caching logic
- Zustand + Axios: Mixing client and server state complicates architecture

**Best practices**:
- Use `useQuery` for GET operations with unique query keys
- Implement custom hook (`useOrders`) to encapsulate data fetching logic
- Configure default staleTime and cacheTime for optimal performance
- Use `refetch` from query result for refresh button functionality
- Handle loading and error states in components using query status

### Decision 4: API Design Pattern

**What was chosen**: RESTful API with single endpoint GET `/users/{username}/orders` with query parameters for filtering

**Rationale**:
- REST is simple, well-understood, and sufficient for this use case
- Query parameters enable flexible filtering (status) without route proliferation
- Username in path clearly indicates resource scoping
- Sorting handled client-side (low data volume makes this efficient)

**Alternatives considered**:
- GraphQL: Overkill for single entity queries, adds complexity
- Multiple endpoints (/pending-orders, /shipped-orders): Violates DRY, harder to maintain
- POST with filters in body: GET is more semantically correct for queries

**API Contract**:
```
GET /users/{username}/orders?status={pending|shipped|delivered|all}&page=1&limit=100
Response: { orders: [...], total: N, page: 1, limit: 100 }
```

**Best practices**:
- Use HTTP status codes correctly (200 OK, 404 Not Found, 400 Bad Request, 500 Internal Server Error)
- Return consistent error response format: `{ "detail": "Error message" }`
- Validate path parameters (username format)
- Validate query parameters with Pydantic models
- Include pagination metadata even if not initially used (future-proofing)

### Decision 5: Testing Strategy

**What was chosen**: 
- Backend: pytest with pytest-asyncio for async test support, separate test database
- Frontend: Vitest (Vite-native test runner) with React Testing Library

**Rationale**:
- pytest is Python standard with excellent async support and fixtures
- pytest-asyncio enables testing FastAPI's async routes naturally
- Vitest integrates seamlessly with Vite build configuration
- React Testing Library encourages testing user behavior over implementation details

**Alternatives considered**:
- Backend unittest: More verbose than pytest, weaker async support
- Jest for frontend: Slower than Vitest, requires additional Vite configuration
- Cypress/Playwright: E2E valuable but overkill for demo project scope

**Testing priorities**:
1. Backend API integration tests (full request → response flow)
2. Backend service layer unit tests (business logic)
3. Frontend component tests (OrderCard, SearchBar rendering)
4. API service mocking (MSW or manual mocks)

### Decision 6: Database Schema Design

**What was chosen**: Four normalized tables (users, orders, order_items, shipments) with foreign key relationships

**Rationale**:
- Normalization prevents data duplication (product names, handler names)
- Separate order_items table allows multiple products per order
- Shipment as separate entity allows null handler (edge case handling)
- Foreign keys enforce referential integrity

**Schema structure**:
```
users (id PK, username UNIQUE)
orders (id PK, user_id FK, order_type, placement_date, expected_delivery_date, status)
order_items (id PK, order_id FK, product_name, quantity)
shipments (id PK, order_id FK UNIQUE, handler_name)
```

**Best practices**:
- Use ISO 8601 date strings for SQLite date storage
- Create indexes on foreign keys (user_id, order_id)
- Use SQLAlchemy relationships for easy querying (order.order_items, order.shipment)
- Enum for status field (pending, shipped, delivered) ensures valid values
- Cascade delete rules (delete order → delete order_items, shipment)

### Decision 7: CORS Configuration for Local Development

**What was chosen**: FastAPI CORS middleware allowing `http://localhost:5173` origin

**Rationale**:
- Vite dev server runs on port 5173 by default
- Frontend needs to make requests to backend on port 8000 (different origin)
- Explicit allowed origins more secure than wildcard (`*`)
- Allow credentials false since no authentication in demo

**Configuration**:
```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)
```

**Best practices**:
- Never use `allow_origins=["*"]` in production
- Restrict allowed methods to those actually used
- Document CORS setup in quickstart.md for other developers

### Decision 8: Demo Data Generation

**What was chosen**: Python seed script (`backend/scripts/seed_data.py`) using Faker library

**Rationale**:
- Faker generates realistic names, dates, and product data
- Script can be re-run to reset database to known state
- Deterministic seeding (fixed random seed) ensures consistent demo data
- Easy to customize for demos (add more users, adjust order counts)

**Sample data requirements** (from spec):
- 3-5 demo users (will use 4: john.doe, jane.smith, bob.wilson, alice.chen)
- 5-10 orders per user (will use 7 per user = 28 total orders)
- Realistic WMS products: Laptop, Monitor, Mouse, Keyboard, Webcam, Docking Station, etc.
- Mixed statuses across orders (33% pending, 33% shipped, 34% delivered)
- Dates within last 3 months (placement) and next 2 weeks (expected delivery)

**Best practices**:
- Clear database before seeding to ensure clean state
- Use transaction for seed script (all-or-nothing)
- Log seeded user names for easy testing reference
- Include instructions in quickstart.md to run seed script

## Architecture Patterns

### Backend Layered Architecture

```
API Layer (routes)
    ↓ calls
Service Layer (business logic)
    ↓ uses
Data Access Layer (models + ORM)
    ↓ queries
Database (SQLite)
```

**Benefits**: 
- Business logic isolated from HTTP concerns
- Models reusable across services
- Easy to unit test each layer independently

### Frontend Component Hierarchy

```
App.tsx
  ↓ renders
  SearchBar.tsx (username input)
  StatusFilter.tsx (filter dropdown)
  OrderList.tsx (container)
    ↓ maps over
    OrderCard.tsx (individual order)
  LoadingSpinner.tsx (conditional)
  ErrorMessage.tsx (conditional)
```

**State management**:
- Server state: React Query (orders data)
- UI state: React.useState (current username, filter selection, sort direction)
- No global state needed (simple prop drilling sufficient)

## Performance Considerations

### Backend Performance

**Query optimization**:
- Use SQLAlchemy eager loading (`.joinedload()`) for order_items and shipment
- Avoid N+1 queries (one query per order for items)
- Return only requested fields (no need for full user object in response)

**Expected performance** (with demo data scale):
- Single user order query: <50ms (in-memory SQLite)
- Filtered query: <100ms (SQLite WHERE clause)
- Total API response time: <500ms (network overhead, serialization)

### Frontend Performance

**Rendering optimization**:
- React Query caching prevents unnecessary re-fetches
- Tailwind CSS purges unused styles (small bundle size)
- Vite code splitting for lazy loading (if needed)
- Virtual scrolling NOT needed (max 10 orders displayed)

**User experience**:
- Show loading spinner during fetch (React Query `isLoading`)
- Optimistic updates not needed (no write operations)
- Debounce refresh button (prevent rapid-fire clicks)

## Security Considerations

### Input Validation

**Backend**:
- Username validation: alphanumeric + hyphen/underscore/dot, max 50 chars
- Status parameter: enum validation (pending|shipped|delivered|all)
- SQL injection: prevented by SQLAlchemy parameterized queries

**Frontend**:
- XSS prevention: React escapes JSX content by default
- Form validation: trim whitespace, enforce max length
- API error handling: sanitize error messages before display

### Demo Mode Security

**Explicit non-requirements**:
- No authentication/authorization (demo only)
- No HTTPS (local development only)
- No rate limiting (local only)
- No audit logging (demo only)

**Documentation note**: Quickstart must clearly state "Not for production use"

## Development Workflow

### Local Setup Sequence

1. Clone repository
2. Backend setup:
   - Create Python virtual environment
   - Install dependencies (`pip install -r requirements.txt`)
   - Run database migrations (create tables)
   - Run seed script (populate demo data)
   - Start FastAPI server (`uvicorn src.main:app --reload`)
3. Frontend setup:
   - Install Node dependencies (`npm install`)
   - Configure API base URL (`.env.local`)
   - Start Vite dev server (`npm run dev`)
4. Access app at `http://localhost:5173`

### Development Commands

**Backend**:
- `uvicorn src.main:app --reload` - Start dev server with hot reload
- `pytest tests/ -v` - Run tests with verbose output
- `mypy src/` - Type checking
- `python scripts/seed_data.py` - Reseed database

**Frontend**:
- `npm run dev` - Start Vite dev server
- `npm run build` - Production build
- `npm run test` - Run Vitest tests
- `npm run lint` - TypeScript lint check

## Open Questions Resolved

All technical unknowns from plan.md Technical Context have been resolved:

1. ✅ **API pagination strategy**: Offset-based with page/limit query params (simple, sufficient for demo scale)
2. ✅ **Frontend state management**: React Query for server state + useState for UI state
3. ✅ **Error handling patterns**: HTTP status codes + consistent JSON error format `{ "detail": "..." }`
4. ✅ **Date storage format**: ISO 8601 strings in SQLite (e.g., "2026-02-16T14:30:00")
5. ✅ **Authentication stub**: No authentication; username in URL path is sufficient for demo

## Next Steps

Proceed to **Phase 1: Design & Contracts**:
1. ✅ Research complete (this document)
2. → Generate `data-model.md` with entity definitions, fields, relationships
3. → Generate `contracts/api-spec.yaml` with OpenAPI specification
4. → Generate `quickstart.md` with step-by-step setup instructions
