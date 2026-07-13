from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from backend.database import database
import os


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await database.connect()
    await database.create_indexes()
    
    # Create necessary directories
    os.makedirs("uploads/images", exist_ok=True)
    os.makedirs("uploads/videos", exist_ok=True)
    os.makedirs("reports", exist_ok=True)
    os.makedirs("models", exist_ok=True)
    
    yield
    
    # Shutdown
    await database.close()


app = FastAPI(
    title="SafeVision AI API",
    description="AI-Powered PPE Compliance Monitoring System",
    version="1.0.0",
    lifespan=lifespan
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {
        "message": "SafeVision AI API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


# Import routers
from backend.routers import upload, webcam, dashboard, history, settings, analytics, reports

# Include routers
app.include_router(upload.router, prefix="/api", tags=["upload"])
app.include_router(webcam.router, prefix="/api", tags=["webcam"])
app.include_router(dashboard.router, prefix="/api", tags=["dashboard"])
app.include_router(history.router, prefix="/api", tags=["history"])
app.include_router(settings.router, prefix="/api", tags=["settings"])
app.include_router(analytics.router, prefix="/api", tags=["analytics"])
app.include_router(reports.router, prefix="/api", tags=["reports"])
