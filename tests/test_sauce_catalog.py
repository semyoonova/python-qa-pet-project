import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage
from pages.catalog_page import CatalogPage

def test_add_backpack_to_cart(page: Page):
    login_page = LoginPage(page)
    catalog_page = CatalogPage(page)
    
    # 1. Логинимся
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    
    # 2. Получаем компонент конкретного товара (рюкзака) через каталог
    backpack = catalog_page.get_product_by_id("add-to-cart-sauce-labs-backpack")
    
    # 3. Взаимодействуем с самим товаром!
    backpack.add_to_cart()
    
    # 4. Проверяем, что на корзине появилась единичка
    assert catalog_page.get_cart_badge_text() == "1"