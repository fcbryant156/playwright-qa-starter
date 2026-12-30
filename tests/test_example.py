import re

import pytest
from playwright.sync_api import Page, expect

from pages.example_page import ExamplePage


@pytest.mark.smoke
def test_page_explains_its_purpose(page: Page) -> None:
    example = ExamplePage(page)
    example.open()

    expect(page).to_have_title("Example Domain")
    expect(example.description).to_be_visible()


def test_learn_more_leads_to_iana(page: Page) -> None:
    example = ExamplePage(page)
    example.open()
    example.follow_learn_more()

    expect(page).to_have_url(re.compile(r"^https://www\.iana\.org/"))
    expect(page).to_have_title("Example Domains")
