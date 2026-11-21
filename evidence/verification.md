# Verification evidence

## Baseline

Commit: `3d18008` (`Baseline: tiny expense tracker`)

Command: `python3 -m unittest discover -s tests -v`

Observed: 2 tests ran, 2 passed, 0 failed (0.003 s).

## Final

Commit before this evidence file: `5ea1359` (`Separate expense rules and harden input and persistence`)

Commands and observed results:

- `PYTHONPYCACHEPREFIX='../../work/pycache' python3 -m compileall -q app.py expenses.py tests` — exit 0, no diagnostics.
- `python3 -m unittest discover -s tests -v` — 6 tests ran, 6 passed, 0 failed (0.002 s).
- `python3 app.py --help` — exit 0; showed `add`, `list`, and `total` commands.

Manual CLI scenario, using a temporary file outside the repository:

```text
python3 app.py add 12.50 lunch --data <temp>/demo.json  -> Expense added. (exit 0)
python3 app.py add 2.25 bus --data <temp>/demo.json      -> Expense added. (exit 0)
python3 app.py list --data <temp>/demo.json              -> 12.50 - lunch; 2.25 - bus (exit 0)
python3 app.py total --data <temp>/demo.json             -> 14.75 (exit 0)
python3 app.py add -1 bad --data <temp>/demo.json        -> amount must be greater than zero (exit 2)
```

Failure-preservation test: `test_failed_serialization_preserves_original_file` injects a serialization failure and verifies the prior file contents remain unchanged and no temporary file is left behind.

## Checks not configured

No linter, type checker, build script, CI workflow, pre-commit hook, or dependency scanner is configured. These are gaps, not passed checks. The application has no third-party runtime dependencies.
