import re

from playwright.sync_api import expect

from components.auth_modal import AuthModal
from pages.home_page import HomePage
from tests.base_test import BaseTest


class TestCatalog(BaseTest):
    def test_catalog_shows_clubs(self):
        home = HomePage(self.page)
        home.open_catalog()

        expect(home.club_titles.first).to_be_visible()
        assert home.club_titles.count() > 0

    def test_search_filters_clubs(self):
        home = HomePage(self.page)
        home.open_catalog()
        total = home.club_titles.count()

        home.search("искусство")

        expect(home.club_titles).not_to_have_count(total)
        expect(home.club_titles.first).to_be_visible()
        titles = home.club_titles.all_inner_texts()
        assert any("искусство" in title.lower() for title in titles)

    def test_search_without_results_shows_empty_state(self):
        home = HomePage(self.page)
        home.open_catalog()

        home.search("zzzzqqq-nonexistent")

        home.expect_empty_catalog()

    def test_search_button_triggers_search(self):
        home = HomePage(self.page)
        home.open_catalog()

        home.search_by_button("zzzzqqq-nonexistent")

        home.expect_empty_catalog()

    def test_category_filter_navigates_to_category_page(self):
        home = HomePage(self.page)
        home.open_catalog()

        home.select_category(1)

        expect(self.page).to_have_url(
            re.compile(r"/categories/design$"), timeout=30_000
        )
        expect(home.club_titles).to_have_count(0, timeout=30_000)

    def test_view_toggle_switches_grid_and_list(self):
        home = HomePage(self.page)
        home.open_catalog()

        home.expect_view(home.list_button, True)
        home.expect_view(home.grid_button, False)

        home.grid_button.click()
        home.expect_view(home.grid_button, True)
        home.expect_view(home.list_button, False)

        home.list_button.click()
        home.expect_view(home.list_button, True)
        home.expect_view(home.grid_button, False)

    def test_participating_filter_as_guest_opens_auth_modal(self):
        home = HomePage(self.page)
        home.open_catalog()

        home.toggle_participating()

        auth_modal = AuthModal(self.page)
        expect(auth_modal.root).to_be_visible(timeout=15_000)
