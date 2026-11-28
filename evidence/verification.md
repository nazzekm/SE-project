# Assignment 06 verification evidence

Date: 28 November 2026. Runtime used: Python 3.12.14.

## Automated checks

Command: `python3 -m unittest discover -s tests -v`

Observed: 17 tests ran, 17 passed, 0 failed. This includes six existing tracker tests, the eight shared Assignment 06 cases, and three regression checks for malformed records and decimal display.

Command: `python3 -m compileall -q app.py expenses.py tests`

Observed: exit 0, no diagnostics.

## CLI demonstration

Using a temporary JSON path and fictional values:

```text
app.py add 12.50 lunch  -> Expense added.
app.py add 2.25 bus     -> Expense added.
app.py list             -> 12.50 - lunch; 2.25 - bus
app.py total            -> 14.75
```

## Low-code common cases

The workbook's `Common Tests` sheet recalculated all eight prepared cases. Formula output: T1–T8 = PASS. The preview image in the submission package shows the observed statuses and totals. The workbook was not separately opened in desktop Excel; the formulas were evaluated and inspected in the authoring runtime.

## Remaining review limits

No dedicated SAST/DAST/SCA scanner, concurrency test, or penetration test was run. The Python program uses the standard library only. See the report for the security model and outstanding hardening items.
