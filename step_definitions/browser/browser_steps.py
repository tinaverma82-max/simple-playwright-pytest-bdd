"""TS equivalent: step-definitions/browser/browser.steps.ts"""
from pytest_bdd import given, parsers

from setup.world import World


@given(parsers.re(r'^I navigate to "(?P<url>[^"]+)"$'))
def navigate_to(world: World, url: str) -> None:
    world.browser_actions.navigate_to(url)
