Моа-231, Виноградов А.В.

№1 Подготовительный этап: создание проекта и первого коммита 





1) Создайте новую директорию для проекта, назовите ее вашей фамилией с вашими инициалами и перейдите в неё 2) Инициализируйте git-репозиторий командой git init 3) Создайте файл .gitignore и добавьте в него стандартные исключения для Pythonпроектов (можно использовать шаблон с https://github.com/github/gitignore/blob/main/Python.gitignore) 4) Инициализируйте проект при помощи uv командой uv init 5) С помощью uv создайте виртуальное окружение и установите FastAPI и Uvicorn: uv venv # активация виртуального окружения для Linux/macOS # source .venv/bin/activate # активация виртуального окружения для Windows # .venv\Scripts\activate uv add fastapi uvicorn Проверьте файл pyproject.toml, список dependencies. Проверьте файл uv.lock. Проверьте файл .python-version. 6) Создайте файл main.py с минимальным приложением FastAPI from fastapi import FastAPI app = FastAPI() @app.get("/") def read_root(): return {"message": "Hello, FastAPI!"} 7) Запустите приложение uvicorn main:app --reload 8) Откройте http://127.0.0.1:8000 – вы должны увидеть JSON-ответ. Откройте http://127.0.0.1:8000/docs – вы должны увидеть OpenAPI документацию. Откройте http://127.0.0.1:8000/redoc – вы должны увидеть Redoc документацию.

![alt text](image-17.png)

![alt text](image-18.png)


![alt text](image-16.png)





9) Сделайте первый коммит git add .gitignore main.py pyproject.toml uv.lock .python-version git commit -m "init: базовое FastAPI приложение с корневым маршрутом" Обычно при написании коммита хорошей практикой является указание префикса, чтобы было понятно какого рода это коммит, например, список вариантов префиксов может быт таким: fix: A bug fix. Correlates with PATCH in SemVer feat: A new feature. Correlates with MINOR in SemVer docs: Documentation only changes style: Changes that do not affect the meaning of the code (white-space, formatting, missing semi-colons, etc) refactor: A code change that neither fixes a bug nor adds a feature perf: A code change that improves performance test: Adding missing or correcting existing tests build: Changes that affect the build system or external dependencies (example scopes: pip, docker, npm) ci: Changes to CI configuration files and scripts (example scopes: GitLabCI) В данном случае так как это первый коммит мы его обозначили как “init”.


![alt text](image-15.png)

№2 Добавление нового эндпоинта с параметрами пути и query 


1) В файл main.py добавьте новый эндпоинт /items/{item_id}, который принимает:  обязательный параметр пути item_id (целое число);  необязательный query-параметр q (строка) со значением по умолчанию None. Функция должна возвращать словарь с полученными значениями. @app.get("/items/{item_id}") def read_item(item_id: int, q: str | None = None): return {"item_id": item_id, "q": q} 2) Запустите приложение 3) Перейдите в браузере по адресу http://127.0.0.1:8000/items/42?q=test Должен вернуться JSON {"item_id": 42, "q": "test"}




![alt text](image-14.png)






4) Перейдите по адресу http://127.0.0.1:8000/docs Нажмите “try it out” и протестируйте работу эндпоинта там.




![alt text](image-13.png)







5) Сделайте коммит: git add main.py git commit -m "feat: добавлен эндпоинт /items/{item_id} с query параметром" 


![alt text](image-12.png)




№3 Создание модели Pydantic и обработка POST-запроса 


1) Установите pydantic. Он уже установлен вместе с FastAPI, это называется транзитивная зависимость, вы можете импортировать и использовать такую библиотеку в своем коде, она установлена в venv вместе с fastapi. Но хорошей практикой является явное добавление всех библиотек, которые вы напрямую используете: uv add pydantic Глобально такой подход позволяет вам не зависеть от переменчивого внутреннего устройства библиотек и гарантировать, что ваш код не сломается на очередном витке обновления библиотек. Также это повышает читаемость вашего проекта, ведь сразу становится понятно, что именно явно используется в вашем коде. Проверьте файл pyproject.toml, список dependencies, там должен появиться pydantic.




![alt text](image-11.png)






