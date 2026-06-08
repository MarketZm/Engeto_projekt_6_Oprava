import pytest
from playwright.sync_api import Page


@pytest.fixture(autouse=True)
def accept_cookies(page: Page):
    """Otevře homepage a přijme cookie souhlas (Cookiebot) před každým testem."""
    page.goto("https://www.medevio.cz/")
    try:
        page.locator("#CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll").click(timeout=3000)
    except Exception:
        pass
