from datetime import datetime, timedelta
from typing import Dict, List, Any
from backend.models import AnalyticsData, ViolationType


class AnalyticsService:
    @staticmethod
    async def get_safe_vs_unsafe(db) -> Dict[str, int]:
        pipeline = [
            {
                "$group": {
                    "_id": None,
                    "safe_workers": {"$sum": "$safe_workers"},
                    "unsafe_workers": {"$sum": "$unsafe_workers"}
                }
            }
        ]
        
        result = await db.detections.aggregate(pipeline).to_list(length=1)
        if result:
            return {
                "safe": result[0].get("safe_workers", 0),
                "unsafe": result[0].get("unsafe_workers", 0)
            }
        return {"safe": 0, "unsafe": 0}

    @staticmethod
    async def get_violation_types(db) -> List[ViolationType]:
        # Analyze worker compliance data to count violations by type
        pipeline = [
            {"$unwind": "$workers"},
            {"$project": {
                "missing_helmet": {"$cond": [{"$eq": ["$workers.compliance.helmet", False]}, 1, 0]},
                "missing_vest": {"$cond": [{"$eq": ["$workers.compliance.vest", False]}, 1, 0]},
                "missing_mask": {"$cond": [{"$eq": ["$workers.compliance.mask", False]}, 1, 0]},
                "missing_gloves": {"$cond": [{"$eq": ["$workers.compliance.gloves", False]}, 1, 0]},
                "missing_goggles": {"$cond": [{"$eq": ["$workers.compliance.goggles", False]}, 1, 0]}
            }},
            {
                "$group": {
                    "_id": None,
                    "helmet": {"$sum": "$missing_helmet"},
                    "vest": {"$sum": "$missing_vest"},
                    "mask": {"$sum": "$missing_mask"},
                    "gloves": {"$sum": "$missing_gloves"},
                    "goggles": {"$sum": "$missing_goggles"}
                }
            }
        ]
        
        result = await db.detections.aggregate(pipeline).to_list(length=1)
        if result:
            data = result[0]
            return [
                ViolationType(type="helmet", count=data.get("helmet", 0)),
                ViolationType(type="vest", count=data.get("vest", 0)),
                ViolationType(type="mask", count=data.get("mask", 0)),
                ViolationType(type="gloves", count=data.get("gloves", 0)),
                ViolationType(type="goggles", count=data.get("goggles", 0))
            ]
        return []

    @staticmethod
    async def get_compliance_trend(db, days: int = 7) -> List[Dict[str, Any]]:
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(days=days)
        
        pipeline = [
            {
                "$match": {
                    "timestamp": {
                        "$gte": start_date.isoformat(),
                        "$lte": end_date.isoformat()
                    }
                }
            },
            {
                "$group": {
                    "_id": {"$dateToString": {"format": "%Y-%m-%d", "date": "$timestamp"}},
                    "avg_compliance": {"$avg": "$compliance_percentage"}
                }
            },
            {"$sort": {"_id": 1}}
        ]
        
        results = await db.detections.aggregate(pipeline).to_list(length=None)
        return [
            {"date": r["_id"], "compliance": round(r["avg_compliance"], 2)}
            for r in results
        ]

    @staticmethod
    async def get_daily_violations(db, days: int = 7) -> List[Dict[str, Any]]:
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(days=days)
        
        pipeline = [
            {
                "$match": {
                    "timestamp": {
                        "$gte": start_date.isoformat(),
                        "$lte": end_date.isoformat()
                    }
                }
            },
            {
                "$group": {
                    "_id": {"$dateToString": {"format": "%Y-%m-%d", "date": "$timestamp"}},
                    "violations": {"$sum": "$unsafe_workers"}
                }
            },
            {"$sort": {"_id": 1}}
        ]
        
        results = await db.detections.aggregate(pipeline).to_list(length=None)
        return [
            {"date": r["_id"], "violations": r["violations"]}
            for r in results
        ]


analytics_service = AnalyticsService()
