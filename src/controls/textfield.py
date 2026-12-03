"""TS equivalent: src/controls/Textfield.ts"""
from src.controls.base_control import BaseControl


class Textfield(BaseControl):
    def fill(self, value: str) -> None:
        self._locator.fill(value)

    def blur(self) -> None:
        self._locator.blur()
