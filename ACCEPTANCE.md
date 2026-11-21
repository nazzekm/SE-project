# Acceptance criteria

1. A missing data file behaves as an empty expense list.
2. Only finite positive amounts with at most two decimal places are accepted.
3. Descriptions containing only whitespace are rejected; accepted descriptions are trimmed.
4. `list` and `total` display the saved records and exact cent total.
5. If a save fails before replacement, the previous data file remains readable and unchanged.
6. The app remains local, uses fictional data, and requires no third-party package.
