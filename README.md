# Personal AI Engineering Harness (PAEH)

**A reusable, evidence-driven harness for OpenCode and other coding agents.**

PAEH is a personal engineering operating system for building software with AI agents. It is designed around the user's demonstrated workflow: describe a target outcome, inspect the existing project, break work into phases, delegate implementation to OpenCode, inspect the result, test it, document the evidence, and preserve a working version in Git.

It is inspired by the public design ideas in [Eric Risco's rsc-harness](https://github.com/ericrisco/rsc-harness): project knowledge outside chat, progressive skills, explicit work lanes, reviewable plans, and evidence over claims. PAEH is an independent implementation, not a fork or a reproduction of rsc-harness.

## Core principles

1. **Evidence over claims:** never report a task as complete without observable verification.
2. **Inspect before editing:** map the repository, identify the stack, entry points, dependencies and existing conventions.
3. **Plan proportionally to risk:** small changes use a short plan; multi-system changes require a specification and approval.
4. **Preserve working software:** use Git checkpoints and avoid broad rewrites without a migration plan.
5. **Teach while building:** explain important architectural decisions and give the user a concise learning outcome.
6. **Project-local knowledge:** durable decisions live in versioned Markdown, not only in chat history.
7. **Least privilege:** use read-only access by default where possible; ask before destructive, external or costly actions.
8. **No invented facts:** distinguish verified facts, assumptions, hypotheses and unknowns.
9. **Portable by design:** keep core rules in `AGENTS.md`; add provider-specific configuration only where supported.
10. **Human owns consequential decisions:** architecture trade-offs, secrets, deployment, destructive actions and spending require approval.

## Quick start

```bash
git clone <your-repository-url>
cd PERSONAL-AI-ENGINEERING-HARNESS
```

Copy the starter files into a new project, or use this repository as a template. For an existing project, inspect first and merge the relevant files rather than overwriting project-specific instructions.

OpenCode can be launched from either VS Code's integrated terminal or a system terminal:

```bash
opencode
```

Read `docs/INSTALLATION.md` before installing optional integrations. Do not install every tool by default.

## Work lanes

- **ANSWER** — read-only explanations, research, comparisons, audits.
- **FOCUSED CHANGE** — bounded feature, bugfix or refactor.
- **SPEC-DRIVEN DEVELOPMENT** — multi-system or high-risk work with explicit approval.

See `docs/OPERATING_MODEL.md` for the full protocol.

## Structure

```
.
├── AGENTS.md                 # Portable agent contract (core)
├── opencode.jsonc            # OpenCode permissions & subagents
├── .opencode/
│   ├── agents/               # Role prompts (architect, researcher, reviewer...)
│   ├── commands/             # Slash-style commands
│   └── skills/               # Progressive skills
├── docs/                     # Operating model, quality gates, architecture...
├── templates/                # PROJECT_STATE, FEATURE_SPEC, DECISION_RECORD
└── examples/                 # Reference project briefs
```

## License

MIT — see LICENSE.
