from playwright.sync_api import expect


class AddBookModal:
    def __init__(self, page):
        self.page = page

    @property
    def root(self):
        return self.page.locator('[data-testid="add-book-modal"]')

    @property
    def title(self):
        return self.page.locator('[data-testid="add-book-modal-title"]')

    @property
    def close_button(self):
        return self.page.locator('[data-testid="add-book-modal-close-button"]')

    @property
    def form(self):
        return self.page.locator('[data-testid="add-book-form"]')

    @property
    def book_title_input(self):
        return self.page.locator('[data-testid="book-title-input"]')

    @property
    def book_authors_input(self):
        return self.page.locator('[data-testid="book-authors-input"]')

    @property
    def publication_year_input(self):
        return self.page.locator('[data-testid="publication-year-input"]')

    @property
    def description_textarea(self):
        return self.page.locator('[data-testid="description-textarea"]')

    @property
    def description_counter(self):
        return self.page.locator('[data-testid="description-counter-text"]')

    @property
    def categories_picker(self):
        return self.page.locator('[data-testid="categories-picker"]')

    @property
    def telegram_link_input(self):
        return self.page.locator('[data-testid="telegram-link-input"]')

    @property
    def submit_button(self):
        return self.page.locator('[data-testid="submit-book-button"]')

    @property
    def server_error(self):
        return self.page.locator('[data-testid="form-server-error-text"]')

    def category_toggle(self, slug):
        return self.page.locator(f'[data-testid="category-toggle-{slug}"]')

    def field_error(self, field):
        return self.page.locator(f'[data-testid="{field}-error-text"]')

    def expect_open(self):
        expect(self.root).to_be_visible(timeout=15_000)
        expect(self.form).to_be_visible()

    def expect_closed(self):
        expect(self.root).to_be_hidden(timeout=15_000)

    def close(self):
        self.close_button.click()

    def submit(self):
        self.submit_button.click()

    def expect_field_error(self, field, text):
        expect(self.field_error(field)).to_have_text(text, timeout=15_000)
