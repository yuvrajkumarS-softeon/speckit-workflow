# Implementation Plan: WMS Order Viewer Web App

**Branch**: `1-wms-order-viewer` | **Date**: 2026-02-16 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/1-wms-order-viewer/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command.

## Summary

The WMS Order Viewer is a full-stack web application enabling warehouse staff to search for user orders, view detailed order information, and filter/sort results. The primary workflow involves entering a username to retrieve all associated orders displayed in a table/card format with comprehensive details including products, dates, status, and shipment handlers. The technical approach uses a FastAPI backend with SQLite database accessed via SQLAlchemy ORM, and a React 18 + TypeScript frontend with Tailwind CSS for styling and React Query for efficient data fetching and caching. The system includes seeded demo data for 3-5 users with 5-10 orders each.

## Technical Context

**Language/Version**: Python 3.11+ (backend), Node.js 18+ with TypeScript 5.x (frontend)  
**Primary Dependencies**: FastAPI 0.104+, SQLAlchemy 2.0+, React 18, Vite 5.x, Tailwind CSS 3.x, Axios, React Query (TanStack Query) 5.x  
**Storage**: SQLite 3.x (local file database: `wms_orders.db`)  
**Testing**: pytest + pytest-asyncio (backend), Vitest + React Testing Library (frontend)  
**Target Platform**: Local development environment (Windows/Mac/Linux with Python 3.11+ and Node 18+)  
**Project Type**: Web application (frontend + backend architecture)  
**Performance Goals**: 
  - API response time <500ms for order queries (up to 100 orders)
  - Frontend render time <1 second for order lists
  - Smooth sorting/filtering with no perceptible lag (<100ms)  
**Constraints**: 
  - Local development only (no production deployment)
  - SQLite for simplicity (no PostgreSQL/MySQL setup required)
  - CORS enabled for local frontend-backend communication
  - Demo data only (no real user authentication)  
**Scale/Scope**: 
  - 3-5 demo users
  - 5-10 orders per user (30-50 total orders)
  - 1-10 product items per order
  - Single developer local setup

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Principle I: Template-First Development ✅ PASS

- **Requirement**: All artifacts originate from standardized templates
- **Assessment**: This plan follows plan-template.md; spec follows spec-template.md; all subsequent artifacts (research.md, data-model.md, contracts/, quickstart.md, tasks.md) will follow their respective templates
- **Status**: COMPLIANT

### Principle II: Specification-Driven Development ✅ PASS

- **Requirement**: No implementation without complete, approved specification
- **Assessment**: 
  - Specification complete with 3 prioritized user stories (P1, P2, P3)
  - All user stories have Given-When-Then acceptance scenarios
  - 15 functional requirements explicitly enumerated
  - No [NEEDS CLARIFICATION] markers in specification
  - Specification passed quality checklist validation
- **Status**: COMPLIANT

### Principle III: Modular Component Architecture ✅ PASS

- **Requirement**: Single-responsibility components with clear interfaces
- **Assessment**: 
  - Backend: Separation of models (data), services (business logic), API routes (interface)
  - Frontend: Component-based React architecture with separation of UI components, API service layer, and state management
  - Clear API contract boundary between frontend and backend (REST)
  - Database access isolated to SQLAlchemy ORM layer
- **Status**: COMPLIANT

### Principle IV: User Experience Priority ✅ PASS

- **Requirement**: Intuitive interfaces with loading states, error handling, accessibility
- **Assessment**:
  - Specification includes responsive design requirements (320px-1920px)
  - React Query provides automatic loading states and error handling
  - Tailwind CSS enables accessible styling with keyboard navigation support
  - Specification requires actionable error messages ("No orders found for user: X")
  - Quickstart.md will include clear setup instructions with demo data
- **Status**: COMPLIANT

### Principle V: Quality & Type Safety ✅ PASS

- **Requirement**: Type hints mandatory, comprehensive validation, error handling
- **Assessment**:
  - Python: Type hints in all functions (enforced by mypy in development)
  - TypeScript: Static typing throughout frontend
  - Input validation at API endpoints (username validation, query parameter validation)
  - Pydantic models for request/response validation on backend
  - Error handling with appropriate HTTP status codes and messages
