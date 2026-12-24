# Security Audit Protocol (PAEH 0.2)

## Purpose
Define a repeatable, evidence-driven multi-agent security assurance process that integrates with the existing PAEH operating model without replacing it.

## Pipeline
```
RECON → HUNTERS → VERIFIER → (REPRODUCTION) → PATCH → PATCH VERIFIER → INDEPENDENT JUDGE → RELEASE GATE (human)
```

## Roles
| Agent | Responsibility | Edit rights |
|-------|----------------|-------------|
| security-recon | Attack-surface map + coverage plan | Read-only |
| security-hunter | Hypothesized findings with evidence | Read-only (preferred) |
| security-verifier | Reproduce / refute findings | Read-heavy; sandbox only for exploitation |
| patch-verifier | Independent validation of patches | Read-only evaluation of patch + tests |
| independent-judge | Release-gate recommendation | Read-only |

## Evidence requirements
Every finding must carry:
- Unique ID
- Category
- Affected file / location
- Evidence
- Impact
- Exploitation conditions (when known)
- Confidence
- Reproduction status
- Verification result
- Limitations

Hypothesis is never promoted to confirmed without recorded evidence.

## Sandbox requirements (exploitation)
Minimum isolation guarantees:
- No production credentials
- No access to internal networks
- No Docker socket
- No privileged execution
- No sensitive host mounts
- Network disabled by default
- Non-privileged user
- Resource and time limits
- Disposable test data

If any of the above cannot be guaranteed, do **not** run exploitation tests. Mark the finding `PENDING_SANDBOX`.

## Release Gate (blocking conditions)
- Critical confirmed vulnerabilities unresolved
- High findings without explicit human decision
- Mandatory tests failed or not executed
- Secrets exposed
- Incomplete patch verification for confirmed issues
- Coverage declared but not backed by ledger

Final production approval is always human. Installing this layer does **not** certify the system as secure.

## Artifacts
- Findings document conforming to `audit/templates/findings.schema.json`
- Coverage ledger (`audit/templates/coverage-ledger.json`)
- Verification and judge reports

## Validation
Run `scripts/validate_security_findings.py` against any findings JSON before treating the audit package as complete.
