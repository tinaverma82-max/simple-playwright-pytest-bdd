"""Regex captures are passed to the function by NAME, so each capture group
is named with (?P<name>...) and matches a parameter of the same name.
`world` is not captured from the step text: pytest injects it as a fixture.
"""
from pytest_bdd import parsers, then, when

from setup.world import World


@when(parsers.re(r'^I log in with username "(?P<username>[^"]+)" and password "(?P<password>[^"]+)"$'))
def log_in(world: World, username: str, password: str) -> None:
    world.login.log_in(username, password)


@then(parsers.re(r"^the invalid password error is displayed$"))
def invalid_password_error_displayed(world: World) -> None:
    assert world.login.is_invalid_password_error_visible() is True
