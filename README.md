# Tiny Expense Tracker

A small local command-line app for recording fictional expenses in a JSON file. It uses only the Python standard library and has no network, account, or backend features.

## Requirements and setup

Python 3.9 or later. No package installation is needed.

## Run

```sh
python3 app.py add 12.50 lunch --data expenses.json
python3 app.py list --data expenses.json
python3 app.py total --data expenses.json
```

The `--data` path defaults to `expenses.json` in the current directory. Use only fictional data.

## Checks

```sh
python3 -m unittest discover -s tests -v
python3 -m compileall -q app.py expenses.py tests
```

## Project map

- `app.py`: command-line interface and atomic JSON persistence
- `expenses.py`: input validation and exact cent arithmetic
- `tests/`: automated unit tests
- `AGENTS.md`: project context, safe commands, and operating boundaries
- `ACCEPTANCE.md`: behavior that must remain true
