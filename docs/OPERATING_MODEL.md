# Operating model

## Lane 1 — ANSWER (read-only)
Use for explanations, research, comparisons, audits and recommendations.
Deliver: concise answer, evidence quality, uncertainties and suggested next step.
Do not modify files.

## Lane 2 — FOCUSED CHANGE
Use for a bounded feature, bug fix or refactor with limited dependencies.
1. State goal and scope.
2. Inspect code and working tree.
3. Write acceptance criteria.
4. Implement the smallest coherent change.
5. Test and inspect diff.
6. Update docs if needed.
7. Report evidence and remaining risks.

Suggested feature note: `docs/features/YYYY-MM-DD-short-name.md`.

## Lane 3 — SPEC-DRIVEN DEVELOPMENT
Use when multiple systems or decisions interact, the work spans multiple phases, or failure has high cost.
1. Discovery and current-state audit.
2. Requirements and non-goals.
3. Architecture options and trade-offs.
4. User approval of the selected spec.
5. Implementation plan and dependency graph.
6. Incremental implementation.
7. Verification at each milestone.
8. Independent review.
9. Documentation and handoff.

Never treat a generated spec as user approval. Wait for explicit acceptance before implementation when the spec changes scope, architecture, cost or risk.

## Risk scale
- R0: explanation or read-only inspection.
- R1: local, reversible, low-impact change.
- R2: multi-file feature, dependency addition, schema or architecture change.
- R3: destructive, security-sensitive, external, production, financial or irreversible action.

R2 requires a plan and explicit risk disclosure. R3 requires explicit user approval before action.

## Task status vocabulary
- NOT STARTED
- IN PROGRESS
- BLOCKED
- IMPLEMENTED — not yet verified
- VERIFIED
- PARTIALLY VERIFIED
- DEFERRED

Never use VERIFIED without recorded evidence.
