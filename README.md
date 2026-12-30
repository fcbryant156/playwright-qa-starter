# Playwright QA Starter

[![Playwright tests](https://github.com/fcbryant156/playwright-qa-starter/actions/workflows/playwright.yml/badge.svg?branch=main)](https://github.com/fcbryant156/playwright-qa-starter/actions/workflows/playwright.yml)

An end-to-end and accessibility test template built with Python, Playwright, and pytest. It runs real browser tests against [example.com](https://example.com) and [playwright.dev](https://playwright.dev), and it is structured so you can swap in your own site.

## What it does

- **Page Object Model:** locators and actions live in `pages/`, assertions live in `tests/`.
- **Accessibility scans:** axe-core checks pages against WCAG 2.0, 2.1, and 2.2 A/AA rules.
- **Failure evidence:** each failed browser test produces a full-page screenshot, embedded in the HTML report, and a Playwright trace.
- **Isolation:** every test gets a new browser context, so cookies and sessions never carry over.
- **CI:** GitHub Actions runs the suite on Ubuntu and uploads the report, screenshots, and traces.

## Setup

You need Python 3.15, the version the suite is tested with.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
```

On Linux, use `python -m playwright install --with-deps chromium` to include system libraries.

## Running tests

| Command | What it runs |
| --- | --- |
| `pytest` | Everything |
| `pytest -m smoke` | Critical paths only |
| `pytest -m a11y` | Accessibility scans only |
| `pytest --headed --slowmo 500` | Everything, in a visible, slowed-down browser |

The tests use live websites, so they need internet access and can fail if a site changes.

### Results

| Path | Contents |
| --- | --- |
| `reports/report.html` | Self-contained HTML report |
| `reports/screenshots/` | Full-page screenshots of failed tests |
| `test-results/` | Traces of failed tests |

Open a trace with `playwright show-trace test-results/<test-name>/trace.zip`.

Screenshots and traces can capture anything on the page, including session data. Review them before sharing.

## Architecture

```text
.
├── .github/workflows/playwright.yml   CI pipeline
├── pages/                             Page objects: locators and actions
│   ├── base_page.py                   Shared navigation and HTTP status check
│   ├── example_page.py
│   └── playwright_page.py
├── tests/                             Test scenarios and assertions
│   ├── test_accessibility.py
│   ├── test_example.py
│   └── test_playwright_dev.py
├── utils/accessibility.py             axe-core scan and known-issue filter
├── conftest.py                        Failure screenshots and report setup
├── pytest.ini                         Default options and markers
└── requirements.txt                   Pinned direct dependencies
```

```mermaid
flowchart LR
    T[Tests] --> P[Page objects] --> B[Chromium]
    T --> A[Accessibility scan] --> B
    T -- on failure --> C[conftest.py] --> R[Screenshot and HTML report]
```

### Design choices

- **User-facing locators:** page objects use roles and visible text instead of CSS classes, so tests survive most markup changes.
- **No fixed sleeps:** tests rely on Playwright's auto-waiting and retrying assertions.
- **Narrow accessibility baseline:** a known violation is accepted only for one rule on one element. Anything new fails the test.

The baseline currently has one entry. The search button on playwright.dev has an accessible name that does not contain its visible text (WCAG 2.5.3).

Automated scans find only some accessibility problems. Keyboard and screen reader testing still need a person.

## Adapting it to your site

1. Add a class in `pages/` that extends `BasePage` and sets `URL`.
2. Define its locators in `__init__` and its actions as methods.
3. Write tests that use the class and assert with `expect`.
4. Add the class to the list in `tests/test_accessibility.py`.

Keep credentials in environment variables or GitHub Actions secrets. Git ignores `.env` files.
