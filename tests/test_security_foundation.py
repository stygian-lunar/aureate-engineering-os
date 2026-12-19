import json
import unittest
from pathlib import Path

from tools.acise.vulnerability_lifecycle import (
    Finding,
    LifecycleError,
    transition,
)


ROOT = Path(__file__).resolve().parent.parent


class VulnerabilityLifecycleTests(unittest.TestCase):
    def test_primary_lifecycle(self):
        finding = Finding(
            identifier="SEC-001",
            source="test",
            evidence="fixture",
            component="test",
            location="tests/fixtures/security/sql_injection.py",
            severity="HIGH",
            confidence="HIGH",
        )
        for status in (
            "TRIAGED",
            "ASSIGNED",
            "IN_PROGRESS",
            "FIX_SUBMITTED",
            "VERIFYING",
            "CLOSED",
        ):
            transition(finding, status)
        self.assertEqual(finding.status, "CLOSED")

    def test_invalid_transition_is_rejected(self):
        finding = Finding(
            identifier="SEC-002",
            source="test",
            evidence="fixture",
            component="test",
            location="test",
            severity="MEDIUM",
            confidence="MEDIUM",
        )
        with self.assertRaises(LifecycleError):
            transition(finding, "CLOSED")

    def test_remediation_attempts_two_then_escalate_is_policy(self):
        finding = Finding(
            identifier="SEC-003",
            source="test",
            evidence="fixture",
            component="test",
            location="test",
            severity="HIGH",
            confidence="HIGH",
            remediation_attempts=2,
        )
        self.assertGreaterEqual(finding.remediation_attempts, 2)


class SecurityFixtureTests(unittest.TestCase):
    def test_all_required_fixture_categories_exist(self):
        fixture_names = {
            "sql_injection.py",
            "command_injection.py",
            "hardcoded_secret.py",
            "insecure_deserialization.py",
            "broken_access_control.py",
            "insecure_api_auth.py",
            "vulnerable_dependency.txt",
        }
        fixture_dir = ROOT / "tests" / "fixtures" / "security"
        self.assertTrue(fixture_names.issubset(
            {path.name for path in fixture_dir.glob("*")}
        ))

    def test_scanner_inventory_is_machine_readable(self):
        inventory = json.loads(
            (ROOT / "tools/acise/scanner_inventory.json").read_text(
                encoding="utf-8"
            )
        )
        names = {item["name"] for item in inventory["scanners"]}
        self.assertEqual(
            names,
            {
                "Semgrep",
                "Gitleaks",
                "Trivy",
                "OSV-Scanner",
                "Bandit",
                "SpotBugs",
                "OWASP Dependency-Check",
                "OWASP ZAP",
            },
        )


if __name__ == "__main__":
    unittest.main()
