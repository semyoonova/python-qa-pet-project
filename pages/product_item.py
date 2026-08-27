from typing import Final
from playwright.sync_api import Locator

class ProductItem:
    BUTTON_SELECTOR: Final[str] = "button"
    def __init__(self, root_locator: Locator):
        self.root = root_locator
        
        self.add_to_cart_button = root_locator.locator(self.BUTTON_SELECTOR)

    def add_to_cart(self):
        self.add_to_cart_button.click()
        