from fastapi import APIRouter
from backend.models import Detection
from backend.database import get_database
from backend.repositories.detection_repository import DetectionRepository
from datetime import datetime
from typing import List, Optional

router = APIRouter()


@router.get("/history")
async def get_detection_history(limit: int = 50, skip: int = 0):
    db = await get_database()
    detection_repo = DetectionRepository(db)
    
    detections = await detection_repo.get_all(limit=limit, skip=skip)
    return detections


@router.get("/history/{detection_id}")
async def get_detection_by_id(detection_id: str):
    db = await get_database()
    detection_repo = DetectionRepository(db)
    
    detection = await detection_repo.get_by_id(detection_id)
    
    if not detection:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Detection not found")
    
    return detection
