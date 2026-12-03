# simple-py-test-automation-framework

[![tests](https://github.com/tinaverma82-max/simple-playwright-pytest-bdd/actions/workflows/tests.yml/badge.svg)](https://github.com/tinaverma82-max/simple-playwright-pytest-bdd/actions/workflows/tests.yml)

A layered BDD test automation framework for UI and API tests: Gherkin features, step definitions, actions, pages and controls, with requirements traceability and CI.
Stack: **Python 3.10+ · pytest · pytest-bdd · Playwright (sync API)**.

## Background

This architecture follows the layered pattern Henrry Salinas designed at Synack, which I adopted and scaled for the test automation frameworks at Abbott. His public TypeScript reference implementation is [simple-ts-test-automation-framework](https://github.com/HenrrySalinasJala/simple-ts-test-automation-framework). This repo is my Python implementation: it replaces the Cucumber World and hooks with pytest fixtures and adds API automation, requirements traceability and CI.

## Setup and run

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium

pytest                             # headed
HEADLESS=true pytest               # headless, for CI
pytest -m api                      # API tests only (no browser needed)
pytest -k password                 # run scenarios whose name matches "password"
API_BASE_URL=https://... pytest    # point API tests at another environment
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
| `src/api/` | API layer: `ApiLib` (what steps call) → actions (build bodies) → requests (method + path) → `ApiClient` (Playwright `APIRequestContext`) |
| `src/api/models/` | Response contracts: `User.from_json()` checks required fields and types |
| `requirements/requirements.csv` | Requirement IDs and descriptions |
| `tools/traceability.py` | Builds the requirement → scenario → result matrix |
| `.github/workflows/tests.yml` | CI: runs the suite headless, publishes the traceability matrix, uploads the report |

Assertions use plain `assert x is True`; pytest prints the values on failure. Waits catch the specific `PlaywrightTimeoutError`, not everything.

## API tests

API tests run against [JSONPlaceholder](https://jsonplaceholder.typicode.com), a public demo API, by default. It accepts writes and returns realistic status codes but doesn't store data.

- `I set-up …` precondition steps create data through the API, assert the exact status code (for example `201`), and pass the created object to later steps with `target_fixture`.
- `When` steps return the response with `target_fixture="response"`; `Then` steps ask for `response` and assert on it.
- Actions build request bodies; request classes only know the method and path. A payload change touches the action, never the request class or the steps:

  | API class | Job | UI equivalent |
  |---|---|---|
  | `ApiLib` (`api.users`) | What steps call | `World` |
  | `UsersActions` | Builds bodies: defaults, overrides, test data | Action |
  | `UsersRequest` | Method and path for each endpoint | Page |
  | `ApiClient` | Sends the request through Playwright | Control |

- Contract checks: `User.from_json()` fails with a message naming any missing field or wrong type.
- API steps use the `api` fixture, not `world`, so API-only scenarios never launch a browser.

## Requirements traceability

Each scenario is tagged with the requirement it covers (`@REQ-SIGNUP-001`). After a run:

```bash
python tools/traceability.py            # requirement -> scenario -> result matrix
python tools/traceability.py --strict   # exit 1 if a requirement has no test
```

`REQ-SIGNUP-002` intentionally has no test, to show how a coverage gap is reported. In CI, the matrix is published to the job summary.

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
7. Tag the scenario with its requirement ID and add the ID to `requirements/requirements.csv`.
8. Run `pytest`.
