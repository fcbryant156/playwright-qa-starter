"""Behaviour shared by every page object."""

from playwright.sync_api import Page


class BasePage:
    URL: str

    def __init__(self, page: Page) -> None:
        self.page = page

    def open(self) -> None:
        response = self.page.goto(self.URL)
        if response is not None and not response.ok:
            raise RuntimeError(f"{self.URL} returned HTTP {response.status}")
