"""Page-level navigation helper.

TS equivalent: src/controls/Browser.ts

Note: this is NOT Playwright's Browser class. The name clash exists in the TS repo too;
where both are needed (setup/hooks.py), Playwright's class is imported as PlaywrightBrowser.
"""
from playwright.sync_api import Page


class Browser:
    def __init__(self, page: Page) -> None:
        self._page = page

    def go_to(self, url: str) -> None:
        self._page.goto(url, wait_until="domcontentloaded")

    def current_url(self) -> str:
        return self._page.url
