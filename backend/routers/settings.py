from fastapi import APIRouter
from backend.models import Settings
from backend.database import get_database
from backend.repositories.settings_repository import SettingsRepository

router = APIRouter()


@router.get("/settings", response_model=Settings)
async def get_settings():
    db = await get_database()
    settings_repo = SettingsRepository(db)
    
    settings_doc = await settings_repo.get()
    
    if settings_doc:
        return Settings(**settings_doc)
    
    # Return default settings if none exist
    return Settings()


@router.post("/settings")
async def update_settings(settings: Settings):
    db = await get_database()
    settings_repo = SettingsRepository(db)
    
    settings_dict = settings.model_dump()
    await settings_repo.update(settings_dict)
    
    return {"message": "Settings updated successfully", "settings": settings}
