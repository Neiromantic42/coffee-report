"""Tests for coffee_report.reader."""

import pytest

from coffee_report.reader import read_csv_files


def test_read_single_file(tmp_path):
    csv_file = tmp_path / "data.csv"
    csv_file.write_text(
        "student,date,coffee_spent,sleep_hours,study_hours,mood,exam\n"
        "Иван,2024-06-01,500,5,10,норм,Матем\n"
        "Мария,2024-06-01,200,7,8,отл,Матем\n",
        encoding="utf-8",
    )
    rows = read_csv_files([str(csv_file)])
    assert len(rows) == 2
    assert rows[0]["student"] == "Иван"
    assert rows[1]["coffee_spent"] == "200"


def test_read_multiple_files(tmp_path):
    f1 = tmp_path / "a.csv"
    f1.write_text(
        "student,date,coffee_spent,sleep_hours,study_hours,mood,exam\n"
        "Иван,2024-06-01,500,5,10,норм,Матем\n",
        encoding="utf-8",
    )
    f2 = tmp_path / "b.csv"
    f2.write_text(
        "student,date,coffee_spent,sleep_hours,study_hours,mood,exam\n"
        "Мария,2024-06-02,300,6,9,норм,Матем\n",
        encoding="utf-8",
    )
    rows = read_csv_files([str(f1), str(f2)])
    assert len(rows) == 2
    assert {r["student"] for r in rows} == {"Иван", "Мария"}


def test_file_not_found_raises():
    with pytest.raises(FileNotFoundError, match="nonexistent.csv"):
        read_csv_files(["nonexistent.csv"])


def test_read_empty_file(tmp_path):
    csv_file = tmp_path / "empty.csv"
    csv_file.write_text(
        "student,date,coffee_spent,sleep_hours,study_hours,mood,exam\n",
        encoding="utf-8",
    )
    rows = read_csv_files([str(csv_file)])
    assert rows == []
