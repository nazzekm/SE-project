"""A tiny local expense tracker."""
import argparse
import json
from pathlib import Path


def load_expenses(path):
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_expenses(path, expenses):
    path.write_text(json.dumps(expenses, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Record fictional expenses locally.")
    parser.add_argument("--data", type=Path, default=Path("expenses.json"))
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add")
    add.add_argument("amount", type=float)
    add.add_argument("description")
    commands.add_parser("list")
    commands.add_parser("total")
    args = parser.parse_args()

    expenses = load_expenses(args.data)
    if args.command == "add":
        expenses.append({"amount": args.amount, "description": args.description})
        save_expenses(args.data, expenses)
        print("Expense added.")
    elif args.command == "list":
        for expense in expenses:
            print(f"{expense['amount']:.2f} - {expense['description']}")
    elif args.command == "total":
        print(f"{sum(item['amount'] for item in expenses):.2f}")


if __name__ == "__main__":
    main()
