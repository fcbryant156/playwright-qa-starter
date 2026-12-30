import re

import pytest
from playwright.sync_api import Page, expect

from pages.playwright_page import PlaywrightDocsPage, PlaywrightHomePage


@pytest.mark.smoke
def test_home_page_loads(page: Page) -> None:
    home = PlaywrightHomePage(page)
    home.open()

    expect(page).to_have_title(re.compile("Playwright"))
    expect(home.hero_heading).to_contain_text("Playwright")
    expect(home.get_started_link).to_be_visible()


@pytest.mark.smoke
def test_get_started_opens_installation_guide(page: Page) -> None:
    home = PlaywrightHomePage(page)
    home.open()
    home.get_started()

    expect(page).to_have_url(re.compile(r"/docs/intro$"))
    expect(PlaywrightDocsPage(page).heading).to_have_text("Installation")


@pytest.mark.parametrize(
    ("section", "path"),
    [("Docs", "/docs/intro"), ("API", "/docs/api/class-playwright")],
)
def test_main_navigation(page: Page, section: str, path: str) -> None:
    home = PlaywrightHomePage(page)
    home.open()
    home.open_section(section)

    expect(page).to_have_url(f"https://playwright.dev{path}")


def test_search_opens_ready_for_typing(page: Page) -> None:
    home = PlaywrightHomePage(page)
    home.open()
    home.open_search()

    expect(home.search_input).to_be_focused()
