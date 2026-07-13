from motor.motor_asyncio import AsyncIOMotorClient
from pymongo import MongoClient
from typing import Optional
from backend.models import Detection, Settings
from dotenv import load_dotenv
import os

load_dotenv("backend/.env")


class Database:
    client: AsyncIOMotorClient = None
    sync_client: MongoClient = None
    
    def __init__(self):
        self.mongodb_uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
        self.database_name = os.getenv("DATABASE_NAME", "safevision")
        print(f"MongoDB URI: {self.mongodb_uri}")

    async def connect(self):
        self.client = AsyncIOMotorClient(self.mongodb_uri)
        self.sync_client = MongoClient(self.mongodb_uri)
        print("Connected to MongoDB")

    async def close(self):
        if self.client:
            self.client.close()
        if self.sync_client:
            self.sync_client.close()
        print("Closed MongoDB connection")

    async def get_database(self):
        return self.client[self.database_name]

    def get_sync_database(self):
        return self.sync_client[self.database_name]

    async def create_indexes(self):
        db = await self.get_database()
        
        # Detection collection indexes
        await db.detections.create_index("timestamp")
        await db.detections.create_index("detection_type")
        await db.detections.create_index("workers.worker_id")
        
        # Workers collection indexes
        await db.workers.create_index("worker_id", unique=True)
        await db.workers.create_index("last_seen")
        
        # Reports collection indexes
        await db.reports.create_index("created_at")
        
        print("Created database indexes")


database = Database()


async def get_database():
    return await database.get_database()


def get_sync_database():
    return database.get_sync_database()
