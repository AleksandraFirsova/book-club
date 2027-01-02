import pytest

from pages.base_page import BasePage


class BaseTest:
    @pytest.fixture(autouse=True)
    def setup_pages(self, page):
        self.page = page
        self.base_page = BasePage(page)
