"""
AIRMIND AI - FastAPI Main Application
Entry point for the backend server.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import os
from dotenv import load_dotenv

from app.database import engine, Base
from app.routers import cities, aqi, attribution, enforcement, citizen, simulator

# Load environment variables
load_dotenv()

# Get CORS origins from environment
CORS_ORIGINS = os.getenv(
    "CORS_ORIGINS",
    '["http://localhost:5173", "http://localhost:3000", "http://localhost:8000"]'
)

# Parse CORS origins (it's a JSON string)
import json
try:
    allowed_origins = json.loads(CORS_ORIGINS)
except (json.JSONDecodeError, TypeError):
    allowed_origins = ["http://localhost:5173", "http://localhost:3000"]


# Create database tables on startup
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown event handler."""
    # Startup
    print("🗄️  Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created/verified")
    yield
    # Shutdown
    print("🛑 Shutting down AIRMIND AI...")


# Create FastAPI application
app = FastAPI(
    title="AIRMIND AI",
    description="Air Quality Intelligence & Enforcement Platform",
    version="1.0.0",
    lifespan=lifespan,
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(cities.router, prefix="/api/cities", tags=["cities"])
app.include_router(aqi.router, prefix="/api/aqi", tags=["aqi"])
app.include_router(attribution.router, prefix="/api/attribution", tags=["attribution"])
app.include_router(enforcement.router, prefix="/api/enforcement", tags=["enforcement"])
app.include_router(citizen.router, prefix="/api/citizen", tags=["citizen"])
app.include_router(simulator.router, prefix="/api/simulator", tags=["simulator"])


# Health check endpoint
@app.get("/", tags=["health"])
def read_root():
    """Root endpoint with API information."""
    return {
        "status": "ok",
        "service": "AIRMIND AI",
        "version": "1.0.0",
        "environment": os.getenv("ENVIRONMENT", "development"),
        "api_docs": "/docs",
        "endpoints": {
            "cities": "/api/cities",
            "aqi": "/api/aqi",
            "attribution": "/api/attribution",
            "enforcement": "/api/enforcement",
            "citizen": "/api/citizen",
            "simulator": "/api/simulator",
        },
    }


@app.get("/health", tags=["health"])
def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "service": "AIRMIND AI Backend",
    }


# Exception handlers
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler."""
    return {
        "status": "error",
        "message": str(exc),
        "type": type(exc).__name__,
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level=os.getenv("LOG_LEVEL", "info").lower(),
    )
