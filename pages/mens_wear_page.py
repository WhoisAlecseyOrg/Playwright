from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class MensWearPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.page = page

    def goto_mens_wear_page(self):
        self.page.goto("https://shop.qaautomationlabs.com/mens-wear.php")

    def verify_mens_wear_page_loaded(self):
        assert self.page.get_by_text("Mens Wear").is_visible()

    def open_product_details(self, product_name: str):
        self.page.get_by_role("link", name=f"{product_name}").click()

    def add_product_to_cart(self, product_name: str):
        self.page.get_by_role("button", name=f"Add {product_name} to cart").click()

    def verify_product_added_to_cart(self, count: int = 1):
        expect(self.page.get_by_role("link", name="Cart")).to_contain_text(str(count))
