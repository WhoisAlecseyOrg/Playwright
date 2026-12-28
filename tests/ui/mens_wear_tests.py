import pytest
from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from pages.mens_wear_page import MensWearPage

@pytest.fixture
def account_session():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()

def test_add_to_cart(account_session, ui_credentials):
    login_page = LoginPage(account_session, *ui_credentials)
    login_page.login_user()

    mens_wear_page = MensWearPage(account_session)
    mens_wear_page.goto_mens_wear_page()
    mens_wear_page.verify_mens_wear_page_loaded()
    mens_wear_page.add_product_to_cart("Black Short")
    mens_wear_page.verify_product_added_to_cart()
    mens_wear_page.add_product_to_cart("Black Sport Shoes")
    mens_wear_page.verify_product_added_to_cart(2)