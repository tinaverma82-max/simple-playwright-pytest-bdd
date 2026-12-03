"""Registers the hooks and step definitions with pytest.

TS equivalent: the `require` list in cucumber.js.
pytest loads every module listed here before collecting tests,
so fixtures and steps defined in them are available to all scenarios.
"""
pytest_plugins = [
    "setup.hooks",
    "step_definitions.api.example_steps",
    "step_definitions.browser.browser_steps",
    "step_definitions.ui.signup_steps",
]
