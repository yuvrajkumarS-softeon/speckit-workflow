# Tasks: WMS Order Viewer Web App

**Input**: Design documents from `/specs/1-wms-order-viewer/`  
**Prerequisites**: plan.md ✅, spec.md ✅, research.md ✅, data-model.md ✅, contracts/ ✅

**Tests**: Tests are OPTIONAL in this implementation - focus is on functional delivery.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Web app**: `backend/src/`, `frontend/src/` at repository root
- Backend structure: `models/`, `schemas/`, `services/`, `api/`
- Frontend structure: `components/`, `hooks/`, `services/`, `types/`, `utils/`

---

## Phase 1: Setup (Shared Infrastructure) ✅ COMPLETE

**Purpose**: Project initialization and basic structure

- [X] T001 Create project root structure (backend/, frontend/, README.md, .gitignore)
- [X] T002 [P] Initialize Python backend with requirements.txt and requirements-dev.txt
- [X] T003 [P] Initialize Node.js frontend with package.json and TypeScript configuration
- [X] T004 [P] Configure backend linting (create backend/.env.example)
- [X] T005 [P] Configure frontend build tools (create frontend/vite.config.ts, tailwind.config.js, postcss.config.js)
- [X] T006 Create README.md with project overview and link to quickstart.md

---

## Phase 2: Foundational (Blocking Prerequisites) ✅ COMPLETE

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

### Backend Foundation

- [X] T007 Setup database connection in backend/src/database.py (SQLAlchemy engine, session factory, Base)
- [X] T008 [P] Create User model in backend/src/models/user.py (id, username, created_at, relationships)
- [X] T009 [P] Create Order model in backend/src/models/order.py (id, user_id, order_type, dates, status, relationships)
- [X] T010 [P] Create OrderItem model in backend/src/models/order_item.py (id, order_id, product_name, quantity)
- [X] T011 [P] Create Shipment model in backend/src/models/shipment.py (id, order_id, handler_name)
- [X] T012 Create models __init__.py in backend/src/models/__init__.py (export all models)
- [X] T013 Create Pydantic schemas in backend/src/schemas/orders.py (OrderItemSchema, OrderSchema, OrderListResponse, query params)
- [X] T014 Create FastAPI main application in backend/src/main.py (app initialization, CORS middleware setup for localhost:5173)
- [X] T015 Create database seed script in backend/scripts/seed_data.py (create 4 users, 28 orders with items and shipments per data-model.md)

### Frontend Foundation

- [X] T016 Create TypeScript interfaces in frontend/src/types/order.ts (Order, OrderItem, OrderListResponse)
- [X] T017 Create Axios API client in frontend/src/services/api.ts (base URL from env, getUserOrders function)
- [X] T018 Create main App component in frontend/src/App.tsx (React Query provider setup, layout structure)
- [X] T019 Create main entry point in frontend/src/main.tsx (React 18 render, import Tailwind CSS)
- [X] T020 Create HTML template in frontend/index.html (viewport meta, title)
- [X] T021 [P] Create LoadingSpinner component in frontend/src/components/LoadingSpinner.tsx (Tailwind spinner animation)
- [X] T022 [P] Create ErrorMessage component in frontend/src/components/ErrorMessage.tsx (error display with message prop)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Search and View User Orders (Priority: P1) ✅ COMPLETE 🎯 MVP

**Goal**: Enable warehouse staff to search for a username and view all associated orders with full details

**Independent Test**: Enter "john.doe" in search field, click Search, verify orders display with all required fields (order ID, type, products, dates, status, handler)

### Backend Implementation for User Story 1

- [X] T023 [US1] Create order service in backend/src/services/order_service.py (get_user_orders function with username lookup, status filtering, eager loading for items/shipment)
- [X] T024 [US1] Create API route handler in backend/src/api/orders.py (GET /users/{username}/orders endpoint, username validation, query param validation, call service layer)
- [X] T025 [US1] Register API router in backend/src/main.py (include orders router with /users prefix)
- [X] T026 [US1] Run seed script to populate database (python backend/scripts/seed_data.py)

