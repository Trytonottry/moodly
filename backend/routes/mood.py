from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import database, models, schemas

router = APIRouter(prefix="/api/mood", tags=["Mood Tracking"])

@router.post(
    "/",
    response_model=schemas.MoodEntryResponse,
    summary="Добавить запись о настроении",
    description="Сохраняет текущее эмоциональное состояние пользователя",
    responses={
        201: {
            "description": "Запись успешно создана",
            "content": {
                "application/json": {
                    "example": {
                        "id": 1,
                        "mood_score": 7,
                        "emotion": "joy",
                        "notes": "Хороший день на работе",
                        "sleep_hours": 7.5,
                        "activity_level": 6,
                        "created_at": "2025-04-05T12:30:00Z"
                    }
                }
            }
        }
    }
)
def create_mood_entry(entry: schemas.MoodEntryCreate, db: Session = Depends(database.get_db)):
    db_entry = models.MoodEntry(**entry.dict())
    db.add(db_entry)
    db.commit()
    db.refresh(db_entry)
    return db_entry

router = APIRouter(prefix="/api/mood", tags=["mood"])

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.MoodEntryResponse)
def create_mood_entry(entry: schemas.MoodEntryCreate, db: Session = Depends(get_db)):
    db_entry = models.MoodEntry(**entry.dict())
    db.add(db_entry)
    db.commit()
    db.refresh(db_entry)
    return db_entry

@router.get("/", response_model=List[schemas.MoodEntryResponse])
def get_mood_entries(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    entries = db.query(models.MoodEntry).offset(skip).limit(limit).all()
    return entries

@router.get("/insights")
def get_insights_endpoint(db: Session = Depends(get_db)):
    from utils.insights import get_insights
    return get_insights(db)