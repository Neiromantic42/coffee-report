"""Registry of available reports.

To add a new report:
1. Create a module in ``coffee_report/reports/`` with a function
   that accepts ``list[dict[str, str]]`` and returns ``list[dict]``.
2. Import that function here and add it to ``REPORTS``.
"""

from coffee_report.reports.median_coffee import median_coffee

REPORTS: dict[str, callable] = {
    "median-coffee": median_coffee,
}