### Frontend Implementation for User Story 1

- [X] T027 [P] [US1] Create React Query hook in frontend/src/hooks/useOrders.ts (useQuery with queryKey ['orders', username, status], call api.getUserOrders)
- [X] T028 [P] [US1] Create SearchBar component in frontend/src/components/SearchBar.tsx (username input, search button, validation for empty input, onSearch callback)
- [X] T029 [P] [US1] Create OrderCard component in frontend/src/components/OrderCard.tsx (display order details, products list formatted as "Name: Qty", dates, status badge, handler or "Not assigned")
- [X] T030 [US1] Create OrderList component in frontend/src/components/OrderList.tsx (map orders to OrderCard, handle empty state with "No orders found for user: {username}")
- [X] T031 [US1] Integrate components in frontend/src/App.tsx (SearchBar, useOrders hook, conditional rendering for loading/error/OrderList, refresh button)
- [X] T032 [US1] Style with Tailwind CSS in all US1 components (responsive grid, card shadows, status badges with color coding, mobile-first breakpoints)

**Checkpoint**: User Story 1 complete - Users can search and view orders with all required information

---

## Phase 4: User Story 2 - Filter Orders by Status (Priority: P2) ✅ COMPLETE

**Goal**: Enable filtering orders by status (pending, shipped, delivered) to prioritize work

**Independent Test**: Search for "john.doe", select "Pending" from status filter, verify only pending orders display

### Backend Enhancement for User Story 2

- [X] T033 [US2] Enhance order service in backend/src/services/order_service.py (implement status filtering logic in get_user_orders, handle "all" status)

### Frontend Implementation for User Story 2

- [X] T034 [P] [US2] Create StatusFilter component in frontend/src/components/StatusFilter.tsx (dropdown with All/Pending/Shipped/Delivered options, onChange callback, current selection display)
- [X] T035 [US2] Add status state management in frontend/src/App.tsx (useState for selected status, pass to useOrders hook and StatusFilter)
- [X] T036 [US2] Update useOrders hook in frontend/src/hooks/useOrders.ts (include status in queryKey and API call parameters)
- [X] T037 [US2] Persist filter state in frontend/src/App.tsx (maintain status filter when searching for different users per FR-012)
- [X] T038 [US2] Style StatusFilter in frontend/src/components/StatusFilter.tsx (Tailwind dropdown styling, hover states, focus states for accessibility)

**Checkpoint**: User Story 2 complete - Users can filter orders by status efficiently

---

## Phase 5: User Story 3 - Sort Orders by Date (Priority: P3) ✅ COMPLETE

**Goal**: Enable sorting orders by placement date or expected delivery date to identify time-sensitive orders

**Independent Test**: Display orders, click "Placement Date" header, verify orders sort oldest-to-newest, click again, verify newest-to-oldest

### Frontend Implementation for User Story 3

- [X] T039 [P] [US3] Create date formatting utility in frontend/src/utils/dateFormat.ts (format ISO strings to readable dates, handle invalid dates)
- [X] T040 [US3] Add sort state management in frontend/src/App.tsx (useState for sortField and sortDirection, pass to OrderList)
- [X] T041 [US3] Implement client-side sorting in frontend/src/components/OrderList.tsx (sort orders array by placement_date or expected_delivery_date, ascending/descending toggle)
- [X] T042 [US3] Add sortable column headers in frontend/src/components/OrderList.tsx (clickable "Placement Date" and "Expected Delivery" headers, sort direction indicator arrows)
- [X] T043 [US3] Apply date formatting in frontend/src/components/OrderCard.tsx (use dateFormat utility for readable date display)
- [X] T044 [US3] Ensure sort works with active filter in frontend/src/components/OrderList.tsx (sort filtered results, not full dataset)
- [X] T045 [US3] Style sortable headers in frontend/src/components/OrderList.tsx (Tailwind hover effect, cursor pointer, sort direction icons, keyboard accessible)

