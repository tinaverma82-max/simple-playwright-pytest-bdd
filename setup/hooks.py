"""Browser lifecycle, written as pytest fixtures.

  `browser` fixture: launched once per run (scope="session"), closed after `yield`.
  `world` fixture:   built once per scenario (default scope), torn down after `yield`.
  `api` fixture:     an API client per scenario; it doesn't depend on `browser`, so
                     a scenario that only asks for `api` never launches Chromium.

Code after `yield` always runs, even if the scenario fails.
"""
import os
from collections.abc import Iterator

import pytest
from playwright.sync_api import Browser as PlaywrightBrowser
from playwright.sync_api import APIRequestContext, Playwright, sync_playwright

from setup.world import World
from src.api.api_lib import ApiLib

DEFAULT_TIMEOUT_MS = 60 * 1000
API_BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")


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


@pytest.fixture(scope="session")
def api_request_context(playwright_instance: Playwright) -> Iterator[APIRequestContext]:
    request = playwright_instance.request.new_context(
        base_url=API_BASE_URL,
        extra_http_headers={"Accept": "application/json"},
        timeout=DEFAULT_TIMEOUT_MS,
    )
    yield request
    request.dispose()


@pytest.fixture
def api(api_request_context: APIRequestContext) -> ApiLib:
    return ApiLib(api_request_context)
