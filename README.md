# 🌟 Moodly — Трекер эмоционального состояния

**Moodly** — это приложение для отслеживания настроения, сна, активности и получения персональных инсайтов о психическом здоровье с помощью ИИ-анализа.

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Built With](https://img.shields.io/badge/built%20with-FastAPI-green)](https://fastapi.tiangolo.com)
[![React Native](https://img.shields.io/badge/framework-React_Native-20232A?logo=react)](https://reactnative.dev)
[![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?logo=docker&logoColor=white)](https://www.docker.com/)
[![CI/CD](https://github.com/ваш-ник/moodly/actions/workflows/ci.yml/badge.svg)](https://github.com/Trytonottry/moodly/actions)

---

## 🚀 Функции

- 📝 Ежедневная фиксация настроения (1–10)
- 😟 Выбор эмоций (радость, тревога, усталость и др.)
- 📊 Автоанализ: поиск триггеров стресса
- 💡 Персональные инсайты (например: "Низкое настроение чаще при сне <6 часов")
- 🔐 Конфиденциальность: все данные локально


## ✅ Возможности

- 🔐 Аутентификация через JWT
- 📱 Мобильное приложение (iOS/Android)
- 🤖 ИИ-анализ настроения по тексту
- 🔄 Синхронизация с Apple Health, Google Fit
- 🔔 Push-уведомления
- 👥 HR-панель для анализа выгорания команд
- 🔐 Шифрование конфиденциальных данных

## 📦 Технологии

- Backend: FastAPI, PostgreSQL, Celery, Redis
- Frontend: React (HR), React Native (мобильное)
- AI: Hugging Face Transformers
- Cloud: Firebase (push), Docker, Nginx (в будущем)

---

## 📦 Запуск проекта

### 1. Установка через Docker (рекомендуется)

```bash
docker-compose up --build
```
### API будет доступен на:
👉 http://localhost:8000
👉 Документация: http://localhost:8000/docs 
 
Локальный запуск (без Docker) 
```bash
pip install -r requirements.txt
cd backend
uvicorn main:app --reload
``` 
 
### 🧪 Примеры запросов 
### Добавить запись 
```bash
curl -X POST "http://localhost:8000/api/mood/" \
-H "Content-Type: application/json" \
-d '{
  "mood_score": 5,
  "emotion": "anxiety",
  "notes": "Сложный день на работе",
  "sleep_hours": 5.5,
  "activity_level": 3
}'
``` 
 
### Получить все записи 
```bash
curl "http://localhost:8000/api/mood/"
```
 
### Получить инсайты 
```bash
curl "http://localhost:8000/api/mood/insights"
```
 
 
### 📈 Планы по развитию 

    📱 Фронтенд на React/React Native
    🤖 ИИ-анализ текста из заметок
    🔗 Интеграция с Apple Health / Google Fit
    🔐 Шифрование данных
    👥 Корпоративная версия для HR
 

© 2025 Moodly. Open Source. MIT License. 
