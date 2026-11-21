# Software Engineering — Assignment #05

**Project:** Tiny Expense Tracker (Python CLI)  
**AI assistant:** Codex desktop, GPT-6  
**Date:** 21 November 2026

## 1. Baseline and context

This is a small local application with a testable add/list/total behavior. It stores fictional records in JSON and uses only the Python standard library. Baseline commit: `3d18008` (`Baseline: tiny expense tracker`). At baseline, `python3 -m unittest discover -s tests -v` ran 2 tests and passed both. The baseline contained a single `app.py` combining command handling, calculation, validation, and file persistence.

Repository map: `app.py` (CLI and JSON storage), `tests/test_app.py` (baseline/final unit tests), `README.md` (setup and commands). The final version adds `expenses.py` (pure business rules), `AGENTS.md`, `ACCEPTANCE.md`, and this report. Setup needs Python 3.9+; there are no third-party packages. Run tests with `python3 -m unittest discover -s tests -v`.

## 2. Acceptance criteria

The contract is recorded in `ACCEPTANCE.md`:

1. A missing data file is an empty list.
2. Amounts are finite, positive, and have at most two decimal places.
3. Blank descriptions are rejected and accepted descriptions are trimmed.
4. Listing shows stored expenses and total sums exact cents.
5. A failed write before replacement preserves the prior file.
6. The program remains local, uses fictional data, and needs no third-party package.

The criteria and repository boundaries were committed in `43e9d20` before the implementation commit `5ea1359`.

## 3. Agent instructions and focused design decision

`AGENTS.md` gives repository purpose, architecture, setup, safe commands, coding rules, prohibited operations, and human review gates. It explicitly prohibits secret/personal data handling, production access/deployment, destructive commands, external file edits, unreviewed dependency changes, and agent commits/merges/deployments. Codex had access to the file in the repository; for other tools, its automatic loading is not assumed and its contents should be pasted explicitly.

Maintainability issue: the baseline coupled CLI flow and business rules in one module. I chose one small module boundary, extracting validation and exact money arithmetic into `expenses.py`. This is not a Strategy or Adapter pattern: the app has one policy and one data shape, so introducing either would add indirection without a real need. The before/after structure is shown by the baseline and final commits. Tests exercise the extracted module.

## 4. Read-only AI risk review and risk register

Prompt used: “Review this repository for at least five concrete risks across correctness, maintainability, security/dependency, and agent operations. Do not edit files. For each claim, cite a file or command and label what must be independently verified. Do not infer vulnerabilities from absent evidence.”

The model suggested checking input validation, money arithmetic, persistence behavior, module boundaries, agent instructions, and data-path handling. I checked the code and tests before classifying claims. The absence of validation and non-atomic file replacement were confirmed in the baseline code; the consequence of a mid-write interruption is a credible risk, not an observed production incident. The model's suggestion that this project might have a third-party dependency vulnerability was unsupported: inspection found no third-party dependency or manifest.

| ID | Category / status | Cause → event → consequence; component and evidence | L×I = score | Mitigation, owner, verification, residual risk |
|---|---|---|---:|---|
| R1 | Correctness — confirmed | Baseline `app.py` parsed `amount` as `float` and accepted zero/negative/non-finite values; invalid expense data could enter the file and totals. | 3×2=6 | **Implemented.** Validate finite positive decimal amounts to cents and trim/reject blank descriptions. Owner: student. Verified by input tests and CLI negative-amount rejection. Residual: malformed pre-existing JSON still fails visibly. |
| R2 | Reliability — confirmed (direct-write behavior; interruption impact inferred) | Baseline `save_expenses` rewrote the destination directly. An interrupted or failed filesystem write could leave a partial file. Evidence: baseline `app.py` used `Path.write_text` on the target. | 2×3=6 | **Implemented.** Write a temporary sibling file, flush/fsync it, then replace atomically. Owner: student. Verified by injected serialization failure preserving old contents. Residual: sudden power loss around directory metadata update and storage-device failure are outside this test. |
| R3 | Correctness — confirmed | Baseline used binary floating point for money; exact decimal sums could carry representation error. Evidence: baseline `app.py` used `float` and `sum`. | 2×2=4 | Addressed alongside R1 using `Decimal` and cent formatting. Verified by exact `0.10 + 0.20 = 0.30` unit test. Residual: legacy records with unusual numeric formats may need manual inspection. |
| R4 | Maintainability — confirmed | CLI, input rules, and calculations were mixed in baseline `app.py`; a rule change could affect command handling. Evidence: baseline file contained all of these functions in one module. | 2×2=4 | **Implemented.** Extracted pure rules to `expenses.py`. Owner: student. Verified by six tests and reviewed diff. Residual: CLI and persistence remain together, appropriate for this small app. |
| R5 | Agent operations — confirmed | Baseline had no repository-level agent instructions, so safe commands and prohibited actions were unspecified; an agent could guess workflow or scope. Evidence: baseline commit file list. | 2×2=4 | **Implemented.** Added `AGENTS.md` with boundaries, safe commands, and human review requirement. Owner: student. Verified by manual review. Residual: tools that do not load this file must receive it explicitly. |
| R6 | Security/privacy — confirmed capability, low likelihood | `--data` accepts a caller-selected writable path; an accidental path choice can replace that file when adding a record. Evidence: `app.py` passes the chosen path to `os.replace`. | 1×2=2 | Not changed: explicit custom paths are a core CLI feature. Owner: user/operator. Verify the path before add; keep fictional data. Residual: accidental overwrite remains possible. |
| R7 | Agent readiness — confirmed gap | No CI, linter, type checker, dependency scanner, or pre-commit hook exists. A change can pass local unit tests while style/static issues remain. Evidence: repository file list and available scripts. | 2×2=4 | No toolchain added to keep this small standard-library sample focused. Owner: student. Mitigation is manual test/compile review; residual gap remains and is disclosed in readiness/release decision. |

