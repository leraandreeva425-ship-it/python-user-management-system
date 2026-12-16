import os

from dotenv import load_dotenv

# Загружаем .env ДО переопределения переменных
load_dotenv()

import psycopg
import pytest
from psycopg.rows import dict_row

os.environ["DB_HOST"] = os.getenv("TEST_DB_HOST", "localhost")
os.environ["DB_PORT"] = os.getenv("TEST_DB_PORT", "5432")
os.environ["DB_NAME"] = os.getenv("TEST_DB_NAME", "python_user_management_test")
os.environ["DB_USER"] = os.getenv("TEST_DB_USER", "postgres")
os.environ["DB_PASSWORD"] = os.getenv("TEST_DB_PASSWORD", os.getenv("DB_PASSWORD", ""))

def _clear_users():
    with psycopg.connect(
        host=os.environ["DB_HOST"],
        port=os.environ["DB_PORT"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        row_factory=dict_row
    ) as conn, conn.cursor() as cur:
        cur.execute("DELETE FROM users")

@pytest.fixture
def test_db():
    _clear_users()
    yield
    _clear_users()