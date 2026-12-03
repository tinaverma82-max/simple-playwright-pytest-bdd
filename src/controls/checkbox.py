"""TS equivalent: src/controls/Checkbox.ts"""
from src.controls.base_control import BaseControl


class Checkbox(BaseControl):
    def check(self) -> None:
        self._locator.check()
