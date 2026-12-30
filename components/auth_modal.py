from playwright.sync_api import expect


class AuthModal:
    def __init__(self, page):
        self.page = page

    @property
    def root(self):
        return self.page.locator('[data-testid="auth-modal"]')

    @property
    def login_tab(self):
        return self.page.locator('[data-testid="auth-modal-login-tab-button"]')

    @property
    def register_tab(self):
        return self.page.locator('[data-testid="auth-modal-register-tab-button"]')

    @property
    def login_identifier_input(self):
        return self.page.locator('[data-testid="login-identifier-input"]')

    @property
    def login_password_input(self):
        return self.page.locator('[data-testid="login-password-input"]')

    @property
    def login_password_visibility_button(self):
        return self.page.locator(
            '[data-testid="login-password-input-visibility-button"]'
        )

    @property
    def login_submit_button(self):
        return self.page.locator('[data-testid="login-submit-button"]')

    @property
    def login_identifier_error(self):
        return self.page.locator('[data-testid="login-identifier-input-error-text"]')

    @property
    def login_password_error(self):
        return self.page.locator('[data-testid="login-password-input-error-text"]')

    @property
    def auth_alert(self):
        return self.root.locator(".auth-alert")

    @property
    def username_input(self):
        return self.page.locator('[data-testid="register-username-input"]')

    @property
    def password_input(self):
        return self.page.locator('[data-testid="register-password-input"]')

    @property
    def password_repeat_input(self):
        return self.page.locator('[data-testid="register-password-repeat-input"]')

    @property
    def submit_button(self):
        return self.page.locator('[data-testid="register-submit-button"]')

    @property
    def username_error(self):
        return self.page.locator('[data-testid="register-username-input-error-text"]')

    @property
    def password_error(self):
        return self.page.locator('[data-testid="register-password-input-error-text"]')

    @property
    def password_repeat_error(self):
        return self.page.locator(
            '[data-testid="register-password-repeat-input-error-text"]'
        )

    def switch_to_login(self):
        self.login_tab.click()

    def switch_to_register(self):
        self.register_tab.click()

    def expect_closed(self):
        expect(self.root).to_be_hidden(timeout=15_000)

    def fill_login_identifier(self, value):
        self.login_identifier_input.fill(value)

    def fill_login_password(self, value):
        self.login_password_input.fill(value)

    def toggle_login_password_visibility(self):
        self.login_password_visibility_button.click()

    def submit_login(self):
        self.login_submit_button.click()

    def expect_login_identifier_error(self, text):
        expect(self.login_identifier_error).to_have_text(text)

    def expect_login_password_error(self, text):
        expect(self.login_password_error).to_have_text(text)

    def expect_auth_alert(self, text):
        expect(self.auth_alert).to_have_text(text, timeout=15_000)

    def expect_login_password_type(self, input_type):
        expect(self.login_password_input).to_have_attribute("type", input_type)

    def fill_username(self, value):
        self.username_input.fill(value)

    def fill_password(self, value):
        self.password_input.fill(value)

    def fill_password_repeat(self, value):
        self.password_repeat_input.fill(value)

    def submit_register(self):
        self.submit_button.click()

    def expect_username_error(self, text):
        expect(self.username_error).to_have_text(text)

    def expect_password_error(self, text):
        expect(self.password_error).to_have_text(text)

    def expect_password_repeat_error(self, text):
        expect(self.password_repeat_error).to_have_text(text)
