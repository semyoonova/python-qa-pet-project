import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage

@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "slow_mo": 1000,
    }

def test_user_can_login(page: Page):
    login_page = LoginPage(page)
    
    login_page.open()
    
    login_page.login("standard_user", "secret_sauce")
    
    assert login_page.get_header_text() == "Products"