"""Entry point step definitions use: api.<resource>.<method>(...).

To add a resource: create src/api/resources/<name>_api.py and add one line below.
"""
from playwright.sync_api import APIRequestContext

from src.api.api_client import ApiClient
from src.api.resources.users_api import UsersApi


class ApiLib:
    def __init__(self, request: APIRequestContext) -> None:
        client = ApiClient(request)
        self.users = UsersApi(client)
