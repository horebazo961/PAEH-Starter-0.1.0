# Personal AI Engineering Harness (PAEH)

**A reusable, evidence-driven harness for OpenCode and other coding agents.**

PAEH is a personal engineering operating system for building software with AI agents. It prioritizes evidence over claims, inspection before editing, proportional planning, and human ownership of consequential decisions.

Inspired by public design ideas in [Eric Risco's rsc-harness](https://github.com/ericrisco/rsc-harness). PAEH is an independent implementation, not a fork.

## Core principles

1. Evidence over claims
2. Inspect before editing
3. Plan proportionally to risk
4. Preserve working software
5. Teach while building
6. Project-local knowledge
7. Least privilege
8. No invented facts
9. Portable by design (`AGENTS.md`)
10. Human owns consequential decisions

## Quick start

```bash
git clone https://github.com/horebazo961/PAEH-Starter-0.1.0.git
cd PAEH-Starter-0.1.0
```

```bash
opencode
```

See `docs/INSTALLATION.md` before optional integrations.

## Work lanes

- **ANSWER** — read-only
- **FOCUSED CHANGE** — bounded change + verification
- **SPEC-DRIVEN** — multi-system / high-risk with approval
- **SECURITY ASSURANCE (0.2.1)** — multi-agent audit pipeline

## Security Assurance Layer 0.2.1

| Component | Path | State |
|-----------|------|-------|
| Canonical findings contract | `docs/FINDINGS_CONTRACT.md` | Implemented |
| Schema | `audit/templates/findings.schema.json` | Implemented |
| Validator | `scripts/validate_security_findings.py` | Implemented + tested |
| Isolation preflight | `scripts/isolation_preflight.py` | Implemented (blocks when unsafe) |
| Agents | `.opencode/agents/security-*.md`, `patch-verifier.md`, `independent-judge.md` | Implemented (prompts) |
| Skill | `.opencode/skills/security-audit/SKILL.md` | Implemented |
| Protocol | `docs/SECURITY_AUDIT_PROTOCOL.md` | Implemented |
| Secret/dependency procedure | `docs/SECRET_AND_DEPENDENCY_SCANNING.md` | Documented |
| Full sandbox runtime | — | **Pending** infrastructure |
| Live multi-agent orchestration | — | **Not executed** in this delivery |
| Pipeline data-flow tests | `tests/test_orchestration_simulation.py` | **Simulated** & tested |

**Installing this layer does not certify the system as secure.** Final production approval is always human.

```bash
python3 scripts/validate_security_findings.py path/to/findings.json
python3 -m unittest tests.test_validate_security_findings tests.test_orchestration_simulation -v
python3 scripts/isolation_preflight.py   # non-zero => do not exploit
```

## Structure

```
.
├── AGENTS.md
├── opencode.jsonc
├── .opencode/agents/ … skills/
├── audit/templates/
├── docs/   (incl. FINDINGS_CONTRACT, SECURITY_*, …)
├── scripts/
├── tests/
└── templates/
```

## License

MIT — see LICENSE.
