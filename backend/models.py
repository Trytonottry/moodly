from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from sqlalchemy.sql import func
from database import Base

class MoodEntry(Base):
    __tablename__ = "mood_entries"

    id = Column(Integer, primary_key=True, index=True)
    mood_score = Column(Integer)  # 1-10
    emotion = Column(String(50))  # e.g. "anxiety", "joy"
    notes = Column(Text, nullable=True)
    sleep_hours = Column(Float, nullable=True)
    activity_level = Column(Integer, nullable=True)  # 1-10
    created_at = Column(DateTime(timezone=True), server_default=func.now())