"""The only place selectors live for the sign-up page.

TS equivalent: src/pages/signup_page.ts
"""
from playwright.sync_api import Page
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from src.controls.button import Button
from src.controls.checkbox import Checkbox
from src.controls.textfield import Textfield


class SignupPage:
    _PASSWORD_ERROR_SELECTOR = "#password-error.show"

    def __init__(self, page: Page) -> None:
        self._page = page
        self.full_name = Textfield(page, "#user_full_name")
        self.email = Textfield(page, "#user_email_login")
        self.password = Textfield(page, "#user_password")
        self.terms = Checkbox(page, "#tnc_checkbox")
        self.submit_btn = Button(page, "#user_submit")

    def is_password_error_visible(self) -> bool:
        error = self._page.locator(self._PASSWORD_ERROR_SELECTOR).first
        try:
            error.wait_for(state="visible", timeout=5000)
            return True
        except PlaywrightTimeoutError:
            return False
