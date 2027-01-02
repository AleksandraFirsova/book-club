from playwright.sync_api import expect

from components.add_book_modal import AddBookModal
from components.auth_modal import AuthModal


class Header:
    def __init__(self, page):
        self.page = page

    @property
    def enter_link(self):
        return self.page.locator('[data-testid="header-login-link"]')

    @property
    def profile_link(self):
        return self.page.locator('[data-testid="header-profile-link"]')

    @property
    def user_name_text(self):
        return self.page.locator('[data-testid="header-user-name-text"]')

    @property
    def add_book_button(self):
        return self.page.locator('[data-testid="header-add-book-button"]')

    def open_auth_modal(self):
        self.enter_link.click()
        return AuthModal(self.page)

    def open_add_book_modal(self):
        self.add_book_button.click()
        return AddBookModal(self.page)

    def expect_logged_in(self, username):
        expect(self.profile_link).to_be_visible()
        expect(self.user_name_text).to_have_text(username)
