from fastapi import APIRouter, Query
from backend.models import AnalyticsData
from backend.database import get_database
from backend.analytics import analytics_service

router = APIRouter()


@router.get("/analytics", response_model=AnalyticsData)
async def get_analytics(days: int = Query(7, ge=1, le=365)):
    db = await get_database()
    
    safe_vs_unsafe = await analytics_service.get_safe_vs_unsafe(db)
    violation_types = await analytics_service.get_violation_types(db)
    compliance_trend = await analytics_service.get_compliance_trend(db, days)
    daily_violations = await analytics_service.get_daily_violations(db, days)
    
    return AnalyticsData(
        safe_vs_unsafe=safe_vs_unsafe,
        violation_types=violation_types,
        compliance_trend=compliance_trend,
        daily_violations=daily_violations
    )