The top two confirmed risks selected for corrective action were R1 and R2 (score 6 each). The module extraction and agent instructions are focused maintainability/readiness improvements, not substitutes for those two mitigations.

## 5. Agent-readiness audit

| Area | Evidence / result |
|---|---|
| Readable structure | Final split between CLI/storage and pure rules; README maps modules. |
| Reproducible setup | Python 3.9+, standard library only; no install command needed. |
| Tests | 6 `unittest` tests pass, including invalid input and failed-write preservation. |
| Lint/type/build | No linter, type checker, or build command configured. `compileall` succeeds. |
| Security safeguards | No network/auth/backend; fictional local data; AGENTS prohibits secrets and production actions. Custom `--data` path can overwrite a chosen writable file. |
| Dependencies | No third-party dependencies to pin or audit. |
| Observability | CLI prints results and argparse errors; no structured logging is needed at this scale. |
| Agent instructions | AGENTS describes context, safe commands, boundaries, and human review gate. |

**Readiness level: 2 — Documented.** The repository has a reproducible setup, tests, project map, acceptance contract, and agent playbook. It does not meet Level 3 because it lacks CI, automated integration checks, and enforced hooks. Missing evidence includes cross-platform CI results, linter/type-checker output, and broader malformed-file behavior tests.

## 6. Mitigation and verification record

Two minimal mitigations were reviewed and accepted: (1) reject invalid amounts/descriptions and use exact decimal arithmetic; (2) write to a temporary file and replace the destination only after serialization succeeds. The diff was reviewed against acceptance criteria. Final checks are recorded verbatim in `evidence/verification.md`: 6/6 unit tests passed; compile check exited 0; CLI add/list/total smoke checks passed; negative input returned the expected argparse error (exit 2). Baseline was 2/2 tests. No linter, type, build, or CI result is claimed.

## 7. Hypothetical background-agent safeguards

- **Isolation:** create a short-lived branch/worktree from `5ea1359`; use a disposable copy of the fictional JSON fixture.
- **Allowed files:** `app.py`, `expenses.py`, and `tests/` only, unless a human expands scope.
- **Allowed commands:** Python 3.9+ standard-library commands listed in `AGENTS.md`; no network or package installation.
- **Limits:** one scoped task, one hour wall time, no parallel writes to the same worktree or fixture.
- **Prohibited:** secrets/real data, external services, deployments, destructive cleanup, dependency changes, commits/merges, and edits outside allowed paths.
- **Required artifacts:** summary, patch/diff, exact test and compile logs, build status (or “not configured”), and risk/residual notes.
- **Approval and recovery:** human reviews the diff and reruns checks before cherry-pick/merge. On failure, stop, preserve logs, and discard the isolated worktree after review; restore from baseline if a change corrupts the disposable fixture. No deployment is in scope.

## 8. Release decision

**CONDITIONAL.** The final six unit tests and compile check pass, and the two highest-scored confirmed risks have focused mitigations. However, the project has no CI/lint/type checks, file-format corruption has limited coverage, and a caller-selected `--data` path can overwrite a writable target. For this fictional local demo, release is conditional on using a temporary or dedicated data path, keeping the data fictional, and human review of future changes. It is not approved for sensitive or production financial data.

## 9. AI reflection (254 words)

I used Codex desktop (GPT-6) on 21 November 2026. I supplied the assignment PDF requirements, the four lecture/practice PDFs, and the project files created for this exercise. My prompt asked for a read-only risk review and explicitly required evidence for each claim. I used the assistant to draft risk candidates, identify a small module boundary, and help implement input validation and atomic persistence. I inspected the baseline and final diffs, ran the commands listed in the evidence appendix, and checked that the temporary-file failure test preserved the old data.

The most useful suggestion was to separate pure expense rules from the CLI. This gave the validation and exact-cent calculation a direct unit-test surface without adding a framework. The least reliable suggestion was a general warning about third-party dependency vulnerabilities. It did not apply: the repository has no third-party runtime dependencies or package manifest. I recorded that claim as unsupported instead of presenting it as a finding. The review also prompted me to verify whether the data path option was accepted after the subcommand; the first smoke run exposed a real CLI/README mismatch, which I corrected and reran.

The repository instructions improved the process by making safe commands, fictional-data limits, and human review explicit. They do not enforce those rules automatically, and another coding tool may not load `AGENTS.md`. Next I would add CI for supported Python versions, a linter, and malformed-file tests if the project were to grow. The passing tests support this small demo release decision, but they do not establish production readiness.

## 10. AI-use record and evidence appendix

- **Tool/date:** Codex desktop, GPT-6; 21 November 2026.
- **Prompt summary:** inspect the supplied course PDFs, then review the small project for evidence-backed risks without editing during the risk-review phase.
- **Output used:** candidate risks and a focused design recommendation; implementation decisions were independently reviewed.
- **Problems found:** a first CLI smoke run caught `--data` being documented after the subcommand while accepted only before it; a first test run had an incorrect test expectation (`Decimal` compared with a float). Both were corrected; the final commands were rerun.
- **Verification sources:** baseline/final commits, unit test output, compile check, and CLI smoke output in `evidence/verification.md`.
