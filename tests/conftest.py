import os, pytest
from playwright.sync_api import APIRequestContext, sync_playwright
from settings import require_env
from collections.abc import Generator


@pytest.fixture
def account_session():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()

@pytest.fixture(scope="module")
def api_request() -> Generator[APIRequestContext, None, None]:
    with sync_playwright() as playwright:
        request = playwright.request.new_context(base_url=os.getenv("API_BASE_URL"))
        yield request
        request.dispose()

@pytest.fixture
def ui_credentials() -> tuple[str, str]:
    return require_env("UI_USERNAME"), require_env("UI_PASSWORD")

@pytest.fixture
def api_credentials() -> tuple[str, str]:
    return require_env("API_USERNAME"), require_env("API_PASSWORD")

