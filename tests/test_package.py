"""Verify that the installed package and its scaffold can be imported."""

from importlib import import_module

import pytest


@pytest.mark.parametrize(
    "module_name",
    [
        "codeguard",
        "codeguard.analysis",
        "codeguard.mutation",
        "codeguard.generation",
        "codeguard.execution",
        "codeguard.ranking",
        "codeguard.evaluation",
    ],
)
def test_package_import(module_name: str) -> None:
    assert import_module(module_name).__name__ == module_name
