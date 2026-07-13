from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import Optional, Dict, Any


class SettingsRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db.settings

    async def get(self) -> Optional[Dict]:
        settings = await self.collection.find_one({"_id": "default"})
        if settings:
            settings.pop("_id", None)
        return settings

    async def update(self, settings_data: Dict) -> bool:
        settings_data["_id"] = "default"
        
        result = await self.collection.update_one(
            {"_id": "default"},
            {"$set": settings_data},
            upsert=True
        )
        
        return result.acknowledged

    async def reset(self) -> bool:
        result = await self.collection.delete_one({"_id": "default"})
        return result.deleted_count > 0
