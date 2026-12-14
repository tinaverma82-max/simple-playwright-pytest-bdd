"""Login flow. Builds its Page object and exposes flow methods to step definitions."""
from playwright.sync_api import Page

from src.pages.login_page import LoginPage


class LoginActions:
    def __init__(self, page: Page) -> None:
        self._login_page = LoginPage(page)

    def log_in(self, username: str, password: str) -> None:
        self._login_page.username.fill(username)
        self._login_page.password.fill(password)
        self._login_page.login_btn.click()

    def is_invalid_password_error_visible(self) -> bool:
        return self._login_page.is_invalid_password_error_visible()
