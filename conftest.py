import pytest
import logging
import json
from collections.abc import Generator 
from pages.db_helper import DbHelper
from pages.api_client import ToolshopApiClient
from pages.api_models import TestDataConfig

logger = logging.getLogger(__name__)

@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "slow_mo": 1000,
    }

@pytest.fixture(scope="session")
def config_dto() -> TestDataConfig:
    with open("test_data.json", "r", encoding="utf-8") as file:
        raw_json = json.load(file)
    return TestDataConfig(**raw_json)

@pytest.fixture(scope="session")
def api_helper(config_dto: TestDataConfig) -> Generator[ToolshopApiClient, None, None]:
    logger.info("[SetUp API] Инициализация хелпера Toolshop API")
    helper = ToolshopApiClient(config_dto)
    yield helper
    logger.info("[TearDown API] Закрытие сессии API")
    helper.close()

@pytest.fixture(scope="session")
def db_helper() -> Generator[DbHelper, None, None]:
    logger.info("[SetUp DB] Инициализация хелпера Базы Данных")
    helper = DbHelper()
    yield helper
    logger.info("[TearDown DB] Очистка кэша и закрытие БД")
    helper.clear_cache()
    helper.close()