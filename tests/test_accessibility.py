import pytest
from playwright.sync_api import Page

from pages.base_page import BasePage
from pages.example_page import ExamplePage
from pages.playwright_page import PlaywrightDocsPage, PlaywrightHomePage
from utils.accessibility import assert_accessible, find_violations

pytestmark = pytest.mark.a11y

# WCAG 2.5.3: the search button's accessible name does not contain its visible text.
# This is a real defect on the live site. Remove the entry once it is fixed upstream.
DOCSEARCH_LABEL = ("label-content-name-mismatch", ".DocSearch")


@pytest.mark.parametrize(
    ("page_class", "known_issues"),
    [
        pytest.param(ExamplePage, [], id="example-home"),
        pytest.param(PlaywrightHomePage, [DOCSEARCH_LABEL], id="playwright-home"),
        pytest.param(PlaywrightDocsPage, [DOCSEARCH_LABEL], id="playwright-docs"),
    ],
)
def test_no_new_wcag_violations(
    page: Page, page_class: type[BasePage], known_issues: list[tuple[str, str]]
) -> None:
    page_class(page).open()

    assert_accessible(page, known_issues)


def test_scanner_detects_violations(page: Page) -> None:
    """Guard against a scan that passes only because it checks nothing."""
    page.set_content("<html lang='en'><title>Demo</title><img src='logo.png'></html>")

    violations = find_violations(page)

    assert len(violations) == 1
    assert "image-alt" in violations[0]
