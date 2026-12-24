# Secret and Dependency Scanning Procedure (PAEH 0.2.1)

## Status

| Activity | State |
|----------|-------|
| Procedure documented | **Implemented** |
| Automated secret scan in this repo delivery | **Not executed** in this change set (no scanner run claimed) |
| Full git history secret scan | **Pending** — requires tooling + explicit run |
| Dependency vulnerability analysis (SCA) | **Pending** — requires lockfile + scanner |

## Goals

- Detect secrets in the **current working tree**
- Detect secrets in **git history** when tooling is available
- Analyse dependencies for known vulnerabilities when lockfiles exist
- Document tools used, false positives and limitations
- **Never** print secret values in reports

## Recommended tools (examples — choose and document)

| Purpose | Examples |
|---------|----------|
| Secrets (tree) | `gitleaks`, `trufflehog`, `detect-secrets` |
| Secrets (history) | `gitleaks detect --log-opts="--all"`, `trufflehog git` |
| Dependencies | `pip-audit`, `npm audit`, `osv-scanner`, `govulncheck` |

## Procedure

1. Record tool name + version.
2. Run against current tree; save machine-readable output under `audit/` (redact values).
3. If history scan is in scope, run with explicit range and record the range.
4. Classify findings: true positive / false positive / needs review.
5. For dependencies: record ecosystem, lockfile path, advisory source.
6. Feed confirmed issues into the findings package using the canonical contract.
7. State clearly if history or dependencies were **not** examined.

## Rules

- Do not claim "history is clean" unless it was examined with a recorded tool and range.
- Do not embed secret values in Markdown or JSON reports — reference path + rule id only.
- False positives must be documented with rationale.
