"""Reading and merging CSV data files."""

import csv
from pathlib import Path


def read_csv_files(file_paths: list[str]) -> list[dict[str, str]]:
    """Read one or more CSV files and return all rows as a flat list of dicts.

    Raises:
        FileNotFoundError: if any of the provided paths does not exist.
    """
    rows: list[dict[str, str]] = []
    for path in file_paths:
        p = Path(path)
        if not p.exists():
            raise FileNotFoundError(f"File not found: '{path}'")
        with p.open(newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            rows.extend(reader)
    return rows
