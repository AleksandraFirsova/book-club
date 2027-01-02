from playwright.sync_api import expect

from tests.base_test import BaseTest


class TestAddBookModal(BaseTest):
    def test_add_book_button_opens_modal(self):
        self.base_page.open("/")

        modal = self.base_page.header.open_add_book_modal()

        modal.expect_open()

    def test_add_book_empty_submit_shows_validation_errors(self):
        self.base_page.open("/")
        modal = self.base_page.header.open_add_book_modal()

        modal.submit()

        modal.expect_field_error("book-title", "Укажите название книги")
        modal.expect_field_error("book-authors", "Укажите авторов книги")
        modal.expect_field_error("publication-year", "Укажите год")
        modal.expect_field_error("description", "Расскажите о книге и клубе")

    def test_add_book_partial_fill_shows_remaining_errors(self):
        self.base_page.open("/")
        modal = self.base_page.header.open_add_book_modal()
        modal.book_title_input.fill("Тестовая книга")

        modal.submit()

        expect(modal.field_error("book-title")).not_to_be_visible()
        modal.expect_field_error("book-authors", "Укажите авторов книги")
        modal.expect_field_error("publication-year", "Укажите год")
        modal.expect_field_error("description", "Расскажите о книге и клубе")

    def test_add_book_modal_closes(self):
        self.base_page.open("/")
        modal = self.base_page.header.open_add_book_modal()
        modal.expect_open()

        modal.close()

        modal.expect_closed()
