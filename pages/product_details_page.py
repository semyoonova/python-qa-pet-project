from playwright.sync_api import Page
from typing import Final

class ProductDetailsPage:
    ADD_TO_CART_BUTTON_SELECTOR: Final[str] = "[data-test='add-to-cart']"
    CART_BADGE_SELECTOR: Final[str] = "[data-test='cart-quantity']"

    def __init__(self, page: Page):
        self._page = page
        self.add_to_cart_button = page.locator(self.ADD_TO_CART_BUTTON_SELECTOR)
        self.cart_badge = page.locator(self.CART_BADGE_SELECTOR)

    def add_to_cart(self) -> None:
        self.add_to_cart_button.wait_for(state = "visible")
        self.add_to_cart_button.click()

    def get_cart_badge_text(self) -> str:
        return self.cart_badge.inner_text()