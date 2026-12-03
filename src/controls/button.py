"""TS equivalent: src/controls/Button.ts"""
from src.controls.base_control import BaseControl


class Button(BaseControl):
    def click(self) -> None:
        self._locator.click()
