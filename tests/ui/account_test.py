import pytest
from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from pages.home_page import HomePage


@pytest.fixture
def account_session():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()


def test_login(account_session, ui_credentials):
    login_page = LoginPage(account_session, *ui_credentials)
    login_page.goto_login_page()
    login_page.enter_email()
    login_page.enter_password()
    login_page.submit_login()
    login_page.verify_user_logged_in()


def test_logout(account_session, ui_credentials):
    login_page = LoginPage(account_session, *ui_credentials)
    login_page.goto_login_page()
    login_page.enter_email()
    login_page.enter_password()
    login_page.submit_login()
    login_page.verify_user_logged_in()

    home_page = HomePage(account_session)
    home_page.log_out()
    home_page.verify_user_logged_out()