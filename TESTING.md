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
