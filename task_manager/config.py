import os
from dotenv import load_dotenv

load_dotenv()
APP_ENV = os.getenv("APP_ENV", "development").strip().lower()
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    if APP_ENV == "production":
        raise RuntimeError("DATABASE_URL must be configured in production")

    DATABASE_URL = "sqlite:///./task_manager.db"

APP_PORT = int(os.getenv("APP_PORT", "9000"))

SECRET_KEY = os.getenv("SECRET_KEY")

if not SECRET_KEY:
    if APP_ENV == "production":
        raise RuntimeError("SECRET_KEY must be configured in production")

    SECRET_KEY = "development-only-insecure-secret"