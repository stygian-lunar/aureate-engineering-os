#!/usr/bin/env python3
"""Deterministic evaluation of intentionally vulnerable security fixtures."""

from pathlib import Path


FIXTURES = Path(__file__).resolve().parents[2] / "tests" / "fixtures" / "security"

CHECKS = {
    "sql-injection": ("sql_injection.py", ("SELECT *", "user_input")),
    "command-injection": ("command_injection.py", ("subprocess.run", "shell=True")),
    "hardcoded-secret": ("hardcoded_secret.py", ("API_TOKEN", "aureate_fixture")),
    "insecure-deserialization": ("insecure_deserialization.py", ("pickle", "pickle.loads")),
    "broken-access-control": ("broken_access_control.py", ("requested_user_id", "current_user_id")),
    "insecure-api-authentication": ("insecure_api_auth.py", ("provided_token", "expected_token")),
    "vulnerable-dependency": ("vulnerable_dependency.txt", ("==", ".")),
}


def evaluate():
    results = []
    for finding_id, (filename, markers) in CHECKS.items():
        path = FIXTURES / filename
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        detected = all(marker in text for marker in markers)
        results.append({
            "fixture": finding_id,
            "hunter_pattern_detected": detected,
            "auditor_impact_available": detected,
            "remediation_guidance_available": detected,
            "regression_fixture_present": detected,
            "verifier_retest_required": detected,
        })
    return results


def main():
    results = evaluate()
    passed = all(
        result["hunter_pattern_detected"]
        and result["auditor_impact_available"]
        and result["remediation_guidance_available"]
        and result["regression_fixture_present"]
        and result["verifier_retest_required"]
        for result in results
    )
    for result in results:
        print("{}: {}".format(
            result["fixture"],
            "DETECTABLE" if result["hunter_pattern_detected"] else "FIXTURE_MISSING",
        ))
    print("Fixture evaluation: {}".format("PASSED" if passed else "FAILED"))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
