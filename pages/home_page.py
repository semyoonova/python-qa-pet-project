from playwright.sync_api import Page, Locator
from typing import Final
from pages.api_models import AppConfig

class HomePage:
    PRODUCT_CARD_SELECTOR_TEMPLATE: Final[str] = "[data-test='product-{product_id}']"
    PRODUCT_URL_TEMPLATE: Final[str] = "{base_url}/product/{product_id}"

    def __init__(self, page: Page):
        self._page = page

    def open(self, config: AppConfig):
        url = config.base_ui_url
        self._page.goto(url, wait_until="domcontentloaded")
        
    def open_product_directly(self, config: AppConfig, product_id: str):
        direct_url = self.PRODUCT_URL_TEMPLATE.format(
            base_url=config.base_ui_url, 
            product_id=product_id
        )
        self._page.goto(direct_url, wait_until="domcontentloaded")

    def get_product_card_by_id(self, product_id: str) -> Locator:
        dynamic_selector = self.PRODUCT_CARD_SELECTOR_TEMPLATE.format(product_id=product_id)
        return self._page.locator(dynamic_selector)

    def click_on_product(self, product_id: str) -> None:
        product_card = self.get_product_card_by_id(product_id)
        product_card.click()