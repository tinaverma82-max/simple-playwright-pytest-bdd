"""Browser lifecycle, written as pytest fixtures.

TS equivalent: setup/hooks.ts

  TS hook        -> pytest fixture here
  BeforeAll      -> `browser` fixture, code before `yield`  (scope="session": once per run)
  AfterAll       -> `browser` fixture, code after `yield`
  Before         -> `world` fixture, code before `yield`    (default scope: once per scenario)
  After          -> `world` fixture, code after `yield`

Code after `yield` always runs, even if the scenario fails, like an After hook.
"""
import os
from collections.abc import Iterator

import pytest
from playwright.sync_api import Browser as PlaywrightBrowser
from playwright.sync_api import Playwright, sync_playwright

from setup.world import World

DEFAULT_TIMEOUT_MS = 60 * 1000  # TS: setDefaultTimeout(60 * 1000)


@pytest.fixture(scope="session")
def playwright_instance() -> Iterator[Playwright]:
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="session")
def browser(playwright_instance: Playwright) -> Iterator[PlaywrightBrowser]:
    # TS runs headed (headless: false). Set HEADLESS=true for CI.
    headless = os.getenv("HEADLESS", "false").lower() == "true"
    browser = playwright_instance.chromium.launch(headless=headless)
    yield browser
    browser.close()


@pytest.fixture
def world(browser: PlaywrightBrowser) -> Iterator[World]:
    context = browser.new_context()
    context.set_default_timeout(DEFAULT_TIMEOUT_MS)
    page = context.new_page()

    world = World(browser=browser, context=context, page=page)
    world.init_support_actions(page)

    yield world

    page.close()
    context.close()
