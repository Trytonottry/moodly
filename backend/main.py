from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import models
from database import engine
from routes import mood

app = FastAPI(
    title="Moodly API",
    description="""
    💙 **Moodly — Emotional Health Tracker API**

    Этот API позволяет:
    - Записывать и отслеживать настроение
    - Получать ИИ-инсайты
    - Синхронизировать данные с носимыми устройствами
    - Предоставлять HR-аналитику (анонимно)

    🔐 Все запросы, кроме `/`, требуют `Bearer Token`.
    """,
    version="1.0.0",
    contact={
        "name": "Moodly Support",
        "email": "hello@moodly.app",
    },
    license_info={
        "name": "MIT License",
        "url": "https://opensource.org/licenses/MIT",
    },
    openapi_tags=[
        {
            "name": "Authentication",
            "description": "Логин, регистрация, OAuth"
        },
        {
            "name": "Mood Tracking",
            "description": "Добавление, просмотр записей о настроении"
        },
        {
            "name": "Insights",
            "description": "Получение анализа и рекомендаций"
        },
        {
            "name": "Health Sync",
            "description": "Синхронизация с Apple Health, Google Fit"
        },
        {
            "name": "HR Analytics",
            "description": "Анонимная статистика для HR"
        }
    ],
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Создаём таблицы
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Moodly API", version="0.1.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # В продакшене заменить на нужные домены
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(mood.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to Moodly — Your Emotional Health Tracker"}