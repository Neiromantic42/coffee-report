"""Tests for CLI argument parsing and end-to-end behavior."""

import subprocess
import sys
import pytest

from coffee_report.cli import parse_args


# ── parse_args ──────────────────────────────────────────────────────────────

def test_parse_args_basic():
    args = parse_args(["--files", "a.csv", "--report", "median-coffee"])
    assert args.files == ["a.csv"]
    assert args.report == "median-coffee"


def test_parse_args_multiple_files():
    args = parse_args(["--files", "a.csv", "b.csv", "--report", "median-coffee"])
    assert args.files == ["a.csv", "b.csv"]


def test_parse_args_missing_report(capsys):
    with pytest.raises(SystemExit):
        parse_args(["--files", "a.csv"])


def test_parse_args_missing_files(capsys):
    with pytest.raises(SystemExit):
        parse_args(["--report", "median-coffee"])


# ── integration via subprocess ──────────────────────────────────────────────

CSV_CONTENT = (
    "student,date,coffee_spent,sleep_hours,study_hours,mood,exam\n"
    "Алексей,2024-06-01,450,4.5,12,норм,Матем\n"
    "Алексей,2024-06-02,500,4.0,14,устал,Матем\n"
    "Алексей,2024-06-03,550,3.5,16,зомби,Матем\n"
    "Мария,2024-06-01,100,8.0,3,отл,Матем\n"
    "Мария,2024-06-02,120,8.5,2,отл,Матем\n"
    "Мария,2024-06-03,150,7.5,4,отл,Матем\n"
)


def run_main(*args: str, cwd: str | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "main.py", *args],
        capture_output=True,
        text=True,
        cwd=cwd,
    )


@pytest.fixture()
def csv_file(tmp_path):
    f = tmp_path / "data.csv"
    f.write_text(CSV_CONTENT, encoding="utf-8")
    return f


def test_integration_median_coffee(csv_file, tmp_path):
    result = run_main(
        "--files", str(csv_file),
        "--report", "median-coffee",
        cwd=str(tmp_path.parent.parent / ""),  # project root
    )
    # Use absolute project root instead
    import pathlib
    project_root = pathlib.Path(__file__).parent.parent
    result = subprocess.run(
        [sys.executable, "main.py", "--files", str(csv_file), "--report", "median-coffee"],
        capture_output=True, text=True, cwd=str(project_root),
    )
    assert result.returncode == 0
    assert "Алексей" in result.stdout
    assert "Мария" in result.stdout
    # Алексей median=500, Мария median=120 → Алексей first
    lines = result.stdout.strip().splitlines()
    aleks_line = next(l for l in lines if "Алексей" in l)
    maria_line = next(l for l in lines if "Мария" in l)
    assert lines.index(aleks_line) < lines.index(maria_line)


def test_integration_unknown_report(csv_file):
    import pathlib
    project_root = pathlib.Path(__file__).parent.parent
    result = subprocess.run(
        [sys.executable, "main.py", "--files", str(csv_file), "--report", "nonexistent"],
        capture_output=True, text=True, cwd=str(project_root),
    )
    assert result.returncode != 0
    assert "Error" in result.stderr


def test_integration_missing_file():
    import pathlib
    project_root = pathlib.Path(__file__).parent.parent
    result = subprocess.run(
        [sys.executable, "main.py", "--files", "ghost.csv", "--report", "median-coffee"],
        capture_output=True, text=True, cwd=str(project_root),
    )
    assert result.returncode != 0
    assert "Error" in result.stderr
