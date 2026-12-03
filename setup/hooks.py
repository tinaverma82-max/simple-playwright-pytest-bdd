"""Browser lifecycle, written as pytest fixtures.

  `browser` fixture: launched once per run (scope="session"), closed after `yield`.
  `world` fixture:   built once per scenario (default scope), torn down after `yield`.

Code after `yield` always runs, even if the scenario fails.
"""
import os
from collections.abc import Iterator

import pytest
from playwright.sync_api import Browser as PlaywrightBrowser
from playwright.sync_api import Playwright, sync_playwright

from setup.world import World

DEFAULT_TIMEOUT_MS = 60 * 1000


@pytest.fixture(scope="session")
def playwright_instance() -> Iterator[Playwright]:
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="session")
def browser(playwright_instance: Playwright) -> Iterator[PlaywrightBrowser]:
    # Runs headed by default. Set HEADLESS=true for CI.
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