**Checkpoint**: User Story 3 complete - Users can sort orders by date fields with visual feedback

---

## Phase 6: Polish & Cross-Cutting Concerns ✅ COMPLETE

**Purpose**: Final touches, edge case handling, responsive design refinement, documentation

### Edge Case Handling

- [X] T046 Handle special characters in username search in frontend/src/components/SearchBar.tsx (validate against pattern ^[a-zA-Z0-9._-]+$ per data-model.md)
- [X] T047 Handle missing handler gracefully in frontend/src/components/OrderCard.tsx (display "Not assigned" when handler_name is null)
- [X] T048 Handle long product lists in frontend/src/components/OrderCard.tsx (scrollable or collapsible products section if >5 items)
- [X] T049 Handle empty search submission in frontend/src/components/SearchBar.tsx (disable search button or show validation message when input is empty/whitespace)
- [X] T050 Add backend error handling in backend/src/api/orders.py (try-catch for database errors, return 500 with detail message, handle 404 for user not found)

### Responsive Design

- [X] T051 Test and refine mobile layout in frontend/src/components/OrderList.tsx (switch from table to card layout on small screens <768px)
- [X] T052 Test and refine tablet layout in frontend/src/App.tsx (optimize spacing and grid for 768px-1024px breakpoints)
- [X] T053 Verify accessibility in all frontend components (keyboard navigation, ARIA labels, focus states, screen reader compatibility)

### Performance & UX

- [X] T054 Configure React Query defaults in frontend/src/App.tsx (set staleTime 5 minutes, cacheTime 10 minutes, refetchOnWindowFocus false)
- [X] T055 Add loading states for search in frontend/src/App.tsx (show LoadingSpinner during API call, disable search button while loading)
- [X] T056 Add error retry in frontend/src/hooks/useOrders.ts (configure React Query retry: 2 attempts with exponential backoff)
- [X] T057 Optimize OrderCard rendering in frontend/src/components/OrderCard.tsx (use React.memo to prevent unnecessary re-renders)

### Documentation

- [X] T058 Update README.md with links to quickstart.md, data-model.md, and contracts/api-spec.yaml
- [X] T059 Add inline code comments in backend/src/services/order_service.py (explain eager loading strategy, filtering logic)
- [X] T060 Add inline code comments in frontend/src/hooks/useOrders.ts (explain query key structure, caching strategy)

---

## Implementation Strategy

### MVP Delivery (Phase 1-3)

Complete Phases 1, 2, and 3 to deliver minimum viable product:
- ✅ Project setup and foundational models/API
- ✅ User Story 1: Search and view orders (core functionality)

**MVP delivers standalone value**: Warehouse staff can look up any user's orders immediately.

### Incremental Enhancements (Phase 4-5)

Add filtering and sorting as independent increments:
- Phase 4: Filter by status (workflow efficiency)
- Phase 5: Sort by date (time-based prioritization)

Each phase delivers additional value without breaking existing functionality.

### Final Polish (Phase 6)

Address edge cases, refine UX, ensure production-readiness.

---

## Dependency Graph

```
Setup (Phase 1) → Foundational (Phase 2) → User Story 1 (Phase 3) ✅ MVP
                                              ↓
                                         User Story 2 (Phase 4)
                                              ↓
                                         User Story 3 (Phase 5)
                                              ↓
                                         Polish (Phase 6)
```

**Critical Path**: T001-T006 (Setup) → T007-T022 (Foundation) → T023-T032 (US1) = MVP

**Story Dependencies**:
- User Story 2 depends on User Story 1 (builds on search/view functionality)
- User Story 3 depends on User Story 1 (sorts displayed orders)
- User Story 3 works with User Story 2 (sort filtered results)

