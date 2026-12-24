---
name: project-discovery
description: Use before significant changes or when entering an unfamiliar repository to map its stack, architecture, status and risks.
---

# Project discovery

1. Confirm repository root and Git status.
2. Read applicable agent instructions and README.
3. Inspect manifests, lockfiles, build scripts and engine/project files.
4. Map entry points, major modules, tests and external services.
5. Identify generated files, secrets and user-owned assets.
6. Run safe baseline checks if feasible.
7. Produce a concise current-state report:
   - stack and versions;
   - architecture map;
   - how to run/build/test;
   - known issues;
   - uncommitted work;
   - unknowns;
   - recommended next action.

Do not edit files during discovery unless explicitly authorized.
