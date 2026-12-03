"""Endpoint definitions for /users: HTTP method and path only.

The body arrives ready-made from the action layer, so adding, renaming or
defaulting a payload field never changes this file.
"""
from typing import Any

from playwright.sync_api import APIResponse

from src.api.api_client import ApiClient


class UsersRequest:
    _PATH = "/users"

    def __init__(self, client: ApiClient) -> None:
        self._client = client

    def create(self, body: dict[str, Any]) -> APIResponse:
        return self._client.post(self._PATH, body)

    def get(self, user_id: int) -> APIResponse:
        return self._client.get(f"{self._PATH}/{user_id}")

    def delete(self, user_id: int) -> APIResponse:
        return self._client.delete(f"{self._PATH}/{user_id}")
