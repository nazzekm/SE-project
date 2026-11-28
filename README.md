# Tiny Expense Tracker (Assignment 06)

A small local command-line app for recording fictional expenses in a JSON file. Assignment 06 adapts the feature from Assignment 05, adds malformed-record handling and exact display formatting, and compares the same eight cases with a formula-based spreadsheet.

This demo uses fictional values only. It has no network, account, or backend features.

## Requirements and setup

Python 3.9 or later. No package installation is needed.

## Run

```sh
python3 app.py add 12.50 lunch --data expenses.json
python3 app.py list --data expenses.json
python3 app.py total --data expenses.json
```

The `--data` path defaults to `expenses.json` in the current directory. Use only fictional data.

Example:

```sh
python3 app.py add 12.50 lunch --data /tmp/demo-expenses.json
python3 app.py add 2.25 bus --data /tmp/demo-expenses.json
python3 app.py list --data /tmp/demo-expenses.json
python3 app.py total --data /tmp/demo-expenses.json
```

## Checks

```sh
python3 -m unittest discover -s tests -v
python3 -m compileall -q app.py expenses.py tests
```

The eight shared comparison cases are in `tests/test_assignment06.py`. The second implementation is `Expense-Tracker-Low-Code.xlsx`; use its `Tracker` sheet to enter records and `Common Tests` to see the same prepared cases.

## Project map

- `app.py`: command-line interface and atomic JSON persistence
- `expenses.py`: input validation and exact cent arithmetic
- `tests/`: automated unit tests
- `tests/test_assignment06.py`: eight comparison cases plus regression checks for two fixed defects
- `AGENTS.md`: project context, safe commands, and operating boundaries
- `ACCEPTANCE.md`: behavior that must remain true
