from components.header import Header
from config import BASE_URL


class BasePage:
    def __init__(self, page):
        self.page = page

    @property
    def header(self):
        return Header(self.page)

    def open(self, path="/"):
        self.page.goto(f"{BASE_URL}{path}")
