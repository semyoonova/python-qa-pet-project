import logging
from playwright.sync_api import Page
from pages.home_page import HomePage
from pages.product_details_page import ProductDetailsPage
from pages.db_helper import DbHelper
from pages.api_client import ToolshopApiClient
from pages.api_models import TestDataConfig

logger = logging.getLogger(__name__)

def test_product_lifecycle(api_helper: ToolshopApiClient, db_helper: DbHelper, page: Page, config_dto: TestDataConfig):
    page.set_default_timeout(60000)
    
    home_page = HomePage(page)
    details_page = ProductDetailsPage(page)
    target_name = config_dto.target_product_name

    logger.info(f"ШАГ 1 [API]: Запрашиваем ID товара '{target_name}'")
    real_product_id = api_helper.find_product_id_by_name(target_name)
    assert real_product_id is not None, f"Товар '{target_name}' не найден на складе API!"

    logger.info("ШАГ 2 [DB]: Кэшируем ID товара")
    db_helper.cache_product(target_name, real_product_id)
    id_from_db = db_helper.get_product_id_by_name(target_name)

    logger.info("ШАГ 3 [UI]: Добавляем товар в корзину")
    home_page.open(config_dto)
    home_page.click_on_product(id_from_db)
    
    details_page.add_to_cart()
    logger.info("Товар успешно добавлен в корзину")
    
    assert details_page.get_cart_badge_text() == "1"
    logger.info("Тест выполнен")