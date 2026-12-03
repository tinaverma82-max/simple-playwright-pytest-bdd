"""TS equivalent: src/actions/browser_actions.ts"""
from playwright.sync_api import Page

from src.controls.browser import Browser


class BrowserActions:
    def __init__(self, page: Page) -> None:
        self._browser = Browser(page)

    def navigate_to(self, url: str) -> None:
        self._browser.go_to(url)
