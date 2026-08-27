import pytest
import requests
import sqlite3
import logging

logger = logging.getLogger(__name__)

@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "slow_mo": 1000, 
    }

@pytest.fixture(scope="session")
def api_client():
    logger.info("--- [SetUp API] Инициализация сессии requests ---")
    session = requests.Session()
    session.base_url = "https://api.practicesoftwaretesting.com"
    
    session.headers.update({"Accept": "application/json"})
    
    yield session
    logger.info("--- [TearDown API] Закрытие сессии requests ---")
    session.close()

@pytest.fixture(scope="session")
def db_connection():
    logger.info("--- [SetUp DB] Подключение к тестовой БД SQLite ---")
    connection = sqlite3.connect("toolshop_test.db")
    cursor = connection.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS product_cache (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT NOT NULL,
            external_id TEXT NOT NULL
        )
    """)
    connection.commit()
    
    yield connection
    
    logger.info("--- [TearDown DB] Очистка и закрытие БД ---")
    cursor.execute("DROP TABLE IF EXISTS product_cache")
    connection.commit()
    connection.close()