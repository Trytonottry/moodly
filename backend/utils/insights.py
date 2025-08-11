from sqlalchemy.orm import Session
from models import MoodEntry

def get_insights(db: Session):
    entries = db.query(MoodEntry).order_by(MoodEntry.created_at.desc()).limit(30).all()

    if len(entries) < 2:
        return {"insight": "Собрано мало данных. Продолжайте вести дневник."}

    avg_mood = sum(e.mood_score for e in entries) / len(entries)
    low_mood_days = [e for e in entries if e.mood_score <= 3]

    insight = f"Среднее настроение за последние 30 дней: {avg_mood:.1f}. "
    
    if low_mood_days:
        sleep_issues = [d for d in low_mood_days if d.sleep_hours and d.sleep_hours < 6]
        if len(sleep_issues) > len(low_mood_days) * 0.5:
            insight += "Часто низкое настроение связано с недостатком сна."
        else:
            insight += "Низкое настроение не имеет явной связи с режимом сна."

    return {"insight": insight}