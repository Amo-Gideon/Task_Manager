import os
from dotenv import load_dotenv

load_dotenv()
DATABASE_PATH = os.getenv("DATABASE_PATH", "task_manager.db")

APP_ENV = os.getenv("APP_ENV", "development")

APP_PORT = int(os.getenv("APP_PORT", "9000"))