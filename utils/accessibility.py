"""Accessibility scanning built on axe-core."""

from collections.abc import Collection

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import Page

WCAG_TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]

# (axe rule id, CSS target) of a violation that is already reported and accepted.
KnownIssue = tuple[str, str]


def find_violations(page: Page, known_issues: Collection[KnownIssue] = ()) -> list[str]:
    """Return one readable line per WCAG A/AA violation not in ``known_issues``."""
    options = {"runOnly": {"type": "tag", "values": WCAG_TAGS}}
    results = Axe().run(page, options=options).response

    found = []
    for violation in results["violations"]:
        for node in violation["nodes"]:
            target = " ".join(str(part) for part in node["target"])
            if (violation["id"], target) not in known_issues:
                found.append(
                    f"[{violation['impact']}] {violation['id']} at {target}: "
                    f"{violation['help']} ({violation['helpUrl']})"
                )
    return found


def assert_accessible(page: Page, known_issues: Collection[KnownIssue] = ()) -> None:
    violations = find_violations(page, known_issues)
    assert not violations, (
        f"{len(violations)} accessibility violation(s) on {page.url}:\n" + "\n".join(violations)
    )
