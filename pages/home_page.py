from playwright.sync_api import expect

from pages.base_page import BasePage


class HomePage(BasePage):
    @property
    def search_input(self):
        return self.page.locator('[data-testid="catalog-search-input"]')

    @property
    def search_button(self):
        return self.page.locator('[data-testid="catalog-search-button"]')

    @property
    def catalog_list(self):
        return self.page.locator('[data-testid="catalog-list"]')

    @property
    def empty_state(self):
        return self.page.locator('[data-testid="catalog-empty-state"]')

    @property
    def club_titles(self):
        return self.page.locator('[data-testid^="club-title-on-row"]')

    @property
    def category_select_button(self):
        return self.page.locator('[data-testid="category-select-button"]')

    @property
    def category_options(self):
        return self.page.locator('[data-testid^="category-option-on-row"]')

    @property
    def grid_button(self):
        return self.page.locator('[data-testid="view-grid-button"]')

    @property
    def list_button(self):
        return self.page.locator('[data-testid="view-list-button"]')

    @property
    def favorites_filter_button(self):
        return self.page.locator('[data-testid="favorites-filter-button"]')

    @property
    def favorites_empty_state(self):
        return self.page.locator('[data-testid="catalog-favorites-empty-state"]')

    @property
    def participating_filter_label(self):
        return self.page.locator(
            'label:has([data-testid="participating-filter-checkbox"])'
        )

    def club_card_link(self, index):
        return self.page.locator(f'[data-testid="club-card-on-row-{index}-link"]')

    def open_club(self, index=0):
        self.club_card_link(index).click()

    def open_catalog(self):
        self.open("/")
        expect(self.catalog_list).to_be_visible()

    def search(self, query):
        self.search_input.fill(query)
        self.search_input.press("Enter")

    def search_by_button(self, query):
        self.search_input.fill(query)
        self.search_button.click()

    def open_category_select(self):
        self.category_select_button.click()

    def select_category(self, index):
        self.open_category_select()
        self.category_options.nth(index).click()

    def expect_clubs_count(self, count):
        expect(self.club_titles).to_have_count(count, timeout=30_000)

    def expect_empty_catalog(self):
        expect(self.empty_state).to_be_visible(timeout=30_000)
        expect(self.club_titles).to_have_count(0, timeout=30_000)

    def favorite_button(self, index):
        return self.page.locator(f'[data-testid="favorite-on-row-{index}-button"]')

    def toggle_favorite(self, index):
        # кнопка визуально перекрыта ссылкой карточки — click() не проходит,
        # поэтому вызываем обработчик напрямую через событие
        self.favorite_button(index).dispatch_event("click")

    def show_favorites(self):
        self.favorites_filter_button.click()

    def toggle_participating(self):
        # input скрыт, видимый контрол — label «Участвую» в сайдбаре;
        # на десктопе чип participating-chip-button тоже скрыт
        self.participating_filter_label.click()

    def expect_favorite(self, index, pressed):
        expect(self.favorite_button(index)).to_have_attribute(
            "aria-pressed", str(pressed).lower(), timeout=30_000
        )

    def expect_view(self, button, pressed):
        expect(button).to_have_attribute(
            "aria-pressed", str(pressed).lower(), timeout=30_000
        )
