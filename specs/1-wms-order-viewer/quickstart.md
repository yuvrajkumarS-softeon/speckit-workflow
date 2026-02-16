# Quick Start Guide: WMS Order Viewer Web App

**Feature**: WMS Order Viewer Web App  
**Last Updated**: 2026-02-16  
**Time to Complete**: ~15 minutes for first-time setup

## Prerequisites

Before starting, ensure you have the following installed on your system:

### Required Software

- **Python 3.11 or higher** - [Download Python](https://www.python.org/downloads/)
  - Verify: `python --version` or `python3 --version`
- **Node.js 18 or higher** - [Download Node.js](https://nodejs.org/)
  - Verify: `node --version`
- **npm 9 or higher** (comes with Node.js)
  - Verify: `npm --version`
- **Git** (for cloning repository, optional if using downloaded source)
  - Verify: `git --version`

### System Requirements

- **OS**: Windows 10+, macOS 10.15+, or Linux (Ubuntu 20.04+)
- **RAM**: 4GB minimum (8GB recommended)
- **Disk Space**: 500MB free space
- **Browser**: Chrome 90+, Firefox 88+, Safari 14+, or Edge 90+

---

## Setup Instructions

### Step 1: Clone or Download Repository

```bash
# If using Git
git clone <repository-url>
cd <repository-name>

# If downloaded as ZIP
# Extract and navigate to the project directory
```

### Step 2: Backend Setup

#### 2.1 Navigate to Backend Directory

```bash
cd backend
```

#### 2.2 Create Python Virtual Environment

**On Windows:**
```powershell
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` prefix in your terminal prompt.

#### 2.3 Install Python Dependencies

```bash
pip install -r requirements.txt
```

**Expected packages**:
- FastAPI 0.104+
- SQLAlchemy 2.0+
- Uvicorn (ASGI server)
- Pydantic 2.x
- python-dotenv

#### 2.4 Create Environment Configuration (Optional)

```bash
# Copy example environment file
cp .env.example .env

# Edit .env if needed (default values should work for local development)
```

**Default configuration** (`.env.example`):
```env
DATABASE_URL=sqlite:///./wms_orders.db
CORS_ORIGINS=http://localhost:5173
```

#### 2.5 Initialize Database and Seed Demo Data

```bash
# Run database initialization and seed script
python scripts/seed_data.py
```

**Expected output**:
```
✅ Database created successfully
✅ Seeded 4 users
✅ Seeded 28 orders
✅ Seeded 89 order items
✅ Seeded 23 shipments

Demo users: john.doe, jane.smith, bob.wilson, alice.chen
```

#### 2.6 Start Backend Server

```bash
uvicorn src.main:app --reload
```

**Expected output**:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

**Verify backend is running**:
- Open browser to http://localhost:8000/docs
- You should see FastAPI automatic API documentation (Swagger UI)

✅ **Backend setup complete!** Leave this terminal running.

---

### Step 3: Frontend Setup

Open a **new terminal window/tab** (keep backend running).

#### 3.1 Navigate to Frontend Directory

```bash
# From repository root
cd frontend
```

#### 3.2 Install Node.js Dependencies

```bash
npm install
```

**Expected packages**:
- React 18.x
- TypeScript 5.x
- Vite 5.x
- Tailwind CSS 3.x
- Axios
- @tanstack/react-query (React Query 5.x)
- React Testing Library

This may take 2-3 minutes on first run.

#### 3.3 Create Environment Configuration

```bash
# Create .env.local file for local development
echo "VITE_API_BASE_URL=http://localhost:8000" > .env.local
```

**On Windows PowerShell**:
```powershell
"VITE_API_BASE_URL=http://localhost:8000" | Out-File -FilePath .env.local -Encoding utf8
```

#### 3.4 Start Frontend Development Server

```bash
npm run dev
```

**Expected output**:
```
  VITE v5.x.x  ready in 423 ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
  ➜  press h + enter to show help
```

✅ **Frontend setup complete!**

---

## Step 4: Access the Application

1. Open your browser to **http://localhost:5173**
2. You should see the WMS Order Viewer interface

---

## Using the Demo Application

### Demo User Accounts

The seed script created the following demo users with orders:

| Username | Number of Orders | Status Mix |
|----------|------------------|------------|
| john.doe | 7 orders | Mixed statuses |
| jane.smith | 7 orders | Mixed statuses |
| bob.wilson | 7 orders | Mixed statuses |
| alice.chen | 7 orders | Mixed statuses |

### Basic Workflow

1. **Search for Orders**:
   - Enter a username (e.g., `john.doe`) in the search field
   - Click "Search" button
   - Orders will display in a table/card list

2. **Filter by Status**:
   - Use the status dropdown to filter orders (All Statuses / Pending / Shipped / Delivered)
   - Filter persists when searching for different users

3. **Sort by Date**:
   - Click on "Placement Date" or "Expected Delivery" column headers to sort
   - Click again to toggle ascending/descending order

4. **Refresh Data**:
   - Click "Refresh" button to reload orders for the current user

### Sample Order Data

Each order includes:
- **Order ID**: Unique numeric identifier
- **Order Type**: Purchase Order, Return Order, Transfer Order, or Service Order
- **Products**: List of items with quantities (e.g., "Laptop: 2", "Mouse: 5")
- **Placement Date**: When the order was created
- **Expected Delivery**: When the order should arrive
- **Status**: pending, shipped, or delivered
- **Handler**: Warehouse staff assigned (may be "Not assigned" for some orders)

---

## Development Commands

### Backend Commands

From `backend/` directory with virtual environment activated:

```bash
# Start development server (with hot reload)
uvicorn src.main:app --reload

# Run tests
pytest tests/ -v

# Run tests with coverage
pytest tests/ --cov=src --cov-report=html

# Type checking
mypy src/

# Reseed database (clears and repopulates)
python scripts/seed_data.py

# Access interactive API documentation
# http://localhost:8000/docs (Swagger UI)
# http://localhost:8000/redoc (ReDoc)
```

### Frontend Commands

From `frontend/` directory:

```bash
# Start development server
npm run dev

# Run tests
npm run test

# Run tests in watch mode
npm run test:watch

# Build for production
npm run build

# Preview production build
npm run preview

# Lint TypeScript
npm run lint

# Format code
npm run format
```

---

## Troubleshooting

### Backend Issues

**Problem**: `ModuleNotFoundError: No module named 'fastapi'`
- **Solution**: Ensure virtual environment is activated and dependencies are installed
  ```bash
  # Activate venv
  source venv/bin/activate  # macOS/Linux
  venv\Scripts\activate     # Windows
  
  # Reinstall dependencies
  pip install -r requirements.txt
  ```

**Problem**: `sqlite3.OperationalError: unable to open database file`
- **Solution**: Ensure you have write permissions in the backend directory
  ```bash
  # Check permissions (macOS/Linux)
  ls -la wms_orders.db
  
  # Rerun seed script
  python scripts/seed_data.py
  ```

**Problem**: Backend starts but frontend gets CORS errors
- **Solution**: Verify CORS configuration in `backend/src/main.py` includes `http://localhost:5173`
  ```python
  allow_origins=["http://localhost:5173"]
  ```

### Frontend Issues

**Problem**: `npm install` fails with permission errors
- **Solution**: Try running without sudo or fix npm permissions
  ```bash
  # macOS/Linux: use nvm or fix npm permissions
  # Windows: run terminal as administrator
  ```

**Problem**: `VITE_API_BASE_URL is not defined`
- **Solution**: Create `.env.local` file in frontend directory:
  ```bash
  echo "VITE_API_BASE_URL=http://localhost:8000" > .env.local
  ```

**Problem**: `Cannot GET /users/{username}/orders` error
- **Solution**: Ensure backend is running on port 8000
  ```bash
  # In backend directory
  uvicorn src.main:app --reload
  ```

**Problem**: Orders not displaying after search
- **Solution**: 
  1. Check browser console for errors (F12 → Console tab)
  2. Verify backend is running (check http://localhost:8000/docs)
  3. Verify username exists (use one of the demo users: john.doe, jane.smith, bob.wilson, alice.chen)
  4. Check Network tab in browser DevTools to see API response

### General Issues

**Problem**: Port 8000 or 5173 already in use
- **Solution**: Kill the process using the port or use different ports
  ```bash
  # Find process using port (macOS/Linux)
  lsof -ti:8000 | xargs kill
  
  # Windows
  netstat -ano | findstr :8000
  taskkill /PID <PID> /F
  
  # Or start on different port
  uvicorn src.main:app --port 8001 --reload
  npm run dev -- --port 5174
  ```

---

## Resetting Demo Data

To reset the database to its initial state with fresh demo data:

```bash
# From backend directory with venv activated
rm wms_orders.db  # Delete existing database
python scripts/seed_data.py  # Recreate and seed
```

The backend server will automatically reload if using `--reload` flag.

---

## Project Architecture

```
Application Flow:

User Interface (React)
    ↓ HTTP requests (Axios)
API Layer (FastAPI)
    ↓ business logic
Service Layer (Python)
    ↓ ORM queries
Data Access (SQLAlchemy)
    ↓ SQL
Database (SQLite)
```

**Technology Stack**:
- **Backend**: FastAPI + SQLAlchemy ORM + SQLite
- **Frontend**: React 18 + TypeScript + Tailwind CSS
- **Data Fetching**: React Query (automatic caching, refetching)
- **Build Tool**: Vite (fast HMR)

---

## Next Steps

Once the application is running:

1. ✅ Explore the user interface with demo data
2. ✅ Test filtering and sorting functionality
3. → Review [data-model.md](data-model.md) to understand the database structure
4. → Review [contracts/api-spec.yaml](contracts/api-spec.yaml) for API details
5. → Read [plan.md](plan.md) for implementation planning
6. → Run tests to verify setup: `pytest tests/` (backend), `npm run test` (frontend)

---

## Production Deployment Note

⚠️ **Important**: This application is designed for **local development and demonstration only**.

For production deployment, consider:
- Replace SQLite with PostgreSQL or MySQL
- Add authentication and authorization
- Implement HTTPS/TLS
- Add rate limiting and API key management
- Enable production CORS configuration (specific origins only)
- Add monitoring and logging (structured logs)
- Implement database migrations (Alembic)
- Add CI/CD pipeline
- Configure environment-based settings
- Add API versioning

---

## Support

For issues or questions:
1. Check [Troubleshooting](#troubleshooting) section above
2. Review API documentation at http://localhost:8000/docs
3. Check browser console and network tab for errors
4. Verify both backend and frontend terminals are running without errors

---

## Quick Reference

**Demo Usernames**: `john.doe`, `jane.smith`, `bob.wilson`, `alice.chen`

**URLs**:
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Docs (Swagger): http://localhost:8000/docs
- API Docs (ReDoc): http://localhost:8000/redoc

**Default Ports**:
- Backend: 8000
- Frontend: 5173
