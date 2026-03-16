import logging

# Настройка базового логирования


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    # Можно также добавить обработчик для записи в файл, но для простоты оставим вывод в консоль

# Получить логер для конкретного модуля


def get_logger(name):
    return logging.getLogger(name)
