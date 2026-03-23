"""CLI argument parsing."""

import argparse


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate reports about student coffee consumption during exam sessions."
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        metavar="FILE",
        help="One or more CSV files with student data.",
    )
    parser.add_argument(
        "--report",
        required=True,
        metavar="REPORT",
        help="Report name to generate (e.g. median-coffee).",
    )
    return parser.parse_args(argv)
