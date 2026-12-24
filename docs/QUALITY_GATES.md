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

## Evidence format
For each check record:
- Check name.
- Command or manual procedure.
- Environment/version.
- Expected result.
- Observed result.
- PASS / FAIL / NOT RUN.
- Evidence path or log reference.
