"""User operations that step definitions call: builds request bodies and composes calls.

Payload knowledge lives here: required fields, defaults and generated test data.
Steps pass only what the scenario cares about; anything else gets a default,
and **overrides lets a step set any extra field without changing this class.
"""
from typing import Any

from playwright.sync_api import APIResponse

from src.api.requests.users_request import UsersRequest


class UsersActions:
    def __init__(self, request: UsersRequest) -> None:
        self._request = request

    def create_user(self, name: str, email: str | None = None, **overrides: Any) -> APIResponse:
        handle = name.lower().replace(" ", ".")
        body = {"name": name, "email": email or f"{handle}@example.com", "username": handle, **overrides}
        return self._request.create(body)

    def get_user(self, user_id: int) -> APIResponse:
        return self._request.get(user_id)

    def delete_user(self, user_id: int) -> APIResponse:
        return self._request.delete(user_id)
