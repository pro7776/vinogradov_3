from fastapi import APIRouter, HTTPException, Path, Query
from pydantic import BaseModel, Field
from app.logger import get_logger  # 👈 импортируем функцию для получения логера

# Получаем логер для этого модуля
logger = get_logger(__name__)


class Item(BaseModel):
    name: str = Field(..., title="Название", example="Телефон")
    price: float = Field(..., gt=0, title="Цена", example=199.99)
    is_offer: bool | None = Field(None, title="Акционный товар")


fake_db = {
    1: {"name": "Foo", "price": 50.2, "is_offer": False},
    2: {"name": "Bar", "price": 30.0, "is_offer": True},
}

router = APIRouter(prefix="/items", tags=["items"])


def is_name_unique(name: str, exclude_id: int | None = None) -> bool:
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
    logger.info(f"Reading item with id {item_id}")  # 👈 логируем запрос
    if item_id not in fake_db:
        # 👈 логируем предупреждение
        logger.warning(f"Item {item_id} not found")
        raise HTTPException(status_code=404, detail="Item not found")
    return {"item_id": item_id, "item": fake_db[item_id], "q": q}


@router.post("/", response_model=Item)
def create_item(item: Item):
    logger.info(f"Creating new item: {item.name}")  # 👈 логируем создание
    if not is_name_unique(item.name):
        # 👈 логируем конфликт
        logger.warning(f"Item with name {item.name} already exists")
        raise HTTPException(
            status_code=400, detail="Item with this name already exists")
    new_id = max(fake_db.keys()) + 1 if fake_db else 1
    fake_db[new_id] = item.model_dump()
    logger.info(f"Item created with id {new_id}")  # 👈 логируем успех
    return item


@router.put("/{item_id}", response_model=Item)
def update_item(
    item_id: int = Path(..., title="ID товара", ge=1),
    item: Item = None
):
    logger.info(f"Updating item {item_id}")  # 👈 логируем обновление
    if item_id not in fake_db:
        logger.warning(f"Item {item_id} not found for update")
        raise HTTPException(status_code=404, detail="Item not found")
    if not is_name_unique(item.name, exclude_id=item_id):
        logger.warning(f"Name {item.name} already exists for another item")
        raise HTTPException(
            status_code=400, detail="Item with this name already exists")
    fake_db[item_id] = item.model_dump()
    logger.info(f"Item {item_id} updated successfully")
    return item