- **Status**: COMPLIANT

**CONSTITUTION CHECK RESULT**: ✅ **ALL PRINCIPLES PASS** - No violations, no complexity justification required.

## Project Structure

### Documentation (this feature)

```text
specs/1-wms-order-viewer/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
│   └── api-spec.yaml    # OpenAPI 3.0 specification
├── checklists/          # Quality validation artifacts
│   └── requirements.md  # Specification quality checklist (completed)
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── __init__.py
│   ├── main.py                  # FastAPI application entry point, CORS config
│   ├── database.py              # SQLAlchemy engine, session management
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py              # User model (id, username)
│   │   ├── order.py             # Order model (id, user_id, type, dates, status)
│   │   ├── order_item.py        # OrderItem model (id, order_id, product_name, quantity)
│   │   └── shipment.py          # Shipment model (id, order_id, handler_name)
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── orders.py            # Pydantic schemas for request/response validation
│   ├── services/
│   │   ├── __init__.py
│   │   └── order_service.py     # Business logic: query orders, filtering, sorting
│   └── api/
│       ├── __init__.py
│       └── orders.py            # API route handlers
├── tests/
│   ├── __init__.py
│   ├── conftest.py              # Pytest fixtures (test database, client)
│   ├── test_models.py           # Unit tests for models
│   ├── test_services.py         # Unit tests for business logic
│   └── test_api.py              # Integration tests for API endpoints
├── scripts/
│   └── seed_data.py             # Script to populate database with demo data
├── requirements.txt             # Python dependencies
├── requirements-dev.txt         # Development dependencies (pytest, mypy, etc.)
└── .env.example                 # Environment configuration example

frontend/
├── src/
│   ├── main.tsx                 # Application entry point
│   ├── App.tsx                  # Root component with routing
│   ├── components/
│   │   ├── SearchBar.tsx        # Username search input with button
│   │   ├── OrderList.tsx        # Order table/card container
│   │   ├── OrderCard.tsx        # Individual order display component
│   │   ├── StatusFilter.tsx     # Filter dropdown for order status
│   │   ├── LoadingSpinner.tsx   # Loading state indicator
│   │   └── ErrorMessage.tsx     # Error display component
│   ├── services/
│   │   └── api.ts               # Axios API client, endpoint functions
│   ├── hooks/
│   │   └── useOrders.ts         # React Query hook for fetching/caching orders
│   ├── types/
│   │   └── order.ts             # TypeScript interfaces for Order, OrderItem, etc.
│   └── utils/
│       └── dateFormat.ts        # Date formatting utilities
├── tests/
│   ├── components/
│   │   └── OrderCard.test.tsx   # Component unit tests
│   └── services/
│       └── api.test.ts          # API service tests
├── public/
│   └── vite.svg                 # Vite logo (default)
├── index.html                   # HTML entry point
├── package.json                 # npm dependencies and scripts
├── tsconfig.json                # TypeScript configuration
├── vite.config.ts               # Vite build configuration
├── tailwind.config.js           # Tailwind CSS configuration
└── postcss.config.js            # PostCSS configuration for Tailwind

.gitignore                       # Ignore node_modules, __pycache__, .env, *.db
README.md                        # Project overview, setup instructions (links to quickstart.md)
```

**Structure Decision**: Selected Option 2 (Web application) with backend/ and frontend/ as top-level directories. This structure cleanly separates concerns, enables independent development/testing of each layer, and follows standard conventions for full-stack Python + React applications. The backend uses a layered architecture (models → services → API) promoting modularity and testability. The frontend uses component-based architecture with custom hooks and a dedicated API service layer.

## Complexity Tracking

> **No complexity violations to track** - all constitution principles pass without justification needed.

---

## Phase 0: Outline & Research

**Status**: To be generated in research.md

