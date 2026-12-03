"""TS equivalent: step-definitions/ui/signup.steps.ts

pytest-bdd passes regex captures to the function by NAME, so each capture group
is named with (?P<name>...) and matches a parameter of the same name.
`world` is not captured from the step text: pytest injects it as a fixture.
"""
from pytest_bdd import parsers, then, when

from setup.world import World


@when(parsers.re(r'^I fill the form with name "(?P<name>[^"]+)", email "(?P<email>[^"]+)", password "(?P<password>[^"]+)"$'))
def fill_form(world: World, name: str, email: str, password: str) -> None:
    world.signup.fill_form(name, email, password)


@when(parsers.re(r"^I submit the sign up form$"))
def submit_form(world: World) -> None:
    world.signup.submit()


@then(parsers.re(r"^the invalid password label is displayed$"))
def password_error_displayed(world: World) -> None:
    assert world.signup.is_password_error_visible() is True
