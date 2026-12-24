# PAEH architecture

## Layers
1. Human direction: goal, constraints, priorities and approval.
2. Agent runtime: OpenCode session, selected model and subagents.
3. Instruction layer: `AGENTS.md`, project-specific rules and role prompts.
4. Capability layer: terminal, file editing, Git, search, MCP and skills.
5. Knowledge layer: project state, decisions, specs, evidence and research.
6. Control layer: tool permissions, approval gates, branch discipline and secret handling.
7. Verification layer: tests, builds, static analysis, runtime checks and independent review.

## Portability
`AGENTS.md` is the portable baseline. `.opencode/` contains OpenCode-specific conventions. Other agent platforms can adopt the same Markdown contracts with adapted configuration.
