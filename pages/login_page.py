from playwright.sync_api import Page
from typing import Final

class LoginPage:
    BASE_URL: Final[str] = "https://saucedemo.com"
    USERNAME_INPUT_SELECTOR: Final[str] = "#user-name"
    PASSWORD_INPUT_SELECTOR: Final[str] = "#password"
    LOGIN_BUTTON_SELECTOR: Final[str] = "#login-button"
    HEADER_TITLE_SELECTOR: Final[str] = "[data-test='title']"
    def __init__(self, page: Page):
        self.page = page
        
        self.url = self.BASE_URL
        self.username_input = page.locator(self.USERNAME_INPUT_SELECTOR)
        self.password_input = page.locator(self.PASSWORD_INPUT_SELECTOR)
        self.login_button = page.locator(self.LOGIN_BUTTON_SELECTOR)
        self.header_title = page.locator(self.HEADER_TITLE_SELECTOR)

    def open(self):
        self.page.goto(self.url)

    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
        
        self.page.wait_for_load_state("networkidle")

    def get_header_text(self) -> str:
        return self.header_title.inner_text()