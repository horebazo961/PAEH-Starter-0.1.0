---
name: security-audit
description: Orchestrates the PAEH Security Assurance pipeline (RECON → HUNTERS → VERIFIER → PATCH → PATCH VERIFIER → INDEPENDENT JUDGE → RELEASE GATE). Produces structured findings, coverage ledger and residual-risk statement.
---

# Security Audit Skill

## When to use
- Before release of a feature or service that handles auth, data, secrets or external input.
- When a security review is explicitly requested.
- As part of R2/R3 risk work under the PAEH operating model.

## Pipeline (ordered)
1. **RECON** — map attack surface and produce coverage plan (`security-recon`).
2. **HUNTERS** — generate hypothesized findings with evidence pointers (`security-hunter`).
3. **VERIFIER** — attempt reproduction / refutation under isolation rules (`security-verifier`).
4. **REPRODUCTION / PATCH** (human or authorized implementer) — only after confirmation.
5. **PATCH VERIFIER** — independent verification that the patch mitigates the finding (`patch-verifier`).
6. **INDEPENDENT JUDGE** — release-gate recommendation (`independent-judge`).
7. **RELEASE GATE** — human final decision.

## Evidence rules
- Hypothesis ≠ confirmed finding.
- Every confirmed finding must carry reproduction evidence or an explicit PENDING_SANDBOX status.
- Deduplicate by (location + category + root cause).
- Maintain a coverage ledger of examined vs pending files/categories.

## Required artifacts
- `audit/findings.json` (or equivalent) conforming to `audit/templates/findings.schema.json`
- Coverage ledger (see `audit/templates/coverage-ledger.json`)
- Verification reports and residual-risk statement

## Safety
Exploitation tests only inside an authorized, isolated sandbox meeting the minimum requirements documented in `docs/SECURITY_AUDIT_PROTOCOL.md`. If isolation cannot be guaranteed, do not run exploitation; mark PENDING_SANDBOX.
