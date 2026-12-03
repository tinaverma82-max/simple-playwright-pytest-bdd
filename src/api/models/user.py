"""The User contract: which fields a user response must have, and their types.

A lightweight contract check with no extra dependency. If the service drops a field
or changes its type, from_json() fails with a message that names the field.
"""
from dataclasses import dataclass, fields
from typing import Any


class ContractError(AssertionError):
    """Raised when a response body doesn't match the expected contract."""


@dataclass(frozen=True)
class User:
    id: int
    name: str
    email: str

    @classmethod
    def from_json(cls, data: dict[str, Any]) -> "User":
        for f in fields(cls):
            if f.name not in data:
                raise ContractError(f"User contract: missing field '{f.name}' in {data}")
            if not isinstance(data[f.name], f.type):
                raise ContractError(
                    f"User contract: '{f.name}' should be {f.type.__name__}, "
                    f"got {type(data[f.name]).__name__} ({data[f.name]!r})"
                )
        return cls(**{f.name: data[f.name] for f in fields(cls)})
