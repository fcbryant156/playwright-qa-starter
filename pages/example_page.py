"""Page object for https://example.com."""

from playwright.sync_api import Page

from pages.base_page import BasePage


class ExamplePage(BasePage):
    URL = "https://example.com"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.description = page.get_by_text("This domain is for use in documentation examples")
        self.learn_more_link = page.get_by_role("link", name="Learn more")

    def follow_learn_more(self) -> None:
        self.learn_more_link.click()
