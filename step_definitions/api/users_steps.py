"""API test steps for the /users resource.

`When` steps return the response with target_fixture="response";
`Then` steps (response_steps.py) ask for `response` and assert on it.
"""
from playwright.sync_api import APIResponse
from pytest_bdd import parsers, when

from src.api.api_lib import ApiLib


@when(parsers.re(r'^I create a user named "(?P<name>[^"]+)" with email "(?P<email>[^"]+)"$'), target_fixture="response")
def create_user(api: ApiLib, name: str, email: str) -> APIResponse:
    return api.users.create(name=name, email=email, username=name.lower().replace(" ", "."))


@when(parsers.re(r"^I request the user with id (?P<user_id>\d+)$"), target_fixture="response")
def get_user(api: ApiLib, user_id: str) -> APIResponse:
    return api.users.get(int(user_id))
