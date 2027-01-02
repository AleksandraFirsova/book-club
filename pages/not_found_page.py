from playwright.sync_api import expect

from config import BASE_URL
from pages.base_page import BasePage


class NotFoundPage(BasePage):
    @property
    def state(self):
        return self.page.locator('[data-testid="not-found-state"]')

    @property
    def home_link(self):
        return self.page.locator('[data-testid="not-found-home-link"]')

    def open_nonexistent(self):
        self.open("/nonexistent-page-xyz")
        expect(self.state).to_be_visible(timeout=30_000)

    def go_home(self):
        self.home_link.click()
        expect(self.page).to_have_url(f"{BASE_URL}/", timeout=30_000)
