# Quality gates

## Universal gates
- [ ] Acceptance criteria checked against observed behavior.
- [ ] Relevant tests or manual verification performed.
- [ ] No known critical regression unreported.
- [ ] Documentation/state updated where warranted.
- [ ] Final report lists actual commands and outcomes.

## Software project gates
- Unit tests for deterministic logic.
- Integration tests for subsystem boundaries.
- End-to-end tests for critical user flows.
- Static analysis and type checking where available.
- Dependency/license review for new packages.
- Basic performance measurement for performance-sensitive changes.

## Game project gates
- Project opens in the selected engine/version.
- Main scene loads without errors.
- Player controls and camera behave as specified.
- Collision and physics behave reproducibly.
- NPC/AI behavior is tested against explicit scenarios.
- Audio and animation events are synchronized.
- Performance is measured on target hardware.
- Assets have known provenance and compatible licenses.

## Security Assurance gates (0.2)
- [ ] Coverage ledger produced (examined vs pending).
- [ ] Findings conform to `audit/templates/findings.schema.json` (validated by script).
- [ ] No hypothesized finding promoted to confirmed without evidence.
- [ ] Confirmed critical findings resolved or explicitly accepted by human.
- [ ] High findings have an explicit human decision.
- [ ] Patch verification performed independently of the patch author when patches exist.
- [ ] No secrets exposed in the reviewed tree.
- [ ] Independent Judge recommendation recorded.
- [ ] Residual risks stated.

Installing the Security Assurance layer does **not** by itself make the system certified or safe for production.

## Evidence format
For each check record:
- Check name.
- Command or manual procedure.
- Environment/version.
- Expected result.
- Observed result.
- PASS / FAIL / NOT RUN.
- Evidence path or log reference.
