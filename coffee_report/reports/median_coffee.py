"""Report: median coffee spending per student across all session days."""

from statistics import median


def median_coffee(rows: list[dict[str, str]]) -> list[dict]:
    """Return a list of {student, median_coffee_spent} sorted by median descending."""
    spending: dict[str, list[float]] = {}
    for row in rows:
        student = row["student"]
        value = float(row["coffee_spent"])
        spending.setdefault(student, []).append(value)

    result = [
        {"Студент": student, "Медиана трат на кофе": median(values)}
        for student, values in spending.items()
    ]
    result.sort(key=lambda r: r["Медиана трат на кофе"], reverse=True)
    return result
