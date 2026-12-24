# Security Isolation Design (PAEH 0.2.1)

## Status

| Aspect | State |
|--------|-------|
| Design documented | **Implemented** |
| Pre-flight environment checks in executor | **Implemented** (stdlib checks) |
| Full container/VM sandbox with resource limits | **Pending** — requires host infrastructure not present in this delivery |
| Live exploitation inside proven sandbox | **Blocked** until isolation can be demonstrated |

This document describes the **required** isolation properties and the current executor behaviour. It does **not** claim that a production-grade sandbox is running.

## Minimum isolation requirements

Before any exploitation test:

1. No production credentials in the environment
2. No access to production systems
3. Network disabled by default
4. No Docker socket mounted
5. No privileged execution
6. No sensitive host mounts
7. Non-privileged user
8. CPU, memory and time limits
9. Disposable test data only
10. Cleanup after execution

## Executor behaviour (`scripts/isolation_preflight.py`)

The preflight script checks what can be verified from inside the current process:

- Presence of obvious production-like env vars (heuristic)
- Whether the process appears to run as root
- Whether `/var/run/docker.sock` is visible
- Basic resource limit visibility (when available)

**If any hard-fail condition is detected, the executor exits non-zero and must block exploitation.**

Agents are instructed to set finding status to `PENDING_SANDBOX` when the executor blocks.

## What is NOT claimed

- We do **not** claim that network is actually disabled on the host.
- We do **not** claim cgroup/namespace isolation is active unless an external orchestrator provides it.
- We do **not** simulate a sandbox and then report it as real isolation.

## Path to a real sandbox (pending infrastructure)

Recommended future options (choose one, document the choice):

- Rootless Podman/Docker with `--network=none`, read-only rootfs, dropped caps, seccomp, resource limits
- Dedicated ephemeral VM or firecracker microVM
- CI job with hardened runner + explicit allow-list of tools

Until one of these is provisioned and the preflight can positively assert isolation, exploitation tests remain blocked.
