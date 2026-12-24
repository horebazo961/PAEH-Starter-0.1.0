#!/usr/bin/env python3
"""Simulation of the Security Assurance pipeline data flow (not a live multi-agent run).

This test demonstrates transfer of structured findings between stages using the
canonical contract. It does **not** claim that a real OpenCode multi-agent
orchestration was executed.
"""

from __future__ import annotations

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "scripts" / "validate_security_findings.py"


def validate_pkg(pkg: dict) -> int:
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as fh:
        json.dump(pkg, fh)
        path = fh.name
    try:
        return subprocess.run(
            [sys.executable, str(VALIDATOR), path],
            capture_output=True,
            text=True,
        ).returncode
    finally:
        Path(path).unlink(missing_ok=True)


def new_finding(**kw):
    base = {
        "id": "F-100",
        "category": "injection",
        "title": "Simulated SQLi candidate",
        "status": "HYPOTHESIZED",
        "severity": "high",
        "confidence": "medium",
        "affected_file": "api/query.py",
        "location": "line 42",
        "evidence": "string concatenation in SQL builder",
        "impact": "potential data exfiltration",
        "exploitation_conditions": "authenticated user",
        "reproduction_result": "not_attempted",
        "verification_result": "not_attempted",
        "limitations": "simulation only",
    }
    base.update(kw)
    return base


class OrchestrationSimulation(unittest.TestCase):
    def test_pipeline_state_transitions_and_gates(self):
        # RECON → HUNTER
        pkg = {
            "schema_version": "0.2.1",
            "generated_at": "2026-12-23T21:00:00Z",
            "project": "simulation",
            "findings": [new_finding()],
        }
        self.assertEqual(validate_pkg(pkg), 0)

        # Duplicate detection
        dup = copy.deepcopy(pkg)
        dup["findings"].append(new_finding(id="F-100", title="dup"))
        self.assertEqual(validate_pkg(dup), 1)

        # Incomplete finding rejected
        bad = copy.deepcopy(pkg)
        del bad["findings"][0]["evidence"]
        self.assertEqual(validate_pkg(bad), 1)

        # VERIFIER: cannot prove isolation → PENDING_SANDBOX
        pending = copy.deepcopy(pkg)
        pending["findings"][0]["status"] = "PENDING_SANDBOX"
        pending["findings"][0]["reproduction_result"] = "blocked: isolation inconclusive"
        pending["findings"][0]["verification_result"] = "not_attempted"
        self.assertEqual(validate_pkg(pending), 0)

        # CONFIRMED without evidence → blocked by validator
        confirmed_bad = copy.deepcopy(pkg)
        confirmed_bad["findings"][0]["status"] = "CONFIRMED"
        confirmed_bad["findings"][0]["evidence"] = ""
        self.assertEqual(validate_pkg(confirmed_bad), 1)

        # CONFIRMED with evidence
        confirmed = copy.deepcopy(pkg)
        confirmed["findings"][0]["status"] = "CONFIRMED"
        confirmed["findings"][0]["evidence"] = "reproduced with payload X in sandbox"
        confirmed["findings"][0]["reproduction_result"] = "success"
        confirmed["findings"][0]["verification_result"] = "confirmed"
        self.assertEqual(validate_pkg(confirmed), 0)

        # PATCH VERIFIER: not mitigated
        not_mit = copy.deepcopy(confirmed)
        not_mit["findings"][0]["status"] = "NOT_MITIGATED"
        not_mit["findings"][0]["verification_result"] = "original PoC still succeeds"
        self.assertEqual(validate_pkg(not_mit), 0)

        # RELEASE GATE simulation: unresolved high/critical → human must block
        residual = [
            f
            for f in not_mit["findings"]
            if f["status"] in {"CONFIRMED", "NOT_MITIGATED", "PARTIALLY_MITIGATED"}
            and f["severity"] in {"critical", "high"}
        ]
        self.assertTrue(residual)  # gate would BLOCK

        # Judge metadata recorded
        not_mit["judge_metadata"] = {
            "provider": "simulation",
            "model": "n/a",
            "model_version": "n/a",
            "evaluation_context": "unit test",
            "artifacts_examined": ["findings.json"],
            "dictamen": "BLOCK_RELEASE",
            "independence_limitations": "same process as simulation; not independent",
        }
        self.assertEqual(validate_pkg(not_mit), 0)


if __name__ == "__main__":
    unittest.main()
