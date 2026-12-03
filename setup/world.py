"""Per-scenario container for the browser objects and action classes.

TS equivalent: setup/world.ts

Cucumber creates a World for each scenario and steps reach it through `this`.
pytest has no `this`: the `world` fixture in setup/hooks.py builds one of these
per scenario, and each step definition asks for it by naming a `world` parameter.

To add a new action class, edit only this file:
  1. import it
  2. declare the field
  3. create it in init_support_actions()
"""
from dataclasses import dataclass, field

from playwright.sync_api import Browser, BrowserContext, Page

from src.actions.browser_actions import BrowserActions
from src.actions.signup_actions import SignupActions


@dataclass
class World:
    browser: Browser
    context: BrowserContext
    page: Page
    # field(init=False): not a constructor argument; set in init_support_actions().
    browser_actions: BrowserActions = field(init=False)
    signup: SignupActions = field(init=False)

    def init_support_actions(self, page: Page) -> None:
        self.browser_actions = BrowserActions(page)
        self.signup = SignupActions(page)
