"""FastAPI main application."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import os

from .database import init_db
from .schemas.orders import HealthResponse
from .api import orders

# Create FastAPI application
app = FastAPI(
    title="WMS Order Viewer API",
    description="REST API for Warehouse Management System Order Viewer",
    version="1.0.0",
)

# Configure CORS
allowed_origins = os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup_event():
    """Initialize database on startup."""
    init_db()


@app.get("/health", response_model=HealthResponse, tags=["system"])
async def health_check():
    """Health check endpoint."""
    return HealthResponse(
        status="healthy",
        timestamp=datetime.utcnow()
    )


# Register API routers
app.include_router(orders.router, prefix="/users", tags=["orders"])
