from pages.login_page import LoginPage
from pages.home_page import HomePage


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