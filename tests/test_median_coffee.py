"""Tests for coffee_report.reports.median_coffee."""

from coffee_report.reports.median_coffee import median_coffee


def make_rows(data: list[tuple[str, float]]) -> list[dict[str, str]]:
    """Helper: build minimal row dicts from (student, coffee_spent) tuples."""
    return [{"student": s, "coffee_spent": str(v)} for s, v in data]


def test_single_student_single_row():
    rows = make_rows([("Иван", 500)])
    result = median_coffee(rows)
    assert len(result) == 1
    assert result[0]["Студент"] == "Иван"
    assert result[0]["Медиана трат на кофе"] == 500.0


def test_single_student_odd_number_of_rows():
    rows = make_rows([("Иван", 400), ("Иван", 500), ("Иван", 600)])
    result = median_coffee(rows)
    assert result[0]["Медиана трат на кофе"] == 500.0


def test_single_student_even_number_of_rows():
    rows = make_rows([("Иван", 400), ("Иван", 600)])
    result = median_coffee(rows)
    assert result[0]["Медиана трат на кофе"] == 500.0


def test_multiple_students_sorted_descending():
    rows = make_rows([
        ("Мария", 100), ("Мария", 150), ("Мария", 120),
        ("Иван", 600), ("Иван", 650), ("Иван", 700),
        ("Дарья", 200), ("Дарья", 250), ("Дарья", 300),
    ])
    result = median_coffee(rows)
    medians = [r["Медиана трат на кофе"] for r in result]
    assert medians == sorted(medians, reverse=True)
    assert result[0]["Студент"] == "Иван"
    assert result[-1]["Студент"] == "Мария"


def test_returns_all_students():
    rows = make_rows([
        ("А", 100), ("Б", 200), ("В", 300),
    ])
    result = median_coffee(rows)
    assert {r["Студент"] for r in result} == {"А", "Б", "В"}


def test_empty_rows():
    result = median_coffee([])
    assert result == []


def test_data_from_multiple_files_merged():
    """Simulates rows coming from two different files for the same student."""
    rows = make_rows([
        ("Иван", 400), ("Иван", 600),   # file 1
        ("Иван", 500),                   # file 2
    ])
    result = median_coffee(rows)
    assert len(result) == 1
    assert result[0]["Медиана трат на кофе"] == 500.0
