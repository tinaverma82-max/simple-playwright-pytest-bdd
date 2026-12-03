# AGENTS.md

Guidance for any agent (Copilot, Claude, Cursor, etc.) contributing to this repo.

## Stack

Python 3.10+ · pytest · pytest-bdd · Playwright sync API (browser and `APIRequestContext`). Run with `pytest`; API tests only: `pytest -m api`.

## Layer responsibilities (single responsibility — strict)

| Layer | Responsibility | Forbidden |
|---|---|---|
| **Feature** | Behavior in business language | Selectors, technical jargon |
| **Step def (UI)** | Translate Gherkin → call one UI action method: `world.<action>.<method>()` | Selectors, Playwright calls, business logic |
| **Step def (API precondition)** | `I set-up …` → call `api.<area>.<action>()`, assert the exact HTTP status, return data via `target_fixture` | UI interactions, `page` calls, business logic |
| **Step def (API test)** | `When` calls `api.<area>.<action>()` and returns the response via `target_fixture="response"`; `Then` asserts on `response` | Raw HTTP, hardcoded paths, business logic |
| **API action** (`src/api/actions/`) | Build request bodies (required fields, defaults, overrides, test data) and compose multi-call flows | Paths, raw HTTP, assertions |
| **API request** (`src/api/requests/`) | HTTP method and path per endpoint; takes a ready-made body | Building bodies, defaults, assertions |
| **API model** (`src/api/models/`) | Response contracts: required fields and types, checked in `from_json()` | HTTP calls |
| **Action** | Orchestrate flows through the Page | Defining selectors, raw `page.locator(...)` |
| **Page** | Own selectors, create Controls, page-level lookups | Orchestration, navigation flows |
| **Control (simple)** | Element interactions (`Button.click()`, `Textfield.fill()`); selector comes from the Page | Defining selectors, knowing about pages |
| **Control (complex)** | Composite widgets (iframes, tables, modals); take a root anchor from the Page and own their inner selectors | Business meaning, leaking inner selectors |

## Step-definition rules (hard)

1. Use `parsers.re(r"^...$")` with **named** groups: `(?P<name>[^"]+)`. No other parser types.
2. **≤ 5 lines per body.**
3. No selectors, no `page.locator(...)`, no raw HTTP in step files.
4. UI steps assert `True`/`False` only: `assert world.signup.is_x() is True`.
5. API precondition steps start with `I set-up …` and assert an explicit status code (`201`, `200`, `204`), never `< 400`.
6. Every new step module must be listed in `pytest_plugins` in `conftest.py`.
7. API steps ask for the `api` fixture, not `world`, so API-only scenarios never launch a browser.
8. Tag each scenario with its requirement ID (`@REQ-...`, listed in `requirements/requirements.csv`) and API scenarios with `@api`.

## Python conventions

- `snake_case` for functions, methods, variables and files; `PascalCase` for classes.
- Type-hint every function signature.
- Internal attributes start with `_`.
- Catch specific exceptions (`PlaywrightTimeoutError`), never a bare `except:`.
- Setup and teardown live in fixtures (`setup/hooks.py`); teardown goes after `yield`.

## Behavioral expectations for agents

- Plan before changing code: read the affected files and state the approach first.
- Prefer existing libraries (Playwright, pytest plugins) over custom helpers.
- Keep config in `pytest.ini` or environment variables, not hardcoded.
- Don't add AI attribution trailers to commits unless asked.
- Build only what current tests need.
