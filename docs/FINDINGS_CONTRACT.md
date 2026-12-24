# PAEH Findings Contract (canonical) — v0.2.1

This is the single source of truth for security finding objects. All agents, the skill, the JSON schema and the validator must use these field names and status semantics.

## Required fields (every finding)

| Field | Type | Notes |
|-------|------|-------|
| `id` | string (non-empty, unique in package) | Stable identifier, e.g. `F-001` |
| `category` | enum | See schema |
| `title` | string (non-empty) | Short description |
| `status` | enum | See status semantics below |
| `severity` | enum or `"unclassified"` | critical\|high\|medium\|low\|informational\|unclassified |
| `confidence` | enum | low\|medium\|high |
| `affected_file` | string | Path or `"n/a"` |
| `location` | string | Line, key, symbol or `"n/a"` |
| `evidence` | string | Concrete pointer or observation; **must be non-empty when status is CONFIRMED** |
| `impact` | string | |
| `exploitation_conditions` | string | May be `"unknown"` |
| `reproduction_result` | string | Outcome of reproduction attempt or `"not_attempted"` |
| `verification_result` | string | Outcome of verification or `"not_attempted"` |
| `limitations` | string | Explicit unknowns |

## Status semantics (strict)

| Status | Meaning |
|--------|---------|
| `HYPOTHESIZED` | Candidate only; not confirmed |
| `NEEDS_VERIFICATION` | Evidence pointer exists; reproduction pending |
| `CONFIRMED` | Reproduced under isolation rules with non-empty evidence |
| `REFUTED` | Reproduction failed and finding is considered invalid |
| `PARTIALLY_CONFIRMED` | Partial match to hypothesized behaviour |
| `UNABLE_TO_REPRODUCE` | Attempted; could not reproduce (does **not** prove absence) |
| `PENDING_SANDBOX` | Exploitation blocked because isolation could not be guaranteed |
| `MITIGATED` | Patch verified to remove the confirmed issue |
| `PARTIALLY_MITIGATED` | Partial mitigation |
| `NOT_MITIGATED` | Patch did not address the issue |
| `DEFERRED` | Explicitly postponed with rationale |

**Rule:** `PENDING_SANDBOX` is **never** equivalent to `CONFIRMED`. Absence of reproduction does not automatically mean absence of the defect.

## Package-level required fields

- `schema_version`: `"0.2.1"`
- `generated_at`: ISO-8601 date-time
- `findings`: array of finding objects

Optional: `project`, `coverage_ledger_ref`, `residual_risks`, `judge_metadata`.

## Compatibility note

Version `0.2` packages are accepted by the validator only if they can be upgraded to the required field set; new packages must use `0.2.1`.
