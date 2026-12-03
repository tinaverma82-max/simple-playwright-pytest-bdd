"""Turns every scenario in features/signup.feature into a pytest test.

There is no TS equivalent: cucumber-js finds feature files through cucumber.js,
while pytest only collects test_*.py files, so each feature file needs this line.
"""
from pytest_bdd import scenarios

scenarios("signup.feature")
