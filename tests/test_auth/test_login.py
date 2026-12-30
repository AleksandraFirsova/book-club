from data.user_factory import generate_password, generate_username
from tests.base_test import BaseTest


class TestLogin(BaseTest):
    def test_successful_login(self, registered_user):
        self.base_page.open()
        modal = self.base_page.header.open_auth_modal()

        modal.fill_login_identifier(registered_user["username"])
        modal.fill_login_password(registered_user["password"])
        modal.submit_login()

        modal.expect_closed()
        self.base_page.header.expect_logged_in(registered_user["username"])

    def test_wrong_password_shows_error(self, registered_user):
        self.base_page.open()
        modal = self.base_page.header.open_auth_modal()

        modal.fill_login_identifier(registered_user["username"])
        modal.fill_login_password("WrongPass999")
        modal.submit_login()

        modal.expect_auth_alert("Неверный никнейм или пароль")

    def test_nonexistent_user_shows_error(self):
        self.base_page.open()
        modal = self.base_page.header.open_auth_modal()

        modal.fill_login_identifier(generate_username())
        modal.fill_login_password(generate_password())
        modal.submit_login()

        modal.expect_auth_alert("Неверный никнейм или пароль")

    def test_empty_login_form_shows_errors(self):
        self.base_page.open()
        modal = self.base_page.header.open_auth_modal()

        modal.submit_login()
        modal.expect_login_identifier_error("Введите никнейм")

        modal.fill_login_identifier(generate_username())
        modal.submit_login()
        modal.expect_login_password_error("Введите пароль")

    def test_login_password_visibility_toggle(self):
        self.base_page.open()
        modal = self.base_page.header.open_auth_modal()

        modal.expect_login_password_type("password")
        modal.toggle_login_password_visibility()
        modal.expect_login_password_type("text")
        modal.toggle_login_password_visibility()
        modal.expect_login_password_type("password")
