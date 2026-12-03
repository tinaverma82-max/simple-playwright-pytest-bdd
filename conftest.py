"""Registers the hooks and step definitions with pytest.

pytest loads every module listed here before collecting tests,
so fixtures and steps defined in them are available to all scenarios.
"""
pytest_plugins = [
    "setup.hooks",
    "step_definitions.api.setup_steps",
    "step_definitions.api.users_steps",
    "step_definitions.api.response_steps",
    "step_definitions.browser.browser_steps",
    "step_definitions.ui.signup_steps",
]
