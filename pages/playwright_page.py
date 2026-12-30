"""Page objects for https://playwright.dev."""

from playwright.sync_api import Page

from pages.base_page import BasePage


class PlaywrightSitePage(BasePage):
    """Header elements shared by every page on the site."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.main_nav = page.get_by_role("navigation", name="Main")
        self.search_button = self.main_nav.get_by_role("button", name="Search")
        self.search_input = page.get_by_role("searchbox", name="Search")

    def open(self) -> None:
        super().open()
        # The HTML is server-rendered, so buttons are visible before they work.
        # Docusaurus sets this attribute once its event handlers are attached.
        self.page.locator("html[data-has-hydrated='true']").wait_for()

    def open_section(self, name: str) -> None:
        self.main_nav.get_by_role("link", name=name, exact=True).click()

    def open_search(self) -> None:
        self.search_button.click()


class PlaywrightHomePage(PlaywrightSitePage):
    URL = "https://playwright.dev"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.hero_heading = page.get_by_role("heading", level=1)
        self.get_started_link = page.get_by_role("link", name="Get started", exact=True)

    def get_started(self) -> None:
        self.get_started_link.click()


class PlaywrightDocsPage(PlaywrightSitePage):
    URL = "https://playwright.dev/python/docs/intro"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.heading = page.get_by_role("article").get_by_role("heading", level=1)
