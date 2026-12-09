import sqlite3
from contextlib import contextmanager
from pathlib import Path


class ExpenseDatabase:
    """SQLite persistence layer for expense records."""

    def __init__(self, db_path="data/expenses.db"):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.initialize()

    @contextmanager
    def connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def initialize(self):
        with self.connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS expenses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    amount REAL NOT NULL CHECK(amount > 0),
                    category TEXT NOT NULL,
                    expense_date TEXT NOT NULL,
                    notes TEXT DEFAULT ''
                )
            """)

    def add(self, title, amount, category, expense_date, notes=""):
        with self.connection() as conn:
            cursor = conn.execute(
                "INSERT INTO expenses (title, amount, category, expense_date, notes) VALUES (?, ?, ?, ?, ?)",
                (title, amount, category, expense_date, notes),
            )
            return cursor.lastrowid

    def list_all(self):
        with self.connection() as conn:
            return conn.execute("SELECT * FROM expenses ORDER BY expense_date DESC, id DESC").fetchall()

    def get(self, expense_id):
        with self.connection() as conn:
            return conn.execute("SELECT * FROM expenses WHERE id = ?", (expense_id,)).fetchone()

    def update(self, expense_id, title, amount, category, expense_date, notes=""):
        with self.connection() as conn:
            cursor = conn.execute(
                """UPDATE expenses SET title=?, amount=?, category=?, expense_date=?, notes=?
                   WHERE id=?""",
                (title, amount, category, expense_date, notes, expense_id),
            )
            return cursor.rowcount > 0

    def delete(self, expense_id):
        with self.connection() as conn:
            cursor = conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
            return cursor.rowcount > 0

    def category_summary(self):
        with self.connection() as conn:
            return conn.execute(
                "SELECT category, ROUND(SUM(amount), 2) AS total, COUNT(*) AS entries "
                "FROM expenses GROUP BY category ORDER BY total DESC"
            ).fetchall()

    def monthly_summary(self):
        with self.connection() as conn:
            return conn.execute(
                "SELECT substr(expense_date, 1, 7) AS month, ROUND(SUM(amount), 2) AS total "
                "FROM expenses GROUP BY month ORDER BY month DESC"
            ).fetchall()
