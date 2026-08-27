from playwright.sync_api import Page, Locator
from typing import Final

class HomePage:
    URL: Final[str] = "https://practicesoftwaretesting.com"

    def __init__(self, page: Page):
        self._page = page

    def open(self):
        self._page.goto(self.URL)
        self._page.wait_for_load_state("networkidle")

    def get_product_card_by_id(self, product_id: str) -> Locator:
        return self._page.locator(f"[data-test='product-{product_id}']")

    def click_on_product(self, product_id: str):
        product_card = self.get_product_card_by_id(product_id)
        product_card.click()