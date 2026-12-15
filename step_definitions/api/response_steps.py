"""Generic assertions on the `response` fixture produced by a When step."""
from playwright.sync_api import APIResponse
from pytest_bdd import parsers, then

from src.api.models.user import User


@then(parsers.re(r"^the response status is (?P<status>\d{3})$"))
def response_status_is(response: APIResponse, status: str) -> None:
    assert response.status == int(status), f"Expected {status}, got {response.status}: {response.text()}"


@then(parsers.re(r"^the response matches the user contract$"))
def response_matches_user_contract(response: APIResponse) -> None:
    User.from_json(response.json())


@then(parsers.re(r'^the response user is named "(?P<name>[^"]+)"$'))
def response_user_is_named(response: APIResponse, name: str) -> None:
    assert User.from_json(response.json()).name == name
