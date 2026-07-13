from fastapi import APIRouter
from backend.models import DashboardStats
from backend.database import get_database
from backend.repositories.detection_repository import DetectionRepository
from backend.repositories.worker_repository import WorkerRepository
from datetime import datetime, timedelta
from typing import Dict

router = APIRouter()


@router.get("/dashboard", response_model=DashboardStats)
async def get_dashboard_stats():
    db = await get_database()
    detection_repo = DetectionRepository(db)
    worker_repo = WorkerRepository(db)
    
    # Get detection stats
    detection_stats = await detection_repo.get_stats()
    worker_stats = await worker_repo.get_stats()
    
    # Get today's violations
    today_detections = await detection_repo.get_today_detections()
    todays_violations = sum(d.get("unsafe_workers", 0) for d in today_detections)
    
    # Compliance percentage
    total_workers = detection_stats.get("total_workers", 0)
    safe_workers = detection_stats.get("safe_workers", 0)
    compliance_percentage = (safe_workers / total_workers * 100) if total_workers > 0 else 0
    
    # Detection accuracy (placeholder - will be calculated from ground truth)
    detection_accuracy = 95.0
    
    # Live detection status (placeholder - will be implemented with webcam)
    live_detection_status = False
    
    return DashboardStats(
        total_workers=worker_stats.get("total_workers", 0),
        safe_workers=worker_stats.get("safe_workers", 0),
        unsafe_workers=worker_stats.get("unsafe_workers", 0),
        todays_violations=todays_violations,
        compliance_percentage=round(compliance_percentage, 2),
        detection_accuracy=detection_accuracy,
        live_detection_status=live_detection_status
    )
