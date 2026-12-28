from pages.base_page import BasePage
from playwright.sync_api import Page


class LoginPage(BasePage):
    def __init__(self, page: Page, username: str, password: str):
        super().__init__(page)
        self.username = username
        self.password = password

    def goto_login_page(self):
        self.page.goto("https://shop.qaautomationlabs.com/index.php")

    def enter_email(self):
        self.page.get_by_role("textbox", name="Email").fill(self.username)

    def enter_password(self):
        self.page.get_by_test_id("login-password-input").fill(self.password)

    def submit_login(self):
        self.page.get_by_role("button", name="Login").click()
        self.page.wait_for_url("**/shop.php", wait_until="load")

    def login_user(self):
        self.goto_login_page()
        self.enter_email()
        self.enter_password()
        self.submit_login()