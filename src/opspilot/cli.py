"""Command-line interface for OpsPilot AI."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from opspilot import __version__


def build_parser() -> argparse.ArgumentParser:
    """Create the top-level OpsPilot AI argument parser."""
    parser = argparse.ArgumentParser(
        prog="opspilot",
        description="OpsPilot AI — evidence-driven agentic incident investigation CLI.",
    )
    parser.add_argument(
        "-V",
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the OpsPilot AI command-line interface."""
    parser = build_parser()
    parser.parse_args(argv)
    parser.print_help()
    return 0
