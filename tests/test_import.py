"test pytest-playwright-artifacts"

import pytest_playwright_artifacts


def test_import() -> None:
    "test that the  can be imported"

    assert isinstance(pytest_playwright_artifacts.__name__, str)


def test_version() -> None:
    "test that the version is available"

    assert isinstance(pytest_playwright_artifacts.__version__, str)
