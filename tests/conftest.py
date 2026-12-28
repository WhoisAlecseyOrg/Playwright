import pytest
from settings import require_env


@pytest.fixture
def ui_credentials() -> tuple[str, str]:
    return require_env("UI_USERNAME"), require_env("UI_PASSWORD")


@pytest.fixture
def api_credentials() -> tuple[str, str]:
    return require_env("API_USERNAME"), require_env("API_PASSWORD")

