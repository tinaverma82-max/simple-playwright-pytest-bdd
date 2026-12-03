"""Precondition steps: `I set-up …`. They prepare data through the API and assert the
exact HTTP status in the same step, so a failed setup stops the scenario right here.

target_fixture="user" makes the returned User available to later steps that ask for `user`.
"""
from pytest_bdd import given, parsers

from src.api.api_lib import ApiLib
from src.api.models.user import User


@given(parsers.re(r'^I set-up a user as "(?P<username>[^"]+)"$'), target_fixture="user")
def set_up_user(api: ApiLib, username: str) -> User:
    response = api.users.create(name=username, email=f"{username}@example.com", username=username)
    assert response.status == 201, f"User setup failed: {response.status} {response.text()}"
    return User.from_json(response.json())
