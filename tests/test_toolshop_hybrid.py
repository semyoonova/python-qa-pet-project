import logging
from playwright.sync_api import Page
from pages.home_page import HomePage

logger = logging.getLogger(__name__)

def test_product_lifecycle(api_client, db_connection, page: Page):
    home_page = HomePage(page)

    logger.info("ШАГ 1 [API]: Запрашиваем ID первого товара")
    response = api_client.get(f"{api_client.base_url}/products")
    assert response.status_code == 200

    real_product_id = response.json()["data"][0]["id"]
    product_name = response.json()["data"][0]["name"]
    
    logger.info(f"API сообщил, что первый товар на складе: {product_name} с ID {real_product_id}")

    logger.info("ШАГ 2 [БД]: Кэшируем ID в БД")
    cursor = db_connection.cursor()
    cursor.execute(
        "INSERT INTO product_cache (product_name, external_id) VALUES (?, ?)", 
        (product_name, real_product_id)
    )
    db_connection.commit()

    cursor.execute("SELECT external_id FROM product_cache WHERE product_name = ?", (product_name,))
    id_from_db = cursor.fetchone()[0]
    logger.info(f"UI-компонент успешно прочитал из БД нужный ID товара: {id_from_db}")

    logger.info("ШАГ 3 [UI]: Открываем каталог и кликаем по товару из БД")
    home_page.open()
    
    home_page.click_on_product(id_from_db)
    
    logger.info("Тест успешно завершен")