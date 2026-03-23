"""Render report data to the console as a table."""

from tabulate import tabulate


def print_table(rows: list[dict]) -> None:
    """Print a list of dicts as a formatted table to stdout."""
    if not rows:
        print("No data to display.")
        return
    print(tabulate(rows, headers="keys", tablefmt="rounded_outline", floatfmt=".1f"))
