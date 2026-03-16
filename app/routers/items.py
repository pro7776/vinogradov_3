from fastapi import APIRouter, HTTPException, Path, Query
from pydantic import BaseModel, Field

# Модель данных для товара


class Item(BaseModel):
    name: str = Field(..., title="Название", example="Телефон")
    price: float = Field(..., gt=0, title="Цена", example=199.99)
    is_offer: bool | None = Field(None, title="Акционный товар")


# Имитация базы данных
fake_db = {
    1: {"name": "Foo", "price": 50.2, "is_offer": False},
    2: {"name": "Bar", "price": 30.0, "is_offer": True},
}

router = APIRouter(prefix="/items", tags=["items"])

# Вспомогательная функция для проверки уникальности имени


def is_name_unique(name: str, exclude_id: int | None = None) -> bool:
    """
    Проверяет, что имя name не занято другим товаром.
    exclude_id - ID товара, который исключаем из проверки (при обновлении).
    """
    for item_id, item_data in fake_db.items():
        if exclude_id is not None and item_id == exclude_id:
            continue
        if item_data["name"] == name:
            return False
    return True


@router.get("/{item_id}")
def read_item(
    item_id: int = Path(..., title="ID товара", ge=1),
    q: str | None = Query(None, title="Поисковый запрос", max_length=50)
):
    if item_id not in fake_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"item_id": item_id, "item": fake_db[item_id], "q": q}


@router.post("/", response_model=Item)
def create_item(item: Item):
    # Проверка уникальности имени
    if not is_name_unique(item.name):
        raise HTTPException(
            status_code=400,
            detail="Item with this name already exists"
        )
    # Генерируем новый ID (максимальный + 1)
    new_id = max(fake_db.keys()) + 1 if fake_db else 1
    fake_db[new_id] = item.model_dump()  # Pydantic v2: .model_dump()
    return item


@router.put("/{item_id}", response_model=Item)
def update_item(
    item_id: int = Path(..., title="ID товара", ge=1),
    item: Item = None  # Тело запроса
):
    # Проверяем, существует ли товар с таким ID
    if item_id not in fake_db:
        raise HTTPException(status_code=404, detail="Item not found")

    # Проверка уникальности имени (исключая текущий товар)
    if not is_name_unique(item.name, exclude_id=item_id):
        raise HTTPException(
            status_code=400,
            detail="Item with this name already exists"
        )

    # Обновляем данные
    fake_db[item_id] = item.model_dump()
    return item
