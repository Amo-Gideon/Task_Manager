import os
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///./task_manager.db"
)

APP_ENV = os.getenv("APP_ENV", "development")

APP_PORT = int(os.getenv("APP_PORT", "9000"))

SECRET_KEY = os.getenv("SECRET_KEY")