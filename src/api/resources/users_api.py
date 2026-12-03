"""Endpoints for the /users resource. The API-side equivalent of a Page object:
the only place these paths and payload shapes live."""
from playwright.sync_api import APIResponse

from src.api.api_client import ApiClient


class UsersApi:
    _PATH = "/users"

    def __init__(self, client: ApiClient) -> None:
        self._client = client

    def create(self, name: str, email: str, username: str) -> APIResponse:
        return self._client.post(self._PATH, {"name": name, "email": email, "username": username})

    def get(self, user_id: int) -> APIResponse:
        return self._client.get(f"{self._PATH}/{user_id}")

    def delete(self, user_id: int) -> APIResponse:
        return self._client.delete(f"{self._PATH}/{user_id}")
