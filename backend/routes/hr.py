@router.get("/team-insights")
def get_team_insights(team_id: int, current_user: str = Depends(get_current_user), db: Session = Depends(get_db)):
    if not is_hr_or_manager(current_user, team_id):
        raise HTTPException(status_code=403, detail="Access denied")

    # Анонимный анализ: среднее настроение, % стрессовых дней
    avg_mood = db.query(func.avg(MoodEntry.mood_score)).filter(...).scalar()
    return {"team_id": team_id, "avg_mood": avg_mood, "stress_alerts": 12}