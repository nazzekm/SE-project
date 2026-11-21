# Tiny Expense Tracker

A small local command-line app for recording fictional expenses in a JSON file. It uses only the Python standard library and has no network, account, or backend features.

## Requirements

- Python 3.9 or later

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
```

## Project map

- `app.py`: command-line interface and JSON persistence
- `tests/`: automated unit tests
