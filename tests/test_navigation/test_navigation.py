import re

from playwright.sync_api import expect

from pages.categories_page import CategoriesPage
from pages.home_page import HomePage
from pages.not_found_page import NotFoundPage
from tests.base_test import BaseTest


class TestCategoriesPage(BaseTest):
    def test_categories_page_lists_categories(self):
        categories = CategoriesPage(self.page)

        categories.open_categories()

        expect(categories.category_links.first).to_be_visible(timeout=30_000)
        assert categories.category_links.count() >= 1

    def test_category_link_navigates_to_category_page(self):
        categories = CategoriesPage(self.page)
        categories.open_categories()

        categories.open_category(0)

        expect(self.page).to_have_url(re.compile(r"/categories/[^/]+$"), timeout=30_000)
        home = HomePage(self.page)
        expect(home.club_titles.first).to_be_visible(timeout=30_000)


class TestNotFoundPage(BaseTest):
    def test_nonexistent_page_shows_not_found_and_goes_home(self):
        not_found = NotFoundPage(self.page)

        not_found.open_nonexistent()

        expect(not_found.state).to_be_visible()
        not_found.go_home()

        home = HomePage(self.page)
        expect(home.catalog_list).to_be_visible(timeout=30_000)
