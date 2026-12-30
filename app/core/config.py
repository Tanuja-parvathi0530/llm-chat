import os

from dotenv import load_dotenv
from sqlalchemy.engine import URL

load_dotenv(override=True)

SECRET_KEY = os.getenv("SECRET_KEY")

DATABASE_URL = URL.create(
    "mysql+pymysql",
    username=os.getenv("USER_NAME"),
    password=os.getenv("PASSWORD"),
    host=os.getenv("HOST_NAME"),
    database=os.getenv("DB_NAME"),
)
