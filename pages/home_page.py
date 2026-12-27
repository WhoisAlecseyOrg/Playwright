from pages.base_page import BasePage
from playwright.sync_api import Page


class HomePage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    def navigate_to_men_fashion_page(self):
        self.page.get_by_role("link", name="Shop Men Fashion").click()

    def log_out(self):
        logout_button = self.page.get_by_role("button", name="Logout")
        with self.page.expect_navigation(wait_until="domcontentloaded"):
            logout_button.click()