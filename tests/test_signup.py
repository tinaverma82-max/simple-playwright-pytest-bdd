"""Turns every scenario in features/signup.feature into a pytest test.

pytest only collects test_*.py files, so each feature file needs this line.
"""
from pytest_bdd import scenarios

scenarios("signup.feature")
