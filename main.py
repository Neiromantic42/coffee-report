"""Entry point for the coffee report CLI tool."""

import sys

from coffee_report.cli import parse_args
from coffee_report.reader import read_csv_files
from coffee_report.registry import REPORTS
from coffee_report.printer import print_table


def main() -> None:
    args = parse_args()

    if args.report not in REPORTS:
        available = ", ".join(REPORTS.keys())
        print(f"Error: unknown report '{args.report}'. Available: {available}", file=sys.stderr)
        sys.exit(1)

    try:
        rows = read_csv_files(args.files)
    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    report_fn = REPORTS[args.report]
    result = report_fn(rows)
    print_table(result)


if __name__ == "__main__":
    main()
