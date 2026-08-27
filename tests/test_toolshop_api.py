import logging
from pages.db_helper import DbHelper
from pages.api_client import ToolshopApiClient
from pages.api_models import TestDataConfig

logger = logging.getLogger(__name__)

def test_get_products_and_save_to_db(api_helper: ToolshopApiClient, db_helper: DbHelper, config_dto: TestDataConfig):
    target_name = config_dto.target_product_name

    logger.info(f"ШАГ 1 [API]: Получение ID товара '{target_name}'")
    real_product_id = api_helper.find_product_id_by_name(target_name)
    assert real_product_id is not None, f"Товар '{target_name}' не найден на складе API!"
    
    logger.info("ШАГ 2 [DB]: Сохраняем ID товара")
    db_helper.cache_product(target_name, real_product_id)
    id_from_db = db_helper.get_product_id_by_name(target_name)
    
    assert id_from_db is not None, "Данные не записались в БД!"
    assert id_from_db == real_product_id
    logger.info("Верификация данных в БД пройдена успешно")