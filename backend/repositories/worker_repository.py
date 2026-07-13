from motor.motor_asyncio import AsyncIOMotorDatabase
from bson import ObjectId
from datetime import datetime
from typing import List, Optional, Dict, Any


class WorkerRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db.workers

    async def create_or_update(self, worker_data: Dict) -> str:
        worker_id = worker_data.get("worker_id")
        
        worker_data["last_seen"] = datetime.utcnow().isoformat()
        
        result = await self.collection.update_one(
            {"worker_id": worker_id},
            {"$set": worker_data},
            upsert=True
        )
        
        if result.upserted_id:
            return str(result.upserted_id)
        
        existing = await self.collection.find_one({"worker_id": worker_id})
        return str(existing["_id"]) if existing else worker_id

    async def get_by_id(self, worker_id: str) -> Optional[Dict]:
        worker = await self.collection.find_one({"worker_id": worker_id})
        if worker:
            worker["id"] = str(worker["_id"])
            del worker["_id"]
        return worker

    async def get_all(self, limit: int = 50, skip: int = 0) -> List[Dict]:
        cursor = self.collection.find().sort("last_seen", -1).skip(skip).limit(limit)
        workers = await cursor.to_list(length=limit)
        
        for worker in workers:
            worker["id"] = str(worker["_id"])
            del worker["_id"]
        
        return workers

    async def get_safe_workers(self) -> List[Dict]:
        cursor = self.collection.find({"safety_status": "safe"}).sort("last_seen", -1)
        workers = await cursor.to_list(length=None)
        
        for worker in workers:
            worker["id"] = str(worker["_id"])
            del worker["_id"]
        
        return workers

    async def get_unsafe_workers(self) -> List[Dict]:
        cursor = self.collection.find({"safety_status": {"$in": ["warning", "unsafe"]}}).sort("last_seen", -1)
        workers = await cursor.to_list(length=None)
        
        for worker in workers:
            worker["id"] = str(worker["_id"])
            del worker["_id"]
        
        return workers

    async def get_stats(self) -> Dict[str, Any]:
        total = await self.collection.count_documents({})
        safe = await self.collection.count_documents({"safety_status": "safe"})
        unsafe = await self.collection.count_documents({"safety_status": {"$in": ["warning", "unsafe"]}})
        
        return {
            "total_workers": total,
            "safe_workers": safe,
            "unsafe_workers": unsafe
        }

    async def delete(self, worker_id: str) -> bool:
        result = await self.collection.delete_one({"worker_id": worker_id})
        return result.deleted_count > 0
