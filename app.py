"""A tiny local expense tracker."""
import argparse
import json
import os
import tempfile
from pathlib import Path

from expenses import make_expense, total_expenses


def load_expenses(path):
    if not path.exists():
        return []
    records = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(records, list):
        raise ValueError("expense file must contain a JSON list")
    return records


def save_expenses(path, expenses):
    """Write through a temporary sibling file, then atomically replace target."""
    temporary_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=str(path.parent),
            prefix=path.name + ".", suffix=".tmp", delete=False
        ) as temporary:
            temporary_path = Path(temporary.name)
            json.dump(expenses, temporary, indent=2)
            temporary.write("\n")
            temporary.flush()
            os.fsync(temporary.fileno())
        os.replace(str(temporary_path), str(path))
        temporary_path = None
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description="Record fictional expenses locally.")
    parser.add_argument("--data", type=Path, default=Path("expenses.json"))
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add")
    add.add_argument("--data", type=Path, default=argparse.SUPPRESS)
    add.add_argument("amount")
    add.add_argument("description")
    list_command = commands.add_parser("list")
    list_command.add_argument("--data", type=Path, default=argparse.SUPPRESS)
    total_command = commands.add_parser("total")
    total_command.add_argument("--data", type=Path, default=argparse.SUPPRESS)
    args = parser.parse_args()

    try:
        expenses = load_expenses(args.data)
        if args.command == "add":
            expenses.append(make_expense(args.amount, args.description))
            save_expenses(args.data, expenses)
            print("Expense added.")
        elif args.command == "list":
            for expense in expenses:
                print(f"{float(expense['amount']):.2f} - {expense['description']}")
        elif args.command == "total":
            print(f"{total_expenses(expenses):.2f}")
    except (OSError, ValueError, json.JSONDecodeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
