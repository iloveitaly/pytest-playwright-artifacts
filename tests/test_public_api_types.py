"""Pin public return types so they cannot regress to Unknown."""

from typing import assert_type

import pytest

import pytest_playwright_artifacts
from pytest_playwright_artifacts import assert_no_console_errors, clear_console_errors


def test_public_api_return_types(request: pytest.FixtureRequest) -> None:
    assert_type(pytest_playwright_artifacts.__version__, str)
    assert_type(clear_console_errors(request), None)
    assert_type(assert_no_console_errors(request), None)
