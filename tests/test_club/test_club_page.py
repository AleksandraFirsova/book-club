import re

from playwright.sync_api import expect

from components.auth_modal import AuthModal
from pages.club_page import ClubPage
from pages.home_page import HomePage
from pages.not_found_page import NotFoundPage
from tests.base_test import BaseTest


class TestClubPage(BaseTest):
    def open_first_club(self):
        home = HomePage(self.page)
        home.open_catalog()
        slug = home.club_card_link(0).get_attribute("href").rsplit("/", 1)[-1]

        club = ClubPage(self.page)
        club.open_club(slug)
        return club

    def test_club_card_navigates_to_club_page(self):
        home = HomePage(self.page)
        home.open_catalog()
        card_title = home.club_titles.first.inner_text()

        home.open_club(0)

        club = ClubPage(self.page)
        expect(club.title).to_have_text(card_title.strip(), timeout=30_000)
        expect(self.page).to_have_url(re.compile(r"/clubs/[^/]+$"), timeout=30_000)

    def test_club_page_shows_book_data(self):
        club = self.open_first_club()

        expect(club.detail_page).to_be_visible()
        expect(club.authors).to_be_visible()
        expect(club.description).to_be_visible()
        expect(club.members).to_be_visible()
        expect(club.reviews_section).to_be_visible()
        expect(club.add_review_button).to_be_visible()

    def test_back_to_catalog_link_returns_home(self):
        club = self.open_first_club()

        club.back_to_catalog()

        home = HomePage(self.page)
        expect(home.catalog_list).to_be_visible(timeout=30_000)

    def test_join_club_as_guest_opens_auth_modal(self):
        club = self.open_first_club()

        club.join_button.click()

        auth_modal = AuthModal(self.page)
        expect(auth_modal.root).to_be_visible(timeout=15_000)

    def test_add_review_as_guest_opens_auth_modal(self):
        club = self.open_first_club()

        club.add_review_button.click()

        auth_modal = AuthModal(self.page)
        expect(auth_modal.root).to_be_visible(timeout=15_000)

    def test_nonexistent_club_shows_not_found(self):
        self.base_page.open("/clubs/no-such-club-xyz")

        not_found = NotFoundPage(self.page)
        expect(not_found.state).to_be_visible(timeout=30_000)
        expect(not_found.state).to_contain_text("Клуб не найден")

        not_found.home_link.click()
        home = HomePage(self.page)
        expect(home.catalog_list).to_be_visible(timeout=30_000)

    def test_long_description_expands_and_collapses(self):
        club = ClubPage(self.page)
        club.open_club("iskusstvo-testirovaniya")

        expand = club.description_expand_button
        expect(expand).to_be_visible(timeout=30_000)
        expect(expand).to_have_attribute("aria-expanded", "false")
        expect(expand).to_have_text("Читать ещё")

        expand.click()
        expect(expand).to_have_attribute("aria-expanded", "true", timeout=15_000)
        expect(expand).to_have_text("Свернуть")

        expand.click()
        expect(expand).to_have_attribute("aria-expanded", "false", timeout=15_000)
