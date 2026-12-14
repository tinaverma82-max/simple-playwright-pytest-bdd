"""The only place selectors live for the login page."""
from playwright.sync_api import Page
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from src.controls.button import Button
from src.controls.textfield import Textfield


class LoginPage:
    _ERROR_SELECTOR = "#flash.error"
    _INVALID_PASSWORD_TEXT = "Your password is invalid!"

    def __init__(self, page: Page) -> None:
        self._page = page
        self.username = Textfield(page, "#username")
        self.password = Textfield(page, "#password")
        self.login_btn = Button(page, "button[type='submit']")

    def is_invalid_password_error_visible(self) -> bool:
        error = self._page.locator(self._ERROR_SELECTOR, has_text=self._INVALID_PASSWORD_TEXT)
        try:
            error.wait_for(state="visible", timeout=5000)
            return True
        except PlaywrightTimeoutError:
            return False
