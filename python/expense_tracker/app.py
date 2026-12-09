from datetime import date

from analytics import current_month_spending, highest_expense, total_spending
from database import ExpenseDatabase
from exporter import export_expenses




def prompt_expense(existing=None):
    existing = dict(existing) if existing is not None else {}
    title = input(f"Title [{existing.get('title', '')}]: ").strip() or existing.get("title", "")
    amount_text = input(f"Amount [{existing.get('amount', '')}]: ").strip()
    amount = float(amount_text) if amount_text else float(existing.get("amount", 0))
    category = input(f"Category [{existing.get('category', '')}]: ").strip() or existing.get("category", "")
    date_text = input(f"Date YYYY-MM-DD [{existing.get('expense_date', date.today().isoformat())}]: ").strip()
    expense_date = date_text or existing.get("expense_date", date.today().isoformat())
    date.fromisoformat(expense_date)
    notes = input(f"Notes [{existing.get('notes', '')}]: ").strip() or existing.get("notes", "")
    if not title or not category or amount <= 0:
        raise ValueError("Title and category are required; amount must be greater than zero.")
    return title, amount, category, expense_date, notes


def show_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return
    print("\nID | Date       | Title                 | Category       | Amount")
    print("-" * 75)
    for row in expenses:
        print(f"{row['id']:>2} | {row['expense_date']} | {row['title'][:21]:<21} | {row['category'][:14]:<14} | ₹{row['amount']:>9.2f}")


def main():
    database = ExpenseDatabase()
    actions = {
        "1": "Add expense", "2": "List expenses", "3": "Update expense",
        "4": "Delete expense", "5": "View summary", "6": "Export CSV", "0": "Exit",
    }
    while True:
        print("\n=== PERSONAL EXPENSE TRACKER ===")
        for key, label in actions.items():
            print(f"{key}. {label}")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                values = prompt_expense()
                expense_id = database.add(*values)
                print(f"Expense saved with ID {expense_id}.")
            elif choice == "2":
                show_expenses(database.list_all())
            elif choice == "3":
                expense_id = int(input("Expense ID to update: "))
                old = database.get(expense_id)
                if old is None:
                    print("Expense not found.")
                else:
                    print("Enter replacement values (press Enter to keep existing values).")
                    print("Updated row:", database.update(expense_id, *prompt_expense(old)))
            elif choice == "4":
                expense_id = int(input("Expense ID to delete: "))
                print("Deleted." if database.delete(expense_id) else "Expense not found.")
            elif choice == "5":
                expenses = database.list_all()
                print(f"All-time spending: ₹{total_spending(expenses):.2f}")
                print(f"This month: ₹{current_month_spending(expenses):.2f}")
                largest = highest_expense(expenses)
                if largest:
                    print(f"Largest expense: {largest['title']} (₹{largest['amount']:.2f})")
                print("\nBy category:")
                for row in database.category_summary():
                    print(f"- {row['category']}: ₹{row['total']:.2f} across {row['entries']} entries")
                print("\nBy month:")
                for row in database.monthly_summary():
                    print(f"- {row['month']}: ₹{row['total']:.2f}")
            elif choice == "6":
                path = export_expenses(database.list_all())
                print(f"CSV exported to {path.resolve()}")
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Please choose a valid menu option.")
        except (ValueError, TypeError) as error:
            print(f"Invalid input: {error}")
        except Exception as error:
            print(f"Something went wrong: {error}")


if __name__ == "__main__":
    main()
