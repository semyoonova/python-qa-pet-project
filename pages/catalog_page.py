from playwright.sync_api import Page
from typing import Final
from pages.product_item import ProductItem

class CatalogPage:
    CART_BADGE_SELECTOR: Final[str] = "[data-test='shopping-cart-badge']"
    PRODUCT_CONTAINER_SELECTOR: Final[str] = ".inventory_item"

    def __init__(self, page: Page):
        self._page = page

        self.cart_badge = page.locator(self.CART_BADGE_SELECTOR)

    def get_product_by_id(self, product_id: str) -> ProductItem:
        button_locator = self._page.locator(f"#{product_id}")
        product_container = self._page.locator(self.PRODUCT_CONTAINER_SELECTOR, has=button_locator)
        return ProductItem(product_container)

    def get_cart_badge_text(self) -> str:
        return self.cart_badge.inner_text()