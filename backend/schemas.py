from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class MoodEntryBase(BaseModel):
    mood_score: int
    emotion: str
    notes: Optional[str] = None
    sleep_hours: Optional[float] = None
    activity_level: Optional[int] = None

class MoodEntryCreate(MoodEntryBase):
    pass

class MoodEntryResponse(MoodEntryBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True