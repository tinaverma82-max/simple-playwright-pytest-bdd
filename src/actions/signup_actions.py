"""Sign-up flow. Builds its Page object and exposes flow methods to step definitions.

TS equivalent: src/actions/signup_actions.ts
"""
from playwright.sync_api import Page

from src.pages.signup_page import SignupPage


class SignupActions:
    def __init__(self, page: Page) -> None:
        self._signup_page = SignupPage(page)

    def fill_form(self, name: str, email: str, password: str) -> None:
        self._signup_page.full_name.fill(name)
        self._signup_page.email.fill(email)
        self._signup_page.password.fill(password)
        self._signup_page.password.blur()

    def accept_terms(self) -> None:
        self._signup_page.terms.check()

    def submit(self) -> None:
        self._signup_page.submit_btn.click()

    def is_password_error_visible(self) -> bool:
        return self._signup_page.is_password_error_visible()
