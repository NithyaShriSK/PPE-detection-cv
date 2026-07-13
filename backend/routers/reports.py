from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from backend.models import ReportRequest, ReportData
from backend.database import get_database
from backend.reports import report_service
from backend.repositories.detection_repository import DetectionRepository
from datetime import datetime
import os

router = APIRouter()


@router.post("/reports/generate-pdf")
async def generate_pdf_report(request: ReportRequest):
    db = await get_database()
    detection_repo = DetectionRepository(db)
    
    # Get detections for the date range
    start_date = request.start_date or datetime.utcnow().replace(day=1)
    end_date = request.end_date or datetime.utcnow()
    
    detections = await detection_repo.get_by_date_range(start_date, end_date)
    
    if not detections:
        raise HTTPException(status_code=404, detail="No detections found for the specified date range")
    
    # Calculate report data
    total_workers = sum(d.get("total_workers", 0) for d in detections)
    safe_workers = sum(d.get("safe_workers", 0) for d in detections)
    unsafe_workers = sum(d.get("unsafe_workers", 0) for d in detections)
    compliance_percentage = (safe_workers / total_workers * 100) if total_workers > 0 else 0
    
    # Violation summary
    violation_summary = {
        "helmet": 0,
        "vest": 0,
        "mask": 0,
        "gloves": 0,
        "goggles": 0
    }
    
    worker_summary = []
    for detection in detections:
        for worker in detection.get("workers", []):
            worker_summary.append({
                "worker_id": worker.get("worker_id"),
                "compliance_score": worker.get("compliance_score"),
                "safety_status": worker.get("safety_status"),
                "risk_level": worker.get("risk_level"),
                "compliance": worker.get("compliance", {})
            })
            
            compliance = worker.get("compliance", {})
            if not compliance.get("helmet", False):
                violation_summary["helmet"] += 1
            if not compliance.get("vest", False):
                violation_summary["vest"] += 1
            if not compliance.get("mask", False):
                violation_summary["mask"] += 1
            if not compliance.get("gloves", False):
                violation_summary["gloves"] += 1
            if not compliance.get("goggles", False):
                violation_summary["goggles"] += 1
    
    # Generate recommendations
    recommendations = []
    if violation_summary["helmet"] > 0:
        recommendations.append(f"Provide safety helmets to {violations_summary['helmet']} workers")
    if violation_summary["vest"] > 0:
        recommendations.append(f"Ensure {violation_summary['vest']} workers wear safety vests")
    if violation_summary["mask"] > 0:
        recommendations.append(f"Require face masks for {violation_summary['mask']} workers")
    if violation_summary["gloves"] > 0:
        recommendations.append(f"Provide safety gloves to {violation_summary['gloves']} workers")
    if violation_summary["goggles"] > 0:
        recommendations.append(f"Require safety goggles for {violation_summary['goggles']} workers")
    
    # Create report data
    report_data = ReportData(
        company_name=request.company_name,
        date=datetime.utcnow().strftime("%Y-%m-%d"),
        compliance_percentage=round(compliance_percentage, 2),
        violation_summary=violation_summary,
        worker_summary=worker_summary,
        recommendations=recommendations
    )
    
    # Generate PDF
    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    filename = f"report_{timestamp}.pdf"
    output_path = f"reports/{filename}"
    
    os.makedirs("reports", exist_ok=True)
    report_service.generate_pdf_report(report_data, output_path)
    
    return {
        "message": "Report generated successfully",
        "filename": filename,
        "download_url": f"/api/reports/download/{filename}"
    }


@router.post("/reports/generate-csv")
async def generate_csv_report(request: ReportRequest):
    db = await get_database()
    detection_repo = DetectionRepository(db)
    
    # Get detections for the date range
    start_date = request.start_date or datetime.utcnow().replace(day=1)
    end_date = request.end_date or datetime.utcnow()
    
    detections = await detection_repo.get_by_date_range(start_date, end_date)
    
    if not detections:
        raise HTTPException(status_code=404, detail="No detections found for the specified date range")
    
    # Calculate report data (same as PDF)
    total_workers = sum(d.get("total_workers", 0) for d in detections)
    safe_workers = sum(d.get("safe_workers", 0) for d in detections)
    unsafe_workers = sum(d.get("unsafe_workers", 0) for d in detections)
    compliance_percentage = (safe_workers / total_workers * 100) if total_workers > 0 else 0
    
    violation_summary = {
        "helmet": 0,
        "vest": 0,
        "mask": 0,
        "gloves": 0,
        "goggles": 0
    }
    
    worker_summary = []
    for detection in detections:
        for worker in detection.get("workers", []):
            worker_summary.append({
                "worker_id": worker.get("worker_id"),
                "compliance_score": worker.get("compliance_score"),
                "safety_status": worker.get("safety_status"),
                "risk_level": worker.get("risk_level"),
                "compliance": worker.get("compliance", {})
            })
            
            compliance = worker.get("compliance", {})
            if not compliance.get("helmet", False):
                violation_summary["helmet"] += 1
            if not compliance.get("vest", False):
                violation_summary["vest"] += 1
            if not compliance.get("mask", False):
                violation_summary["mask"] += 1
            if not compliance.get("gloves", False):
                violation_summary["gloves"] += 1
            if not compliance.get("goggles", False):
                violation_summary["goggles"] += 1
    
    recommendations = []
    if violation_summary["helmet"] > 0:
        recommendations.append(f"Provide safety helmets to {violation_summary['helmet']} workers")
    if violation_summary["vest"] > 0:
        recommendations.append(f"Ensure {violation_summary['vest']} workers wear safety vests")
    
    report_data = ReportData(
        company_name=request.company_name,
        date=datetime.utcnow().strftime("%Y-%m-%d"),
        compliance_percentage=round(compliance_percentage, 2),
        violation_summary=violation_summary,
        worker_summary=worker_summary,
        recommendations=recommendations
    )
    
    # Generate CSV
    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    filename = f"report_{timestamp}.csv"
    output_path = f"reports/{filename}"
    
    os.makedirs("reports", exist_ok=True)
    report_service.generate_csv_report(report_data, output_path)
    
    return {
        "message": "CSV report generated successfully",
        "filename": filename,
        "download_url": f"/api/reports/download/{filename}"
    }


@router.get("/reports/download/{filename}")
async def download_report(filename: str):
    file_path = f"reports/{filename}"
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Report not found")
    
    return FileResponse(file_path, filename=filename)
