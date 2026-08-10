#!/usr/bin/env python3
"""
Expense Tracker
A simple command-line tool to log and summarize your spending.

Usage:
    python expense_tracker.py add 12.50 food "Lunch at cafe"
    python expense_tracker.py list
    python expense_tracker.py summary
    python expense_tracker.py delete 3
"""

import argparse
import json
import os
from datetime import date

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.json")


def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)


def add_expense(amount, category, note):
    expenses = load_expenses()
    new_id = (max((e["id"] for e in expenses), default=0)) + 1
    entry = {
        "id": new_id,
        "date": str(date.today()),
        "amount": round(float(amount), 2),
        "category": category.lower(),
        "note": note or "",
    }
    expenses.append(entry)
    save_expenses(expenses)
    print(f"Added expense #{new_id}: ${entry['amount']:.2f} ({entry['category']})")


def list_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses recorded yet.")
        return
    print(f"{'ID':<4}{'Date':<12}{'Amount':<10}{'Category':<12}Note")
    print("-" * 55)
    for e in expenses:
        print(f"{e['id']:<4}{e['date']:<12}${e['amount']:<9.2f}{e['category']:<12}{e['note']}")


def show_summary():
    expenses = load_expenses()
    if not expenses:
        print("No expenses recorded yet.")
        return
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    grand_total = sum(totals.values())
    print("Spending by category:")
    for cat, amt in sorted(totals.items(), key=lambda x: -x[1]):
        print(f"  {cat:<15}${amt:.2f}")
    print("-" * 25)
    print(f"  {'Total':<15}${grand_total:.2f}")


def delete_expense(expense_id):
    expenses = load_expenses()
    new_expenses = [e for e in expenses if e["id"] != expense_id]
    if len(new_expenses) == len(expenses):
        print(f"No expense found with ID {expense_id}")
        return
    save_expenses(new_expenses)
    print(f"Deleted expense #{expense_id}")


def main():
    parser = argparse.ArgumentParser(description="Track and summarize your expenses.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_p = subparsers.add_parser("add", help="Add a new expense")
    add_p.add_argument("amount", type=float, help="Amount spent")
    add_p.add_argument("category", type=str, help="Category, e.g. food, transport")
    add_p.add_argument("note", type=str, nargs="?", default="", help="Optional note")

    subparsers.add_parser("list", help="List all expenses")
    subparsers.add_parser("summary", help="Show spending summary by category")

    del_p = subparsers.add_parser("delete", help="Delete an expense by ID")
    del_p.add_argument("id", type=int, help="ID of the expense to delete")

    args = parser.parse_args()

    if args.command == "add":
        add_expense(args.amount, args.category, args.note)
    elif args.command == "list":
        list_expenses()
    elif args.command == "summary":
        show_summary()
    elif args.command == "delete":
        delete_expense(args.id)


if __name__ == "__main__":
    main()
