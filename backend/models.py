from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum


class PPEType(str, Enum):
    HELMET = "helmet"
    VEST = "vest"
    MASK = "mask"
    GLOVES = "gloves"
    GOGGLES = "goggles"


class RiskLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class SafetyStatus(str, Enum):
    SAFE = "safe"
    WARNING = "warning"
    UNSAFE = "unsafe"


class DetectionBox(BaseModel):
    x1: float
    y1: float
    x2: float
    y2: float
    confidence: float
    class_name: str


class PPECompliance(BaseModel):
    helmet: bool = False
    vest: bool = False
    mask: bool = False
    gloves: bool = False
    goggles: bool = False


class WorkerDetection(BaseModel):
    worker_id: str
    boxes: List[DetectionBox]
    compliance: PPECompliance
    compliance_score: int
    safety_status: SafetyStatus
    risk_level: RiskLevel
    recommendations: List[str]
    image_path: Optional[str] = None


class Detection(BaseModel):
    id: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    detection_type: str  # 'image', 'video', 'webcam'
    source_path: str
    total_workers: int
    safe_workers: int
    unsafe_workers: int
    compliance_percentage: float
    workers: List[WorkerDetection]
    annotated_image_path: Optional[str] = None
    fps: Optional[float] = None


class DashboardStats(BaseModel):
    total_workers: int
    safe_workers: int
    unsafe_workers: int
    todays_violations: int
    compliance_percentage: float
    detection_accuracy: float
    live_detection_status: bool


class ViolationType(BaseModel):
    type: str
    count: int


class AnalyticsData(BaseModel):
    safe_vs_unsafe: Dict[str, int]
    violation_types: List[ViolationType]
    compliance_trend: List[Dict[str, Any]]
    daily_violations: List[Dict[str, Any]]


class ReportRequest(BaseModel):
    company_name: str
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None


class ReportData(BaseModel):
    company_name: str
    date: str
    compliance_percentage: float
    violation_summary: Dict[str, int]
    worker_summary: List[Dict[str, Any]]
    recommendations: List[str]


class Settings(BaseModel):
    company_name: str = "SafeVision AI"
    alarm_enabled: bool = True
    alarm_threshold: int = 70
    save_violations: bool = True
    dark_mode: bool = False
    confidence_threshold: float = 0.5
    iou_threshold: float = 0.45
