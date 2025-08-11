from celery import Celery
import requests
import os

celery = Celery('tasks', broker='redis://redis:6379/0', backend='redis://redis:6379/0')

# Firebase Cloud Messaging (FCM) настройки
FCM_SERVER_KEY = os.getenv("FCM_SERVER_KEY", "ваш-server-key-из-firebase")

@celery.task
def send_daily_reminder(fcm_token: str):
    """
    Отправляет push-уведомление: "Не забудьте записать настроение!"
    """
    headers = {
        "Authorization": f"key={FCM_SERVER_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "to": fcm_token,
        "notification": {
            "title": "📝 Moodly",
            "body": "Как прошёл ваш день? Запишите настроение!",
            "icon": "ic_launcher",
            "click_action": "FLUTTER_NOTIFICATION_CLICK"
        },
        "data": {
            "route": "mood_entry"
        }
    }

    try:
        response = requests.post("https://fcm.googleapis.com/fcm/send", json=payload, headers=headers)
        if response.status_code == 200:
            return {"status": "sent", "token": fcm_token}
        else:
            return {"status": "failed", "error": response.text}
    except Exception as e:
        return {"status": "error", "exception": str(e)}

@celery.task
def schedule_daily_reminders():
    """
    Вызывается по расписанию (например, через Celery Beat в 20:00)
    Находит всех пользователей и отправляет уведомления
    """
    from database import SessionLocal
    from models import User

    db = SessionLocal()
    users = db.query(User).filter(User.fcm_token.isnot(None)).all()
    for user in users:
        send_daily_reminder.delay(user.fcm_token)
    db.close()