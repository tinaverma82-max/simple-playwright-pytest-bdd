"""TS equivalent: step-definitions/api/example.steps.ts

Still a stub, as in the TS repo. The real version should call an API lib
(for example world.api.users.create(...)) and assert the HTTP status code here.
"""
from pytest_bdd import given, parsers


@given(parsers.re(r'^I set-up a user as "(?P<user_identifier>[^"]+)"$'))
def set_up_user(user_identifier: str) -> None:
    assert user_identifier
