"""Shared fixtures, plus failure screenshots saved to disk and embedded in the report."""

import base64
import re
import shutil
from pathlib import Path

import pytest
import pytest_html
from playwright.sync_api import Error as PlaywrightError

SCREENSHOT_DIR = Path(__file__).parent / "reports" / "screenshots"


@pytest.fixture(scope="session")
def base_url(pytestconfig: pytest.Config) -> str | None:
    """Replace pytest-playwright 0.10's version, which pytest 9 reports as deprecated."""
    return pytestconfig.getoption("--base-url") or pytestconfig.getini("base_url") or None


def pytest_sessionstart(session: pytest.Session) -> None:
    """Remove screenshots left over from the previous run."""
    shutil.rmtree(SCREENSHOT_DIR, ignore_errors=True)


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item: pytest.Item):
    report = yield
    page = getattr(item, "funcargs", {}).get("page")
    if report.when == "call" and report.failed and page is not None:
        SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
        name = re.sub(r"[^\w.-]+", "_", item.nodeid).strip("_")
        try:
            image = page.screenshot(path=SCREENSHOT_DIR / f"{name}.png", full_page=True)
        except PlaywrightError as error:
            # A crashed or closed page must not hide the original failure.
            report.sections.append(("Screenshot", f"Could not capture: {error}"))
        else:
            encoded = base64.b64encode(image).decode()
            report.extras = [*getattr(report, "extras", []), pytest_html.extras.png(encoded)]
    return report


def pytest_html_report_title(report) -> None:
    report.title = "E2E and Accessibility Test Report"
