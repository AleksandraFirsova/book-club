from playwright.sync_api import expect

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

    def open_auth_modal(self):
        self.enter_link.click()
        return AuthModal(self.page)

    def expect_logged_in(self, username):
        expect(self.profile_link).to_be_visible()
        expect(self.user_name_text).to_have_text(username)
