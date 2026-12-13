"""Automated tests for package import and OpsPilot AI CLI behavior."""

from __future__ import annotations

import shutil
import subprocess
import sys
from importlib.metadata import version
from pathlib import Path

import pytest

import opspilot


def _opspilot_executable() -> str:
    """Resolve the installed `opspilot` console entry point."""
    executable = shutil.which("opspilot")
    assert executable is not None, (
        "Console script 'opspilot' not found on PATH; run tests via `uv run pytest`."
    )
    return executable


def _run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    """Execute the installed `opspilot` console entry point."""
    return subprocess.run(
        [_opspilot_executable(), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def _run_module(*args: str) -> subprocess.CompletedProcess[str]:
    """Execute the package via `python -m opspilot`."""
    return subprocess.run(
        [sys.executable, "-m", "opspilot", *args],
        capture_output=True,
        text=True,
        check=False,
    )


def test_package_import_and_single_source_version() -> None:
    """Package imports from the src layout and matches distribution metadata."""
    package_file = Path(opspilot.__file__).resolve()
    assert package_file.parts[-3:] == ("src", "opspilot", "__init__.py")
    assert opspilot.__version__ == version("opspilot-ai")
    assert opspilot.__version__ != "0.0.0+unknown"


@pytest.mark.parametrize("flag", ["--help", "-h"])
def test_cli_help(flag: str) -> None:
    """Help flag prints usage to stdout and exits with code 0."""
    result = _run_cli(flag)
    assert result.returncode == 0
    assert result.stderr == ""
    assert "usage: opspilot" in result.stdout
    assert "--version" in result.stdout


@pytest.mark.parametrize("flag", ["--version", "-V"])
def test_cli_version(flag: str) -> None:
    """Version flag prints the authoritative package version and exits 0."""
    result = _run_cli(flag)
    assert result.returncode == 0
    assert result.stderr == ""
    assert result.stdout.strip() == f"opspilot {opspilot.__version__}"


def test_cli_no_arguments_displays_help() -> None:
    """Invoking `opspilot` with no arguments matches `--help` output."""
    help_result = _run_cli("--help")
    no_arg_result = _run_cli()
    assert no_arg_result.returncode == 0
    assert no_arg_result.stderr == ""
    assert no_arg_result.stdout == help_result.stdout


@pytest.mark.parametrize("bad_args", [("--invalid",), ("unexpected-command",)])
def test_cli_invalid_arguments_return_nonzero(bad_args: tuple[str, ...]) -> None:
    """Unknown flags or positional arguments write to stderr and exit non-zero."""
    result = _run_cli(*bad_args)
    assert result.returncode != 0
    assert result.stdout == ""
    assert "unrecognized arguments" in result.stderr


def test_module_execution_matches_console_script() -> None:
    """`python -m opspilot` matches the `opspilot` entry point across modes."""
    cli_version = _run_cli("--version")
    mod_version = _run_module("--version")
    assert mod_version.returncode == 0
    assert mod_version.stderr == ""
    assert mod_version.stdout == cli_version.stdout

    cli_help = _run_cli("--help")
    mod_help = _run_module("--help")
    assert mod_help.returncode == 0
    assert mod_help.stderr == ""
    assert mod_help.stdout == cli_help.stdout

    cli_invalid = _run_cli("--invalid")
    mod_invalid = _run_module("--invalid")
    assert mod_invalid.returncode == cli_invalid.returncode == 2
    assert mod_invalid.stdout == ""
    assert mod_invalid.stderr == cli_invalid.stderr
