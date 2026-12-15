"""Turns every scenario in features/users_api.feature into a pytest test."""
from pytest_bdd import scenarios

scenarios("users_api.feature")
