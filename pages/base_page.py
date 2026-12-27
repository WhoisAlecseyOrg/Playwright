from playwright.sync_api import Locator, Page, expect


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def goto(self, url: str) -> None:
        self.page.goto(url)

    def click(self, locator: Locator) -> None:
        locator.click()

    def fill(self, locator: Locator, value: str) -> None:
        locator.fill(value)

    def press(self, locator: Locator, key: str) -> None:
        locator.press(key)

    def get_text(self, locator: Locator) -> str:
        return locator.inner_text()

    def is_visible(self, locator: Locator) -> bool:
        return locator.is_visible()

    def wait_for_visible(self, locator: Locator) -> None:
        locator.wait_for(state="visible")

    def verify_user_logged_in(self) -> None:
        navigation = self.page.locator("nav").filter(has_text="Home Shop")
        expect(navigation).to_be_visible(timeout=15_000)

    def verify_user_logged_out(self) -> None:
        sign_in_title = self.page.get_by_role("heading", name="Welcome back 👋")
        expect(sign_in_title).to_be_visible(timeout=15_000)