#!/usr/bin/env python3
"""Automated tests for scripts/validate_security_findings.py (contract 0.2.1)."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "scripts" / "validate_security_findings.py"


def run_validator(payload: dict | str) -> tuple[int, str]:
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as fh:
        if isinstance(payload, dict):
            json.dump(payload, fh)
        else:
            fh.write(payload)
        path = fh.name
    try:
        proc = subprocess.run(
            [sys.executable, str(VALIDATOR), path],
            capture_output=True,
            text=True,
        )
        out = (proc.stdout or "") + (proc.stderr or "")
        return proc.returncode, out
    finally:
        Path(path).unlink(missing_ok=True)


def base_finding(**overrides):
    f = {
        "id": "F-001",
        "category": "misconfiguration",
        "title": "Example",
        "status": "HYPOTHESIZED",
        "severity": "low",
        "confidence": "low",
        "affected_file": "a.py",
        "location": "line 1",
        "evidence": "pointer",
        "impact": "low impact",
        "exploitation_conditions": "unknown",
        "reproduction_result": "not_attempted",
        "verification_result": "not_attempted",
        "limitations": "none",
    }
    f.update(overrides)
    return f


def base_package(findings=None, **overrides):
    pkg = {
        "schema_version": "0.2.1",
        "generated_at": "2026-12-23T20:00:00Z",
        "findings": findings if findings is not None else [base_finding()],
    }
    pkg.update(overrides)
    return pkg


class ValidatorTests(unittest.TestCase):
    def test_valid_json(self):
        code, out = run_validator(base_package())
        self.assertEqual(code, 0, out)
        self.assertIn("VALIDATION PASSED", out)

    def test_malformed_json(self):
        code, out = run_validator("{not json")
        self.assertEqual(code, 2)
        self.assertIn("invalid JSON", out)

    def test_root_not_object(self):
        code, out = run_validator("[1, 2, 3]")
        self.assertEqual(code, 1)
        self.assertIn("Root value must be a JSON object", out)

    def test_missing_required_fields(self):
        code, out = run_validator({"schema_version": "0.2.1"})
        self.assertEqual(code, 1)
        self.assertIn("Missing required top-level field", out)

    def test_wrong_types(self):
        f = base_finding(confidence=3)  # type: ignore[arg-type]
        code, out = run_validator(base_package(findings=[f]))
        self.assertEqual(code, 1)
        self.assertIn("must be a string", out)

    def test_duplicate_ids(self):
        findings = [base_finding(id="F-001"), base_finding(id="F-001", title="Other")]
        code, out = run_validator(base_package(findings=findings))
        self.assertEqual(code, 1)
        self.assertIn("Duplicate finding id", out)

    def test_invalid_status(self):
        code, out = run_validator(base_package(findings=[base_finding(status="CONFIRMED_OK")]))
        self.assertEqual(code, 1)
        self.assertIn("status invalid", out)

    def test_confirmed_without_evidence(self):
        f = base_finding(status="CONFIRMED", evidence="   ")
        code, out = run_validator(base_package(findings=[f]))
        self.assertEqual(code, 1)
        self.assertIn("CONFIRMED requires non-empty evidence", out)

    def test_pending_sandbox_allowed(self):
        f = base_finding(status="PENDING_SANDBOX", evidence="isolation blocked")
        code, out = run_validator(base_package(findings=[f]))
        self.assertEqual(code, 0, out)

    def test_confirmed_with_evidence(self):
        f = base_finding(status="CONFIRMED", evidence="reproduced: stack trace X")
        code, out = run_validator(base_package(findings=[f]))
        self.assertEqual(code, 0, out)

    def test_invalid_datetime(self):
        code, out = run_validator(base_package(generated_at="yesterday"))
        self.assertEqual(code, 1)
        self.assertIn("ISO-8601", out)


if __name__ == "__main__":
    unittest.main()
