from playwright.sync_api import expect

from pages.home_page import HomePage
from tests.base_test import BaseTest


class TestFavorites(BaseTest):
    def test_add_club_to_favorites(self):
        home = HomePage(self.page)
        home.open_catalog()

        home.toggle_favorite(0)

        home.expect_favorite(0, True)
        expect(home.favorite_button(0)).to_have_attribute(
            "aria-label", "Убрать клуб из избранного", timeout=30_000
        )

    def test_remove_club_from_favorites(self):
        home = HomePage(self.page)
        home.open_catalog()
        home.toggle_favorite(0)
        home.expect_favorite(0, True)

        home.toggle_favorite(0)

        home.expect_favorite(0, False)
        expect(home.favorite_button(0)).to_have_attribute(
            "aria-label", "Добавить клуб в избранное", timeout=30_000
        )

    def test_favorites_filter_shows_only_favorites(self):
        home = HomePage(self.page)
        home.open_catalog()
        title = home.club_titles.nth(0).inner_text()
        home.toggle_favorite(0)
        home.expect_favorite(0, True)

        home.show_favorites()

        expect(home.club_titles).to_have_count(1, timeout=30_000)
        assert home.club_titles.first.inner_text() == title

    def test_favorites_filter_without_favorites_shows_empty_state(self):
        home = HomePage(self.page)
        home.open_catalog()

        home.show_favorites()

        expect(home.favorites_empty_state).to_be_visible(timeout=30_000)
        expect(home.club_titles).to_have_count(0, timeout=30_000)

    def test_favorites_persist_after_reload(self):
        home = HomePage(self.page)
        home.open_catalog()
        home.toggle_favorite(0)
        home.expect_favorite(0, True)

        self.page.reload()

        home.expect_favorite(0, True)
