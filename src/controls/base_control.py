"""Shared base for simple UI controls.

TS equivalent: src/controls/BaseControl.ts
"""
from abc import ABC

from playwright.sync_api import Locator, Page


class BaseControl(ABC):
    """Wraps a Playwright Locator. The Page owns the selector and passes it in.

    Inheriting from ABC marks this class as abstract, like `abstract class` in TS:
    tests create a Textfield, Button or Checkbox, never a BaseControl directly.
    """

    def __init__(self, page: Page, selector: str) -> None:
        # A single leading underscore means "protected" by convention.
        # Subclasses use it; step definitions and pages should not.
        self._locator: Locator = page.locator(selector)

    def is_visible(self) -> bool:
        return self._locator.is_visible()

    def is_displayed(self) -> bool:
        # Kept for parity with the TS version, where it duplicates is_visible().
        return self.is_visible()

    def is_enabled(self) -> bool:
        return self._locator.is_enabled()

    def is_disabled(self) -> bool:
        return self._locator.is_disabled()
