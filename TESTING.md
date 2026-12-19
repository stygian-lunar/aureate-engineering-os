# Testing

## Baseline validation

The Phase 1 validator checks required directories and documents and reports
missing components.

```bash
python3 tools/validate_repository.py
python3 -m unittest discover -s tests -p 'test_*.py'
```

## Security fixture principle

Phase 2 security tests must use isolated fixtures with known expected findings.
A finding detector is not considered working until it is executed against both
positive and negative fixtures.

## Phase 2 security validation

```bash
python3 tools/validate_repository.py
python3 -m unittest discover -s tests -p 'test_*.py'
python3 tools/acise/evaluate_security_fixtures.py
python3 tools/acise/scanner_validation.py
```

The scanner validation command is expected to exit non-zero while scanners are
unavailable. It reports `UNAVAILABLE`, never a pass or a clean-scan result.

The fixture evaluator tests deterministic detectability of isolated fixtures.
It does not establish that Copilot agents, live hooks, or third-party scanners
are operational.
