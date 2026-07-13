from motor.motor_asyncio import AsyncIOMotorDatabase
from bson import ObjectId
from datetime import datetime, timedelta
from typing import List, Optional, Dict, Any
from ..models import Detection, WorkerDetection


class DetectionRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db.detections

    async def create(self, detection: Detection) -> str:
        detection_dict = detection.model_dump()
        if "id" in detection_dict:
            del detection_dict["id"]
        
        # Convert datetime objects to strings for JSON serialization
        detection_dict["timestamp"] = detection_dict["timestamp"].isoformat()
        
        for worker in detection_dict["workers"]:
            # Handle both Pydantic models and dicts
            if hasattr(worker["compliance"], "model_dump"):
                worker["compliance"] = worker["compliance"].model_dump()
            # If it's already a dict, keep it as is
            if hasattr(worker["safety_status"], "value"):
                worker["safety_status"] = worker["safety_status"].value
            if hasattr(worker["risk_level"], "value"):
                worker["risk_level"] = worker["risk_level"].value
        
        result = await self.collection.insert_one(detection_dict)
        return str(result.inserted_id)

    async def get_by_id(self, detection_id: str) -> Optional[Dict]:
        try:
            detection = await self.collection.find_one({"_id": ObjectId(detection_id)})
            if detection:
                detection["id"] = str(detection["_id"])
                del detection["_id"]
            return detection
        except Exception:
            return None

    async def get_all(self, limit: int = 50, skip: int = 0) -> List[Dict]:
        cursor = self.collection.find().sort("timestamp", -1).skip(skip).limit(limit)
        detections = await cursor.to_list(length=limit)
        
        for detection in detections:
            detection["id"] = str(detection["_id"])
            del detection["_id"]
        
        return detections

    async def get_by_type(self, detection_type: str, limit: int = 50) -> List[Dict]:
        cursor = self.collection.find({"detection_type": detection_type}).sort("timestamp", -1).limit(limit)
        detections = await cursor.to_list(length=limit)
        
        for detection in detections:
            detection["id"] = str(detection["_id"])
            del detection["_id"]
        
        return detections

    async def get_by_date_range(self, start_date: datetime, end_date: datetime) -> List[Dict]:
        cursor = self.collection.find({
            "timestamp": {
                "$gte": start_date.isoformat(),
                "$lte": end_date.isoformat()
            }
        }).sort("timestamp", -1)
        
        detections = await cursor.to_list(length=None)
        
        for detection in detections:
            detection["id"] = str(detection["_id"])
            del detection["_id"]
        
        return detections

    async def get_today_detections(self) -> List[Dict]:
        today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        tomorrow = today + timedelta(days=1)
        
        return await self.get_by_date_range(today, tomorrow)

    async def get_stats(self) -> Dict[str, Any]:
        total = await self.collection.count_documents({})
        
        today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        tomorrow = today + timedelta(days=1)
        
        today_count = await self.collection.count_documents({
            "timestamp": {
                "$gte": today.isoformat(),
                "$lte": tomorrow.isoformat()
            }
        })
        
        # Calculate aggregate stats
        pipeline = [
            {
                "$group": {
                    "_id": None,
                    "total_workers": {"$sum": "$total_workers"},
                    "safe_workers": {"$sum": "$safe_workers"},
                    "unsafe_workers": {"$sum": "$unsafe_workers"},
                    "avg_compliance": {"$avg": "$compliance_percentage"}
                }
            }
        ]
        
        result = await self.collection.aggregate(pipeline).to_list(length=1)
        stats = result[0] if result else {}
        
        return {
            "total_detections": total,
            "today_detections": today_count,
            "total_workers": stats.get("total_workers", 0),
            "safe_workers": stats.get("safe_workers", 0),
            "unsafe_workers": stats.get("unsafe_workers", 0),
            "avg_compliance": stats.get("avg_compliance", 0)
        }

    async def delete(self, detection_id: str) -> bool:
        try:
            result = await self.collection.delete_one({"_id": ObjectId(detection_id)})
            return result.deleted_count > 0
        except Exception:
            return False

    async def delete_old(self, days: int = 30) -> int:
        cutoff_date = datetime.now() - timedelta(days=days)
        result = await self.collection.delete_many({
            "timestamp": {"$lt": cutoff_date.isoformat()}
        })
        return result.deleted_count