2) В файле main.py импортируйте BaseModel из pydantic и определите модель Item: from pydantic import BaseModel class Item(BaseModel): name: str price: float is_offer: bool | None = None


3) Добавьте новый эндпоинт для создания товара (метод POST) по пути /items/, который принимает объект Item и возвращает его же (имитируем сохранения, мы специально возвращаем созданный объект, чтобы отправляющий запрос мог убедиться, что все правильно). @app.post("/items/", response_model=Item) def create_item(item: Item): return item

4) Проверьте работоспособность эндпоинта (например, через /docs)




![alt text](image-10.png)





5) Сделайте коммит: git add main.py pyproject.toml uv.lock git commit -m "feat: добавлена модель Item и POST /items/" 



![alt text](image-9.png)















№4 Организация кода: вынос маршрутов в отдельные роутеры 


1) Создайте директорию app и внутри неё файл routers/items.py: app/ ├── __init__.py └── routers/ ├── __init__.py └── items.py 2) Перенесите все эндпоинты, связанные с товарами (GET /items/{item_id}, POST /items/), в файл app/routers/items.py, используя APIRouter: from fastapi import APIRouter from pydantic import BaseModel router = APIRouter(prefix="/items", tags=["items"]) class Item(BaseModel): name: str price: float is_offer: bool | None = None @router.get("/{item_id}") def read_item(item_id: int, q: str | None = None): return {"item_id": item_id, "q": q} @router.post("/") def create_item(item: Item): return item 3) В основном файле main.py подключите роутер: from fastapi import FastAPI from app.routers import items app = FastAPI() app.include_router(items.router) @app.get("/") def read_root(): return {"message": "Hello, FastAPI!"} Обратите внимание: нужно использовать относительные импорты, поэтому папкаapp должна быть пакетом (содержать __init__.py). 4) Убедитесь, что приложение по-прежнему работает (маршруты доступны по тем же адресам). 



![alt text](image-8.png)






5) Сделайте коммит: git add app/ main.py git commit -m "refactor: вынос маршрутов товаров в отдельный роутер" 


![alt text](image-7.png)




№5 Добавление конфигурации через Pydantic Settings 

1) Установите pydantic-settings: uv add pydantic-settings 2) Создайте файл app/config.py с классом настроек: from pydantic_settings import BaseSettings, SettingsConfigDict class Settings(BaseSettings): app_name: str = "My FastAPI Lab" admin_email: str items_per_page: int = 10 model_config = SettingsConfigDict(env_file=".env") 3) В корне проекта создайте файл .env с содержимым: ADMIN_EMAIL=admin@example.com ITEMS_PER_PAGE=20 4) В main.py создайте экземпляр настроек и передайте title в FastAPI: from app.config import Settings settings = Settings() app = FastAPI(title=settings.app_name) 5) Добавьте эндпоинт, который возвращает информацию о настройках (например, /info): @app.get("/info") def get_info(): return { "app_name": settings.app_name, "admin_email": settings.admin_email, "items_per_page": settings.items_per_page } 6) Проверьте, что значение items_per_page подхватилось из .env (должно быть 20). 






![alt text](image-6.png)




7) Сделайте коммит, не забыв проверить, что .env находится в .gitignore (секреты не должны попадать в репозиторий). В .gitignore уже должна быть строка .env. git add app/config.py main.py git add .gitignore (если изменили) git commit -m "feat: добавлена конфигурация через Pydantic Settings" Важно: сам файл .env не добавляйте в коммит. 




![alt text](image-5.png)






№7 Самостоятельная работа 

1) Добавьте эндпоинт для обновления товара (PUT /items/{item_id}) с проверкой существования.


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







2) Реализуйте валидацию на уникальность имени товара




![alt text](image-4.png)






![alt text](image-3.png)






3) Сделайте коммит с нужным префиксом и сообщением 


![alt text](image-2.png)





№8 Самостоятельная работа 


1) Добавьте логирование (можно использовать стандартную библиотеку logging, можно установить внешнюю библиотеку loguru)


import logging

# Настройка базового логирования

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

# Получить логер для конкретного модуля

def get_logger(name):
    return logging.getLogger(name)

![alt text](image-1.png)



2) Сделайте коммит с нужным префиксом и сообщением 

![alt text](image.png)