**No Blocking Dependencies Between Stories**: Each story can be developed independently after Phase 2 foundation is complete, though US2 and US3 enhance US1 experience.

---

## Parallel Execution Opportunities

### Phase 2: Foundation (Maximum Parallelization)

**Backend Models** (all parallel after T007):
- T008 (User model) ‖ T009 (Order model) ‖ T010 (OrderItem model) ‖ T011 (Shipment model)

**Frontend Components** (parallel):
- T021 (LoadingSpinner) ‖ T022 (ErrorMessage)

### Phase 3: User Story 1

**Backend** (sequential - T023 → T024 → T025 → T026):
- Service must exist before API route
- Router registration requires route handler
- Seed script runs after all models exist

**Frontend Components** (all parallel after T027):
- T028 (SearchBar) ‖ T029 (OrderCard) ‖ T027 (useOrders hook)
- Then T030 (OrderList) → T031 (integrate in App) → T032 (styling)

### Phase 4: User Story 2

**Mostly parallel**:
- T034 (StatusFilter component) ‖ T036 (update useOrders)
- Then T035 (state management) → T037 (persist filter) → T038 (styling)

### Phase 5: User Story 3

**High parallelization**:
- T039 (date utility) ‖ T040 (sort state) can run in parallel
- Then T041-T045 in sequence (sorting logic → headers → formatting → integration → styling)

### Phase 6: Polish

**All edge case tasks can run in parallel**:
- T046 ‖ T047 ‖ T048 ‖ T049 ‖ T050

**Responsive design tasks sequential** (test one breakpoint at a time):
- T051 → T052 → T053

**Performance and docs can run in parallel**:
- T054 ‖ T055 ‖ T056 ‖ T057 ‖ T058 ‖ T059 ‖ T060

---

## Task Summary

**Total Tasks**: 60

**By Phase**:
- Phase 1 (Setup): 6 tasks
- Phase 2 (Foundation): 16 tasks (8 backend, 7 frontend, 1 checkpoint)
- Phase 3 (User Story 1 - P1): 10 tasks (4 backend, 6 frontend, 1 checkpoint)
- Phase 4 (User Story 2 - P2): 6 tasks (1 backend, 5 frontend, 1 checkpoint)
- Phase 5 (User Story 3 - P3): 7 tasks (all frontend, 1 checkpoint)
- Phase 6 (Polish): 15 tasks (5 edge cases, 3 responsive, 4 performance, 3 docs)

**By User Story**:
- User Story 1 (Search & View): 10 tasks
- User Story 2 (Filter Status): 6 tasks
- User Story 3 (Sort by Date): 7 tasks
- Foundation (prerequisite): 16 tasks
- Setup: 6 tasks
- Polish: 15 tasks

**Parallel Opportunities**: 25+ tasks can run in parallel (41% of total)

**MVP Task Count**: 32 tasks (Phases 1 + 2 + 3 = Setup + Foundation + User Story 1)

---

## Validation Checklist

✅ **All user stories covered**: US1 (10 tasks), US2 (6 tasks), US3 (7 tasks)  
✅ **All entities implemented**: User, Order, OrderItem, Shipment models created  
✅ **All API endpoints implemented**: GET /users/{username}/orders with filters  
✅ **All components designed**: SearchBar, OrderList, OrderCard, StatusFilter, LoadingSpinner, ErrorMessage  
✅ **Independent testability**: Each user story has checkpoint with test instructions  
✅ **Clear file paths**: Every task specifies exact file location  
✅ **Dependency tracking**: Dependency graph shows story completion order  
✅ **Parallel opportunities identified**: 25+ parallelizable tasks marked with [P]  
✅ **Incremental delivery**: MVP defined (Phases 1-3), followed by enhancements (4-5), then polish (6)

---

## Next Steps

1. Review tasks with stakeholders
2. Begin implementation with `/speckit.implement` command starting at T001
3. Complete MVP (Phases 1-3) first for early user feedback
4. Iterate with Phases 4-6 based on user testing results
