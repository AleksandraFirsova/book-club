from data.user_factory import generate_password, generate_username
from tests.base_test import BaseTest


class TestRegistration(BaseTest):
    def test_successful_registration(self):
        username = generate_username()
        password = generate_password()

        self.base_page.open()
        modal = self.base_page.header.open_auth_modal()

        modal.switch_to_register()
        modal.fill_username(username)
        modal.fill_password(password)
        modal.fill_password_repeat(password)
        modal.submit_register()

        modal.expect_closed()
        self.base_page.header.expect_logged_in(username)

    def test_empty_form_shows_validation_errors(self):
        self.base_page.open()
        modal = self.base_page.header.open_auth_modal()

        modal.switch_to_register()
        modal.submit_register()

        modal.expect_username_error("Придумайте никнейм")
        modal.expect_password_error("Минимум 8 символов")

    def test_short_username_shows_error(self):
        password = generate_password()

        self.base_page.open()
        modal = self.base_page.header.open_auth_modal()

        modal.switch_to_register()
        modal.fill_username("ab")
        modal.fill_password(password)
        modal.fill_password_repeat(password)
        modal.submit_register()

        modal.expect_username_error("Минимум 3 символа")

    def test_short_password_shows_error(self):
        self.base_page.open()
        modal = self.base_page.header.open_auth_modal()

        modal.switch_to_register()
        modal.fill_username(generate_username())
        modal.fill_password("1234567")
        modal.fill_password_repeat("1234567")
        modal.submit_register()

        modal.expect_password_error("Минимум 8 символов")

    def test_password_mismatch_shows_error(self):
        self.base_page.open()
        modal = self.base_page.header.open_auth_modal()

        modal.switch_to_register()
        modal.fill_username(generate_username())
        modal.fill_password("ValidPass123")
        modal.fill_password_repeat("ValidPass456")
        modal.submit_register()

        modal.expect_password_repeat_error("Пароли не совпадают")
