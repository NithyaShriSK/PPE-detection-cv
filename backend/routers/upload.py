from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from typing import List
import shutil
import os
import cv2
from datetime import datetime
from backend.models import Detection
from backend.database import get_database
from backend.detection import detection_service
from backend.repositories.detection_repository import DetectionRepository
from backend.repositories.worker_repository import WorkerRepository

router = APIRouter()


@router.post("/upload-image")
async def upload_image(file: UploadFile = File(...)):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")
    
    # Generate unique filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{timestamp}_{file.filename}"
    file_path = f"uploads/images/{filename}"
    
    # Save file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Run detection
    detections, annotated_image = detection_service.detect_image(file_path)
    workers = detection_service.group_detections_by_worker(detections)
    
    # Save annotated image
    annotated_filename = f"annotated_{filename}"
    annotated_path = f"uploads/images/{annotated_filename}"
    cv2.imwrite(annotated_path, annotated_image)
    
    # Calculate stats
    total_workers = len(workers)
    safe_workers = sum(1 for w in workers if w.safety_status.value == "safe")
    unsafe_workers = total_workers - safe_workers
    compliance_percentage = (safe_workers / total_workers * 100) if total_workers > 0 else 0
    
    # Create detection record
    detection = Detection(
        detection_type="image",
        source_path=file_path,
        total_workers=total_workers,
        safe_workers=safe_workers,
        unsafe_workers=unsafe_workers,
        compliance_percentage=compliance_percentage,
        workers=workers,
        annotated_image_path=annotated_path
    )
    
    # Save to database
    db = await get_database()
    detection_repo = DetectionRepository(db)
    worker_repo = WorkerRepository(db)
    
    detection_id = await detection_repo.create(detection)
    
    # Save/update workers
    for worker in workers:
        worker_data = {
            "worker_id": worker.worker_id,
            "compliance": worker.compliance.model_dump(),
            "compliance_score": worker.compliance_score,
            "safety_status": worker.safety_status.value,
            "risk_level": worker.risk_level.value,
            "recommendations": worker.recommendations,
            "image_path": annotated_path
        }
        await worker_repo.create_or_update(worker_data)
    
    return JSONResponse({
        "message": "Image processed successfully",
        "detection_id": detection_id,
        "file_path": file_path,
        "annotated_path": annotated_path,
        "total_workers": total_workers,
        "safe_workers": safe_workers,
        "unsafe_workers": unsafe_workers,
        "compliance_percentage": compliance_percentage,
        "workers": [w.model_dump() for w in workers]
    })


@router.post("/upload-video")
async def upload_video(file: UploadFile = File(...)):
    if not file.content_type.startswith("video/"):
        raise HTTPException(status_code=400, detail="File must be a video")
    
    # Generate unique filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{timestamp}_{file.filename}"
    file_path = f"uploads/videos/{filename}"
    
    # Save file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Process video (placeholder - will implement frame-by-frame processing)
    # For now, just return upload confirmation
    return JSONResponse({
        "message": "Video uploaded successfully. Processing will be implemented in next phase.",
        "file_path": file_path,
        "filename": filename
    })
