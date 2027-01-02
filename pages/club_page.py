from playwright.sync_api import expect

from config import BASE_URL
from pages.base_page import BasePage


class ClubPage(BasePage):
    @property
    def detail_page(self):
        return self.page.locator('[data-testid="club-detail-page"]')

    @property
    def back_to_catalog_link(self):
        return self.page.locator('[data-testid="back-to-catalog-link"]')

    @property
    def title(self):
        return self.page.locator('[data-testid="club-title-text"]')

    @property
    def authors(self):
        return self.page.locator('[data-testid="club-authors-text"]')

    @property
    def description(self):
        return self.page.locator('[data-testid="club-description-text"]')

    @property
    def members(self):
        return self.page.locator('[data-testid="club-members-text"]')

    @property
    def join_button(self):
        return self.page.locator('[data-testid="join-club-button"]')

    @property
    def reviews_section(self):
        return self.page.locator('[data-testid="club-reviews-section"]')

    @property
    def add_review_button(self):
        return self.page.locator('[data-testid="add-review-button"]')

    @property
    def description_expand_button(self):
        return self.page.locator('[data-testid="description-expand-button"]')

    @property
    def error_text(self):
        return self.page.locator('[data-testid="club-error-text"]')

    def open_club(self, slug):
        self.open(f"/clubs/{slug}")
        expect(self.title).to_be_visible(timeout=30_000)

    def back_to_catalog(self):
        self.back_to_catalog_link.click()
        expect(self.page).to_have_url(f"{BASE_URL}/#catalog", timeout=30_000)
