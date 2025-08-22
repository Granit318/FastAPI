# config.py
from dataclasses import dataclass

from environs import Env


@dataclass
class DatabaseConfig:
    database_url: str


@dataclass
class AppConfig:
    db: DatabaseConfig
    secret_key: str
    debug: bool


def load_config(path: str | None = None) -> AppConfig:
    env = Env()
    env.read_env(path)  # Загружаем переменные окружения из файла .env
    return AppConfig(db=env("DB"), secret_key=env("SECRET_KEY"), debug=env.bool("DEBUG", default=False))
