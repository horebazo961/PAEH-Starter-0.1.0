#!/usr/bin/env python3
"""Validate PAEH security findings JSON (contract v0.2.1).

Implementation notes
--------------------
This validator is stdlib-only. It does **not** implement a full JSON Schema
Draft 2020-12 engine. It enforces the rules listed in docs/FINDINGS_CONTRACT.md
and the checks below. Optional dependency `jsonschema` is used when available
for additional structural checks against audit/templates/findings.schema.json.

Rules implemented here:
- Root must be a JSON object
- Required package fields: schema_version, generated_at, findings
- schema_version in {0.2, 0.2.1}
- generated_at must parse as ISO-8601 date-time
- findings must be a list of objects
- Required finding fields (all contract fields)
- Types: strings for scalar fields
- Enum checks for category, status, confidence, severity
- Unique finding ids
- CONFIRMED findings must have non-empty evidence
- PENDING_SANDBOX is accepted but never treated as CONFIRMED

Rules NOT implemented by this stdlib path:
- Full format/annotation support of Draft 2020-12
- $ref resolution beyond the local schema file when jsonschema is absent
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

REQUIRED_TOP = ("schema_version", "generated_at", "findings")
REQUIRED_FINDING = (
    "id",
    "category",
    "title",
    "status",
    "severity",
    "confidence",
    "affected_file",
    "location",
    "evidence",
    "impact",
    "exploitation_conditions",
    "reproduction_result",
    "verification_result",
    "limitations",
)
ALLOWED_SCHEMA = {"0.2", "0.2.1"}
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
ALLOWED_SEVERITY = {
    "critical",
    "high",
    "medium",
    "low",
    "informational",
    "unclassified",
}
ALLOWED_CATEGORY = {
    "injection",
    "authn",
    "authz",
    "secret-exposure",
    "insecure-default",
    "misconfiguration",
    "supply-chain",
    "crypto",
    "xss",
    "ssrf",
    "path-traversal",
    "privilege-escalation",
    "denial-of-service",
    "information-disclosure",
    "other",
}

# Loose ISO-8601 check (accepts Z or offset)
_ISO_RE = re.compile(
    r"^\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?$"
)


def _is_iso_datetime(value: str) -> bool:
    if not isinstance(value, str) or not _ISO_RE.match(value.strip()):
        return False
    # Normalize for fromisoformat
    v = value.strip().replace("Z", "+00:00").replace(" ", "T")
    try:
        datetime.fromisoformat(v)
        return True
    except ValueError:
        return False


def validate(data: Any) -> list[str]:
    errors: list[str] = []

    if not isinstance(data, dict):
        return ["Root value must be a JSON object"]

    for key in REQUIRED_TOP:
        if key not in data:
            errors.append(f"Missing required top-level field: {key}")

    sv = data.get("schema_version")
    if sv is not None and sv not in ALLOWED_SCHEMA:
        errors.append(f"schema_version must be one of {sorted(ALLOWED_SCHEMA)}, got {sv!r}")

    ga = data.get("generated_at")
    if ga is not None and not _is_iso_datetime(ga):
        errors.append(f"generated_at must be ISO-8601 date-time, got {ga!r}")

    findings = data.get("findings")
    if findings is None:
        return errors
    if not isinstance(findings, list):
        errors.append("'findings' must be a list")
        return errors

    seen_ids: set[str] = set()
    for i, f in enumerate(findings):
        prefix = f"findings[{i}]"
        if not isinstance(f, dict):
            errors.append(f"{prefix} must be an object")
            continue

        for key in REQUIRED_FINDING:
            if key not in f:
                errors.append(f"{prefix} missing required field: {key}")

        # Type checks for present fields
        for key in REQUIRED_FINDING:
            if key in f and not isinstance(f[key], str):
                errors.append(f"{prefix}.{key} must be a string")

        fid = f.get("id")
        if isinstance(fid, str):
            if not fid.strip():
                errors.append(f"{prefix}.id must be non-empty")
            elif fid in seen_ids:
                errors.append(f"Duplicate finding id: {fid}")
            else:
                seen_ids.add(fid)

        title = f.get("title")
        if isinstance(title, str) and not title.strip():
            errors.append(f"{prefix}.title must be non-empty")

        status = f.get("status")
        if status is not None and status not in ALLOWED_STATUS:
            errors.append(f"{prefix}.status invalid: {status!r}")

        conf = f.get("confidence")
        if conf is not None and conf not in ALLOWED_CONFIDENCE:
            errors.append(f"{prefix}.confidence invalid: {conf!r}")

        sev = f.get("severity")
        if sev is not None and sev not in ALLOWED_SEVERITY:
            errors.append(f"{prefix}.severity invalid: {sev!r}")

        cat = f.get("category")
        if cat is not None and cat not in ALLOWED_CATEGORY:
            errors.append(f"{prefix}.category invalid: {cat!r}")

        # CONFIRMED requires non-empty evidence
        if status == "CONFIRMED":
            evidence = f.get("evidence")
            if not isinstance(evidence, str) or not evidence.strip():
                errors.append(
                    f"{prefix}: status CONFIRMED requires non-empty evidence"
                )

        # PENDING_SANDBOX must not be treated as confirmed elsewhere;
        # we only ensure the status value itself is distinct (already in enum).

    return errors


def try_jsonschema(data: dict[str, Any], schema_path: Path | None) -> list[str]:
    """Optional deeper check if jsonschema is installed."""
    if schema_path is None or not schema_path.is_file():
        return []
    try:
        import jsonschema  # type: ignore
        from jsonschema import Draft202012Validator  # type: ignore
    except ImportError:
        return []

    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)
        return [
            f"jsonschema: {e.message} (path: {'.'.join(str(p) for p in e.absolute_path) or '$'})"
            for e in sorted(validator.iter_errors(data), key=lambda e: list(e.path))
        ]
    except Exception as e:  # noqa: BLE001 — report, do not crash
        return [f"jsonschema check skipped due to error: {e}"]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate PAEH security findings JSON (contract 0.2.1)"
    )
    parser.add_argument("path", type=Path, help="Path to findings JSON file")
    parser.add_argument(
        "--schema",
        type=Path,
        default=None,
        help="Optional path to findings.schema.json for jsonschema check",
    )
    args = parser.parse_args()

    if not args.path.is_file():
        print(f"ERROR: file not found: {args.path}", file=sys.stderr)
        return 2

    try:
        raw = args.path.read_text(encoding="utf-8")
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        print(f"ERROR: invalid JSON: {e}", file=sys.stderr)
        return 2
    except OSError as e:
        print(f"ERROR: cannot read file: {e}", file=sys.stderr)
        return 2

    errors = validate(data)

    schema_path = args.schema
    if schema_path is None:
        # Try conventional location relative to this script
        candidate = Path(__file__).resolve().parent.parent / "audit" / "templates" / "findings.schema.json"
        if candidate.is_file():
            schema_path = candidate
    if isinstance(data, dict):
        errors.extend(try_jsonschema(data, schema_path))

    if errors:
        print("VALIDATION FAILED")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("VALIDATION PASSED")
    if isinstance(data, dict):
        print(f"  schema_version: {data.get('schema_version')}")
        print(f"  findings: {len(data.get('findings') or [])}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:  # noqa: BLE001 — never die with traceback for callers
        print(f"ERROR: unexpected failure: {e}", file=sys.stderr)
        sys.exit(2)
