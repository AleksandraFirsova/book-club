import pytest
from playwright.sync_api import Page

from api.auth_api import AuthApi
from config import BASE_URL
from data.user_factory import generate_password, generate_username


@pytest.fixture(autouse=True)
def configure_page(page: Page) -> None:
    page.set_default_timeout(30_000)


@pytest.fixture(scope="session")
def api_request_context(playwright):
    return playwright.request.new_context(base_url=BASE_URL)


@pytest.fixture(scope="session")
def registered_user(api_request_context):
    user = {"username": generate_username(), "password": generate_password()}
    response = AuthApi(api_request_context).register_user(
        username=user["username"], password=user["password"]
    )
    assert response.ok, f"Registration failed: {response.status} {response.text()}"
    return user
