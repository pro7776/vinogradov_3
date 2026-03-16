from fastapi import FastAPI
from app.routers import items
from app.config import Settings  # импортируем настройки

# Создаём экземпляр настроек (загружаются из .env)
settings = Settings()

app = FastAPI(title=settings.app_name)

# Подключаем роутер товаров
app.include_router(items.router)


@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}

# Новый эндпоинт для информации о настройках


@app.get("/info")
def get_info():
    return {
        "app_name": settings.app_name,
        "admin_email": settings.admin_email,
        "items_per_page": settings.items_per_page
    }
