# Security Audit Protocol (PAEH 0.2.1)

## Purpose
Repeatable, evidence-driven multi-agent security assurance integrated with the PAEH operating model.

## Canonical contract
All findings MUST follow `docs/FINDINGS_CONTRACT.md` and pass `scripts/validate_security_findings.py`.

Critical rules:
- `CONFIRMED` requires non-empty `evidence`.
- `PENDING_SANDBOX` is **never** equivalent to `CONFIRMED`.
- Absence of reproduction does not prove absence of the defect.

## Pipeline
```
RECON → HUNTERS → VERIFIER → (REPRODUCTION) → PATCH → PATCH VERIFIER → INDEPENDENT JUDGE → RELEASE GATE (human)
```

## Roles
| Agent | Responsibility | Edit rights |
|-------|----------------|-------------|
| security-recon | Attack-surface map + coverage plan | Read-only |
| security-hunter | Hypothesized findings | Read-only (preferred) |
| security-verifier | Reproduce / refute under isolation gate | Read-heavy |
| patch-verifier | Independent patch validation | Read-only evaluation |
| independent-judge | Release-gate recommendation + provider/model metadata | Read-only |

## Isolation
Exploitation tests are gated by `scripts/isolation_preflight.py` and the design in `docs/SECURITY_ISOLATION.md`. If isolation cannot be demonstrated, status remains `PENDING_SANDBOX`.

## Secret & dependency scanning
Follow `docs/SECRET_AND_DEPENDENCY_SCANNING.md`. Do not claim history is clean unless it was examined.

## Release Gate — BLOCK when
- Critical CONFIRMED findings unresolved
- High findings without explicit human decision
- Mandatory tests failed or not executed
- Secrets exposed
- Incomplete patch verification for confirmed issues
- Coverage not backed by ledger
- Findings package fails contract validation

Final production approval is always human. This layer does **not** certify the system as secure.

## Implementation status (honest)

| Component | State |
|-----------|-------|
| Findings contract + schema 0.2.1 | Implemented |
| Robust validator + unit tests | Implemented & tested |
| Agent prompts aligned to contract | Implemented |
| Isolation preflight (block when unsafe) | Implemented & tested |
| Full container/VM sandbox | Pending infrastructure |
| Live multi-agent OpenCode orchestration | Not executed in this delivery |
| Orchestration data-flow simulation | Simulated & tested |
| Secret/history/SCA automated runs | Procedure documented; scans not claimed |
