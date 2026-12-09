from datetime import date


def total_spending(expenses):
    return round(sum(float(row["amount"]) for row in expenses), 2)


def current_month_spending(expenses, today=None):
    today = today or date.today()
    month_prefix = today.strftime("%Y-%m")
    return round(
        sum(float(row["amount"]) for row in expenses if row["expense_date"].startswith(month_prefix)),
        2,
    )


def highest_expense(expenses):
    return max(expenses, key=lambda row: float(row["amount"]), default=None)
