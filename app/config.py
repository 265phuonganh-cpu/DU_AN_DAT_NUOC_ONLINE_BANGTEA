import os
from dotenv import load_dotenv

load_dotenv()

# Mặc định: SQLite (file bangtea.db). Đổi sang MySQL bằng biến DATABASE_URL trong file .env
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///./bangtea.db')
SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-change-me')