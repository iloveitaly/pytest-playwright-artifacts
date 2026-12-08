"""Typing smoke tests verified statically by ty and executed by pytest."""

import re
from pathlib import Path
from typing import assert_type

import pytest
from playwright.sync_api import ConsoleMessage

import pytest_playwright_artifacts
from pytest_playwright_artifacts import (
    __version__,
    assert_no_console_errors,
    clear_console_errors,
)
from pytest_playwright_artifacts.plugin import (
    FailureInfo,
    PlaywrightConfig,
    StructuredConsoleLog,
    extract_failure_info,
    extract_structured_log,
    format_console_msg,
    strip_ansi,
    write_console_logs,
    write_failure_summary,
)
from pytest_playwright_artifacts.version import get_version, is_local_source_checkout


def _check_console_assertion_types(request: pytest.FixtureRequest) -> None:
    assert_type(assert_no_console_errors(request), None)
    assert_type(
        assert_no_console_errors(
            request,
            ignore=["pattern", re.compile("pattern"), {"file": "app.js"}],
            skip_defaults=True,
            error_levels=["error", "warning"],
        ),
        None,
    )
    assert_type(clear_console_errors(request), None)


def _check_plugin_helper_types(
    msg: ConsoleMessage,
    rep: pytest.TestReport,
    call: pytest.CallInfo[object],
    item: pytest.Item,
    config: PlaywrightConfig,
    per_test_dir: Path,
) -> None:
    structured = extract_structured_log(msg)
    assert_type(structured, StructuredConsoleLog)
    assert_type(format_console_msg(structured), str)

    failure_info = extract_failure_info(rep, call, item)
    assert_type(failure_info, FailureInfo)
    assert_type(write_failure_summary(per_test_dir, item, rep, failure_info), Path)
    assert_type(
        write_console_logs(per_test_dir, config, item.nodeid, single_test=True),
        Path | None,
    )


def test_public_export_types(request: pytest.FixtureRequest) -> None:
    assert_type(__version__, str)
    assert_type(pytest_playwright_artifacts.__version__, str)
    assert_type(get_version(), str)
    assert_type(is_local_source_checkout(), bool)
    assert_type(strip_ansi("\x1b[31mhi\x1b[0m"), str)
    assert_type(clear_console_errors(request), None)
    assert_type(assert_no_console_errors(request), None)
