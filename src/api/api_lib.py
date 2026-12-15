"""Entry point step definitions use: api.<area>.<action>(...).

To add an area:
  1. src/api/requests/<area>_request.py  - method and path for each endpoint
  2. src/api/actions/<area>_actions.py   - builds bodies and calls the request class
  3. import the actions class here and add: self.<area> = <Area>Actions(<Area>Request(client))
"""
from playwright.sync_api import APIRequestContext

from src.api.actions.users_actions import UsersActions
from src.api.api_client import ApiClient
from src.api.requests.users_request import UsersRequest


class ApiLib:
    def __init__(self, request: APIRequestContext) -> None:
        client = ApiClient(request)
        self.users = UsersActions(UsersRequest(client))
