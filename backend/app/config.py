import os
from pathlib import Path

from dotenv import load_dotenv


# =========================================================
# LOAD .ENV FROM THE BACKEND DIRECTORY
# =========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

ENV_FILE = BASE_DIR / ".env"

load_dotenv(ENV_FILE)


# =========================================================
# DATABASE
# =========================================================

DB_USERNAME = os.getenv(
    "DB_USERNAME",
    "root"
)

DB_PASSWORD = os.getenv(
    "DB_PASSWORD",
    ""
)

DB_HOST = os.getenv(
    "DB_HOST",
    "localhost"
)

DB_PORT = os.getenv(
    "DB_PORT",
    "3306"
)

DB_NAME = os.getenv(
    "DB_NAME",
    "hirelens"
)


DATABASE_URL = (
    f"mysql+mysqlconnector://"
    f"{DB_USERNAME}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)


# =========================================================
# JWT
# =========================================================

JWT_SECRET = os.getenv(
    "JWT_SECRET",
    "change-this-secret"
)

JWT_ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24


# =========================================================
# GROQ
# =========================================================

GROQ_API_KEY = os.getenv(
    "GROQ_API_KEY",
    ""
)


# =========================================================
# UPLOADS
# =========================================================

UPLOAD_DIR = os.getenv(
    "UPLOAD_DIR",
    "uploads"
)