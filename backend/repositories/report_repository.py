from motor.motor_asyncio import AsyncIOMotorDatabase
from bson import ObjectId
from datetime import datetime
from typing import List, Optional, Dict, Any


class ReportRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db.reports

    async def create(self, report_data: Dict) -> str:
        report_data["created_at"] = datetime.utcnow().isoformat()
        
        result = await self.collection.insert_one(report_data)
        return str(result.inserted_id)

    async def get_by_id(self, report_id: str) -> Optional[Dict]:
        try:
            report = await self.collection.find_one({"_id": ObjectId(report_id)})
            if report:
                report["id"] = str(report["_id"])
                del report["_id"]
            return report
        except Exception:
            return None

    async def get_all(self, limit: int = 50, skip: int = 0) -> List[Dict]:
        cursor = self.collection.find().sort("created_at", -1).skip(skip).limit(limit)
        reports = await cursor.to_list(length=limit)
        
        for report in reports:
            report["id"] = str(report["_id"])
            del report["_id"]
        
        return reports

    async def get_by_date_range(self, start_date: datetime, end_date: datetime) -> List[Dict]:
        cursor = self.collection.find({
            "created_at": {
                "$gte": start_date.isoformat(),
                "$lte": end_date.isoformat()
            }
        }).sort("created_at", -1)
        
        reports = await cursor.to_list(length=None)
        
        for report in reports:
            report["id"] = str(report["_id"])
            del report["_id"]
        
        return reports

    async def delete(self, report_id: str) -> bool:
        try:
            result = await self.collection.delete_one({"_id": ObjectId(report_id)})
            return result.deleted_count > 0
        except Exception:
            return False
