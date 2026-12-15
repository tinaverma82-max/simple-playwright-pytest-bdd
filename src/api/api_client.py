"""Thin HTTP client over Playwright's APIRequestContext.

Request classes (src/api/requests) call this; step definitions never do.
Using Playwright for HTTP means UI and API tests share one dependency and one
tracing/reporting story, and API tests run without launching a browser.
"""
from typing import Any

from playwright.sync_api import APIRequestContext, APIResponse


class ApiClient:
    def __init__(self, request: APIRequestContext) -> None:
        self._request = request

    def get(self, path: str, params: dict[str, Any] | None = None) -> APIResponse:
        return self._request.get(path, params=params)

    def post(self, path: str, body: dict[str, Any]) -> APIResponse:
        # A dict is serialized to JSON and Content-Type is set to application/json.
        return self._request.post(path, data=body)

    def delete(self, path: str) -> APIResponse:
        return self._request.delete(path)
