---
name: security-audit
description: Orchestrates the PAEH Security Assurance pipeline (RECON → HUNTERS → VERIFIER → PATCH → PATCH VERIFIER → INDEPENDENT JUDGE → RELEASE GATE). Uses the canonical findings contract v0.2.1.
---

# Security Audit Skill

## Contract
All findings MUST conform to `docs/FINDINGS_CONTRACT.md` and pass `scripts/validate_security_findings.py`.

Key rules:
- Hypothesis ≠ confirmed finding.
- `CONFIRMED` requires non-empty `evidence`.
- `PENDING_SANDBOX` is never treated as `CONFIRMED`.
- Deduplicate by location + category + root cause.
- Maintain a coverage ledger of examined vs pending items.

## Pipeline
1. **RECON** — attack surface + coverage plan (`security-recon`)
2. **HUNTERS** — hypothesized findings (`security-hunter`)
3. **VERIFIER** — reproduce / refute under isolation gate (`security-verifier`)
4. **REPRODUCTION / PATCH** — human or authorized implementer only after confirmation
5. **PATCH VERIFIER** — independent mitigation check (`patch-verifier`)
6. **INDEPENDENT JUDGE** — release-gate recommendation + provider/model metadata (`independent-judge`)
7. **RELEASE GATE** — human final decision

## Required artifacts
- Findings JSON (`schema_version` 0.2.1 preferred)
- Coverage ledger
- Verification / judge reports

## Safety
Exploitation only via the isolation executor documented in `docs/SECURITY_ISOLATION.md`. If isolation cannot be demonstrated, the executor must block and findings stay `PENDING_SANDBOX`.
