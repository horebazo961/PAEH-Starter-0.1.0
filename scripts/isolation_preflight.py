#!/usr/bin/env python3
"""PAEH isolation preflight — block exploitation when isolation cannot be demonstrated.

This script performs best-effort checks from inside the current process.
It does NOT create a sandbox. A non-zero exit means: do not run exploitation tests.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

HARD_FAIL = []
WARNINGS = []

# Heuristic: production-like credential names
PROD_ENV_HINTS = (
    "AWS_SECRET_ACCESS_KEY",
    "GOOGLE_APPLICATION_CREDENTIALS",
    "OPENAI_API_KEY",
    "DATABASE_URL",
    "PROD_DB_PASSWORD",
    "STRIPE_SECRET_KEY",
)


def check_root() -> None:
    try:
        if hasattr(os, "geteuid") and os.geteuid() == 0:
            HARD_FAIL.append("Process appears to run as root (uid 0)")
    except Exception as e:  # noqa: BLE001
        WARNINGS.append(f"Could not determine euid: {e}")


def check_docker_socket() -> None:
    sock = Path("/var/run/docker.sock")
    if sock.exists():
        HARD_FAIL.append("Docker socket visible at /var/run/docker.sock")


def check_prod_env() -> None:
    for name in PROD_ENV_HINTS:
        if os.environ.get(name):
            # Do not print the value
            HARD_FAIL.append(f"Production-like environment variable present: {name}")


def check_writable_sensitive() -> None:
    for p in ("/etc", "/root"):
        path = Path(p)
        if path.exists() and os.access(path, os.W_OK):
            WARNINGS.append(f"Writable path detected: {p}")


def main() -> int:
    check_root()
    check_docker_socket()
    check_prod_env()
    check_writable_sensitive()

    print("PAEH isolation preflight")
    print("------------------------")
    if WARNINGS:
        print("Warnings:")
        for w in WARNINGS:
            print(f"  - {w}")
    if HARD_FAIL:
        print("HARD FAIL — exploitation MUST be blocked:")
        for h in HARD_FAIL:
            print(f"  - {h}")
        print("Result: BLOCK")
        return 1

    # Even with no hard fails, we cannot positively prove full isolation
    # (network, cgroups, namespaces). Document that fact.
    print("No hard-fail conditions detected from inside this process.")
    print("NOTE: Full isolation (network=none, cgroups, dropped caps) is NOT proven.")
    print("Result: INCONCLUSIVE — treat as BLOCK for exploitation until an external sandbox is attested.")
    return 2  # inconclusive → callers should still avoid exploitation


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:  # noqa: BLE001
        print(f"ERROR: preflight crashed: {e}", file=sys.stderr)
        sys.exit(2)
