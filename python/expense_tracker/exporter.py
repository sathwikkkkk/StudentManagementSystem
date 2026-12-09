import csv
from pathlib import Path


FIELDS = ["id", "title", "amount", "category", "expense_date", "notes"]


def export_expenses(expenses, output_path="exports/expenses.csv"):
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        for expense in expenses:
            writer.writerow({field: expense[field] for field in FIELDS})
    return path
