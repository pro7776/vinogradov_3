from fastapi import APIRouter
from pydantic import BaseModel

# Определяем модель Item (перенесена из main.py)


class Item(BaseModel):
    name: str
    price: float
    is_offer: bool | None = None


# Создаём роутер с префиксом /items и тегом для документации
router = APIRouter(prefix="/items", tags=["items"])

# Переносим GET /items/{item_id}


@router.get("/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}

# Переносим POST /items/


@router.post("/", response_model=Item)
def create_item(item: Item):
    return item
