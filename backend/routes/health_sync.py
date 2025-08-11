from fastapi import APIRouter, Depends
from database import get_db

router = APIRouter(prefix="/api/health", tags=["health"])

@router.post("/sync")
def sync_health_data( dict, user_id: str = Depends(get_current_user), db: Session = Depends(get_db)):
    # Пример: { "steps": 8000, "sleep_hours": 7.2, "heart_rate": 68 }
    # Сохраняем в базу или обновляем mood_entry
    return {"status": "success", "received": len(data)}