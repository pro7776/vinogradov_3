from fastapi import FastAPI
from app.routers import items  # импортируем модуль с роутером

app = FastAPI()

# Подключаем роутер товаров
app.include_router(items.router)


@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}
