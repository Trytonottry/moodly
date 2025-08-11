from fastapi import APIRouter, Request, Depends
from fastapi.responses import JSONResponse
from authlib.integrations.starlette_client import OAuth
from starlette.config import Config
from database import get_db
from models import User

router = APIRouter(prefix="/api/auth", tags=["auth"])

# Конфигурация Google OAuth
config = Config('.env')
oauth = OAuth(config)
oauth.register(
    name='google',
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
    client_kwargs={'scope': 'openid email profile'},
)

@router.get("/login/google")
async def login_google(request: Request):
    redirect_uri = request.url_for('auth_callback')
    return await oauth.google.authorize_redirect(request, redirect_uri)

@router.get("/callback")
async def auth_callback(request: Request, db: Session = Depends(get_db)):
    token = await oauth.google.authorize_access_token(request)
    user_info = token.get("userinfo")

    # Поиск или создание пользователя
    user = db.query(User).filter(User.email == user_info["email"]).first()
    if not user:
        user = User(
            email=user_info["email"],
            name=user_info["name"],
            is_google=True,
            hashed_password=""  # Не нужно
        )
        db.add(user)
        db.commit()
        db.refresh(user)

    # Генерация JWT
    jwt_token = create_access_token({"sub": str(user.id)})
    return JSONResponse({"access_token": jwt_token, "token_type": "bearer"})