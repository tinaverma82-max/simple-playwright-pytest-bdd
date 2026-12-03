# simple-py-test-automation-framework

A Python port of `simple-ts-test-automation-framework`: same layers, same feature file, same selectors.
Stack: **Python 3.10+ · pytest · pytest-bdd · Playwright (sync API)**.

## Setup and run

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium

pytest                             # headed, like the TS repo
HEADLESS=true pytest               # headless, for CI
pytest -k password                 # run scenarios whose name matches "password"
```

A Cucumber-style JSON report is written to `reports/cucumber_report.json`.

## TypeScript → Python map

| TypeScript repo | Python repo | What changed |
|---|---|---|
| `features/signup.feature` | `features/signup.feature` | Identical |
| `cucumber.js` | `pytest.ini` + `conftest.py` | Config lives in `pytest.ini`; `conftest.py` loads hooks and steps |
| *(none)* | `tests/test_signup.py` | pytest only collects `test_*.py`, so `scenarios("signup.feature")` turns each scenario into a test |
| `setup/world.ts` | `setup/world.py` | A `@dataclass`; no Cucumber base class |
| `setup/hooks.ts` | `setup/hooks.py` | Hooks become **fixtures**: `BeforeAll/AfterAll` → `browser` (session scope); `Before/After` → `world` (per scenario); teardown goes after `yield` |
| `this.signup.fillForm(...)` | `world.signup.fill_form(...)` | No `this`: steps receive `world` as a parameter, injected by pytest |
| `async function (this: World, name)` | `def fill_form(world, name)` | Sync API, so no `async`/`await`; regex captures are passed **by name** (`(?P<name>...)`) |
| `expect(x).toBe(true)` | `assert x is True` | Plain `assert`; pytest prints the values on failure |
| `src/actions`, `src/pages`, `src/controls` | same folders | `camelCase` → `snake_case`; `private` → leading `_` |
| `abstract class BaseControl` | `class BaseControl(ABC)` | `ABC` marks it abstract |
| `protected readonly locator` | `self._locator` | Leading underscore = "internal" by convention, not enforced |
| `catch {}` on `waitFor` | `except PlaywrightTimeoutError:` | Catch the specific error, not everything |
| `npm test` | `pytest` | |

## Python concepts this repo teaches

1. **Fixtures and `yield`**: setup, teardown and scope (`setup/hooks.py`). This is the core of pytest.
2. **Dependency injection by parameter name**: pytest matches a function parameter to a fixture with the same name.
3. **Dataclasses**: `@dataclass` and `field(init=False)` (`setup/world.py`).
4. **Packages and imports**: `__init__.py` files, and `pythonpath = .` in `pytest.ini`.
5. **Type hints**: `-> None`, `Iterator[World]`, and why they're optional in Python but worth using.
6. **Exceptions**: catching a specific exception type.

## Adding a new test

Same checklist as the TS repo, with Python names:

1. Write the `.feature` file in `features/`.
2. Build the Page (`src/pages/<area>_page.py`). It owns the selectors and creates the Controls.
3. Build the Action (`src/actions/<area>_actions.py`). Its constructor takes `page` and creates the Page.
4. Wire it into `setup/world.py`: import it, declare the field, create it in `init_support_actions()`.
5. Write step definitions in the right `step_definitions/` subfolder, and add the module to `pytest_plugins` in `conftest.py`.
6. If it's a new feature file, add `tests/test_<area>.py` with `scenarios("<area>.feature")`.
7. Run `pytest`.
