# Expense Tracker

A simple command-line tool for logging expenses and viewing spending summaries by category. Data is stored locally in a JSON file — no database or setup required.

## Features

- Add expenses with an amount, category, and optional note
- List all recorded expenses
- View a spending summary grouped by category
- Delete an expense by its ID

## Requirements

- Python 3.7+
- No external dependencies (uses only the standard library)

## Usage

```bash
# Add an expense
python expense_tracker.py add 12.50 food "Lunch at cafe"

# List all expenses
python expense_tracker.py list

# Show spending summary by category
python expense_tracker.py summary

# Delete an expense by ID
python expense_tracker.py delete 3
```

## Example

```bash
$ python expense_tracker.py add 45 transport "Gas"
Added expense #1: $45.00 (transport)

$ python expense_tracker.py list
ID  Date        Amount    Category    Note
-------------------------------------------------------
1   2026-08-10  $45.00    transport   Gas

$ python expense_tracker.py summary
Spending by category:
  transport      $45.00
-------------------------
  Total          $45.00
```

## Data storage

Expenses are saved to `expenses.json` in the same folder as the script. This file is created automatically the first time you add an expense.

## Ideas for extending this project

- Filter expenses by date range or category
- Export summaries to CSV
- Add a monthly budget with warnings when exceeded
- Build a simple charts view with matplotlib

## License

MIT