**Research Topics**:
1. FastAPI + SQLAlchemy best practices for REST API design
2. React Query patterns for server state management
3. Tailwind CSS responsive design conventions
4. SQLite schema design for relational order data
5. CORS configuration for local development (FastAPI + React/Vite)
6. Pytest strategies for async FastAPI testing
7. Vitest + React Testing Library setup for TypeScript

**Expected Decisions**:
- API pagination strategy (offset-based vs cursor-based)
- Frontend state management approach (React Query + React.useState)
- Error handling patterns (status codes, error response format)
- Date storage format (ISO 8601 strings in SQLite)
- Authentication stub approach (demo mode without real auth)

---

## Phase 1: Design & Contracts

**Status**: To be generated in data-model.md, contracts/api-spec.yaml, quickstart.md

**Deliverables**:
1. **data-model.md**: Entity definitions for User, Order, OrderItem, Shipment with fields, relationships, validation rules
2. **contracts/api-spec.yaml**: OpenAPI 3.0 specification for GET /users/{username}/orders endpoint with query parameters
3. **quickstart.md**: Step-by-step local setup instructions with dependency installation, database seeding, running frontend + backend

---

## Post-Design Constitution Check

*Re-evaluated after Phase 1 design (data model, contracts, quickstart)*

### Principle I: Template-First Development ✅ PASS

- **Re-assessment**: All Phase 1 artifacts follow their respective formats
  - `data-model.md`: Structured entity definitions with fields, relationships, validation
  - `contracts/api-spec.yaml`: OpenAPI 3.0 standard format
  - `quickstart.md`: Step-by-step setup guide with troubleshooting
- **Status**: COMPLIANT - Design artifacts maintain template consistency

### Principle II: Specification-Driven Development ✅ PASS

- **Re-assessment**: Design decisions trace directly to specification requirements
  - Data model entities map to "Key Entities" in spec (User, Order, OrderItem, Shipment)
  - API endpoints implement functional requirements (FR-001 through FR-015)
  - Quickstart setup enables testing of all user stories (P1, P2, P3)
- **Status**: COMPLIANT - Design implements specification faithfully

### Principle III: Modular Component Architecture ✅ PASS

- **Re-assessment**: Design reinforces modularity
  - Backend: 4 SQLAlchemy models with clear relationships, no circular dependencies
  - Service layer isolates business logic from API routes
  - Frontend: Component hierarchy defined (OrderCard, OrderList, SearchBar independent)
  - API contract defines clean REST interface boundary
- **Status**: COMPLIANT - Modular design maintained through detailed planning

### Principle IV: User Experience Priority ✅ PASS

- **Re-assessment**: UX considerations embedded in design
  - API response includes denormalized data (items embedded) to reduce frontend complexity
  - Loading/error states explicitly designed in React Query usage
  - Quickstart guide includes comprehensive troubleshooting section
  - Accessibility considered in Tailwind CSS responsive design patterns
- **Status**: COMPLIANT - UX prioritized in all design decisions

### Principle V: Quality & Type Safety ✅ PASS

- **Re-assessment**: Type safety enforced throughout design
  - Pydantic schemas defined for all API request/response validation
  - TypeScript interfaces specified for all frontend data structures
  - SQLAlchemy column types with constraints (unique, not null, foreign keys)
  - Input validation rules documented in data-model.md
- **Status**: COMPLIANT - Type safety and validation built into design

**POST-DESIGN CONSTITUTION CHECK RESULT**: ✅ **ALL PRINCIPLES PASS** - Design maintains compliance with all constitution principles. No rework required.

---

## Notes

- **Demo scope**: No production deployment considerations; focus on local development experience
- **Security**: Input validation for username (alphanumeric + allowed special chars) to prevent injection; XSS prevention via React's default escaping
- **Performance**: SQLite adequate for demo scale (30-50 orders); no indexing optimization needed initially
- **Testing strategy**: Backend unit tests for models/services, integration tests for API; Frontend component tests for UI, mock API in tests
- **Development workflow**: Run backend (uvicorn) on port 8000, frontend (Vite dev server) on port 5173, CORS allows localhost:5173 → localhost:8000
