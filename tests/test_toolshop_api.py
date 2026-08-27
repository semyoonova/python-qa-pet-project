import logging

logger = logging.getLogger(__name__)

def test_get_products_and_save_to_db(api_client, db_connection):
    logger.info("ШАГ 1 [API]: Получение товаров из Toolshop")
    response = api_client.get(f"{api_client.base_url}/products")
    
    assert response.status_code == 200
    response_json = response.json()
    products_list = response_json["data"]
    
    first_product = products_list[0]
    product_name = first_product['name']
    product_id = first_product['id']
    logger.info(f"API вернул товар: {product_name} (ID: {product_id})")
    
    logger.info("ШАГ 2 [БД]: Сохраняем ID товара в SQLite")
    cursor = db_connection.cursor()
    
    cursor.execute(
        "INSERT INTO product_cache (product_name, external_id) VALUES (?, ?)", 
        (product_name, product_id)
    )
    db_connection.commit() # Фиксируем транзакцию в файл базы
    logger.info(f"Товар '{product_name}' успешно закэширован в БД!")
    
    cursor.execute("SELECT external_id FROM product_cache WHERE product_name = ?", (product_name,))
    db_result = cursor.fetchone()
    
    assert db_result is not None, "Данные не записались в БД!"
    assert db_result[0] == product_id
    logger.info("Верификация данных в БД пройдена успешно")