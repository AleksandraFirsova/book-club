from playwright.sync_api import expect

from pages.base_page import BasePage


class CategoriesPage(BasePage):
    @property
    def title(self):
        return self.page.locator('[data-testid="categories-title-text"]')

    @property
    def category_links(self):
        return self.page.locator(
            '[data-testid^="category-on-row"][data-testid$="-link"]'
        )

    def open_categories(self):
        self.open("/categories")
        expect(self.title).to_be_visible(timeout=30_000)

    def open_category(self, index):
        self.category_links.nth(index).click()
