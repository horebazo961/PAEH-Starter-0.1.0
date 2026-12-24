#!/usr/bin/env python3
"""Validate PAEH security findings JSON against the 0.2 schema (lightweight, stdlib only)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

REQUIRED_TOP = {"schema_version", "generated_at", "findings"}
REQUIRED_FINDING = {"id", "category", "title", "status", "confidence"}
ALLOWED_STATUS = {
    "HYPOTHESIZED",
    "NEEDS_VERIFICATION",
    "CONFIRMED",
    "REFUTED",
    "PARTIALLY_CONFIRMED",
    "UNABLE_TO_REPRODUCE",
    "PENDING_SANDBOX",
    "MITIGATED",
    "PARTIALLY_MITIGATED",
    "NOT_MITIGATED",
    "DEFERRED",
}
ALLOWED_CONFIDENCE = {"low", "medium", "high"}


def validate(data: dict[str, Any]) -> list[str]:
    errors: list[str] = []

    missing = REQUIRED_TOP - set(data)
    if missing:
        errors.append(f"Missing top-level keys: {sorted(missing)}")

    if data.get("schema_version") != "0.2":
        errors.append(f"schema_version must be '0.2', got {data.get('schema_version')!r}")

    findings = data.get("findings")
    if not isinstance(findings, list):
        errors.append("'findings' must be a list")
        return errors

    seen_ids: set[str] = set()
    for i, f in enumerate(findings):
        if not isinstance(f, dict):
            errors.append(f"findings[{i}] is not an object")
            continue
        miss = REQUIRED_FINDING - set(f)
        if miss:
            errors.append(f"findings[{i}] missing keys: {sorted(miss)}")
        fid = f.get("id")
        if isinstance(fid, str):
            if fid in seen_ids:
                errors.append(f"Duplicate finding id: {fid}")
            seen_ids.add(fid)
        status = f.get("status")
        if status not in ALLOWED_STATUS:
            errors.append(f"findings[{i}].status invalid: {status!r}")
        conf = f.get("confidence")
        if conf not in ALLOWED_CONFIDENCE:
            errors.append(f"findings[{i}].confidence invalid: {conf!r}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate PAEH security findings JSON")
    parser.add_argument("path", type=Path, help="Path to findings JSON file")
    args = parser.parse_args()

    if not args.path.is_file():
        print(f"ERROR: file not found: {args.path}", file=sys.stderr)
        return 2

    try:
        data = json.loads(args.path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"ERROR: invalid JSON: {e}", file=sys.stderr)
        return 2

    errors = validate(data)
    if errors:
        print("VALIDATION FAILED")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("VALIDATION PASSED")
    print(f"  findings: {len(data.get('findings', []))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
