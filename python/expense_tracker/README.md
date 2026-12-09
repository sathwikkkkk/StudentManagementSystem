# Personal Expense Tracker (Python)

An intermediate-level command-line project that records personal expenses in SQLite, generates spending summaries, and exports records to CSV. It uses only the Python standard library (Python 3.10+).

## Features

- Create, view, update, and delete expense records (CRUD).
- Store data persistently in a local SQLite database.
- Validate positive amounts and ISO dates (YYYY-MM-DD).
- View all-time and current-month spending.
- Generate category-wise and month-wise summaries.
- Identify the largest recorded expense.
- Export all records to a CSV file.
- Use parameterized SQL queries to avoid unsafe query construction.

## Project structure

- app.py — interactive menu and input handling.
- database.py — SQLite schema and data access layer.
- analytics.py — spending calculations.
- exporter.py — CSV export utility.
- data/ — database file created automatically at runtime.
- exports/ — CSV output created when exporting.

## Run locally

1. Install Python 3.10 or newer.
2. Clone this repository and open the project directory: python/expense_tracker.
3. Run: python app.py
4. Follow the menu to add and manage expenses. The database is created automatically at data/expenses.db.

No third-party packages are required.

## Concepts demonstrated

Object-oriented database access, SQLite, CRUD operations, modular programming, functions, exception handling, input validation, date handling, SQL aggregation, CSV file handling, and context managers.

## Learning note

This project was prepared with AI assistance as a learning sample. Run it, test each menu option, and make changes you understand before presenting it as your own work. Be prepared to explain the database design, parameterized queries, error handling, and summary calculations.
