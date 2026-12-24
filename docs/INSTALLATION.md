# Installation

## Prerequisites
- Git
- A coding agent runtime that can read Markdown agent contracts (OpenCode recommended for this starter)
- Optional: Node.js / Python only if the target project requires them

## Using this harness
1. Clone or copy the repository into a new project, or merge selected files into an existing repository after inspection.
2. Keep `AGENTS.md` as the portable baseline.
3. Adjust `opencode.jsonc` only if you use OpenCode and need different permission defaults.
4. Do not install every optional tool by default. Read project needs first.

## OpenCode
Launch from the project root:

```bash
opencode
```

Permissions are constrained by `opencode.jsonc`. Shell actions other than read-only Git status/diff/log require confirmation. Git push is denied by default.

## Templates
Copy templates from `templates/` into `docs/` or project-specific locations when starting a new feature or recording a decision.
