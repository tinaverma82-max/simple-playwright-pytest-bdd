# simple-py-test-automation-framework

A layered BDD test automation framework: Gherkin features, step definitions, actions, pages and controls.
Stack: **Python 3.10+ · pytest · pytest-bdd · Playwright (sync API)**.

## Setup and run

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium

pytest                             # headed
HEADLESS=true pytest               # headless, for CI
pytest -k password                 # run scenarios whose name matches "password"
```

A JSON test report is written to `reports/report.json`.

## Project structure

| Path | Purpose |
|---|---|
| `features/` | Gherkin `.feature` files describing behavior in business language |
| `pytest.ini` + `conftest.py` | Config lives in `pytest.ini`; `conftest.py` loads hooks and step modules |
| `tests/test_signup.py` | pytest only collects `test_*.py`, so `scenarios("signup.feature")` turns each scenario into a test |
| `setup/world.py` | A `@dataclass` holding the page and the action objects for one scenario |
| `setup/hooks.py` | Fixtures: `browser` (session scope) and `world` (per scenario); teardown goes after `yield` |
| `step_definitions/` | Steps receive `world` as a parameter, injected by pytest; regex captures are passed **by name** (`(?P<name>...)`) |
| `src/actions/` | Orchestrate flows through a Page |
| `src/pages/` | Own selectors and create Controls |
| `src/controls/` | Element wrappers; `BaseControl(ABC)` is the abstract base, `self._locator` the internal locator |

Assertions use plain `assert x is True`; pytest prints the values on failure. Waits catch the specific `PlaywrightTimeoutError`, not everything.

## Python concepts this repo teaches

1. **Fixtures and `yield`**: setup, teardown and scope (`setup/hooks.py`). This is the core of pytest.
2. **Dependency injection by parameter name**: pytest matches a function parameter to a fixture with the same name.
3. **Dataclasses**: `@dataclass` and `field(init=False)` (`setup/world.py`).
4. **Packages and imports**: `__init__.py` files, and `pythonpath = .` in `pytest.ini`.
5. **Type hints**: `-> None`, `Iterator[World]`, and why they're optional in Python but worth using.
6. **Exceptions**: catching a specific exception type.

## Adding a new test

1. Write the `.feature` file in `features/`.
2. Build the Page (`src/pages/<area>_page.py`). It owns the selectors and creates the Controls.
3. Build the Action (`src/actions/<area>_actions.py`). Its constructor takes `page` and creates the Page.
4. Wire it into `setup/world.py`: import it, declare the field, create it in `init_support_actions()`.
5. Write step definitions in the right `step_definitions/` subfolder, and add the module to `pytest_plugins` in `conftest.py`.
6. If it's a new feature file, add `tests/test_<area>.py` with `scenarios("<area>.feature")`.
7. Run `pytest`.
