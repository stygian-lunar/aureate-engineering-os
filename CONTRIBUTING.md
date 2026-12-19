# Contributing

## Working agreements

- Keep changes small and testable.
- Follow repository instructions and governance.
- Add or update tests for behavior changes.
- Record meaningful decisions and progress.
- Do not bypass security controls or weaken assertions.

## Validation

Before submitting a change:

```bash
python3 tools/validate_repository.py
python3 -m unittest discover -s tests -p 'test_*.py'
git --no-pager diff --check
```

## Protected changes

Changes to governance, release gates, security policy, protected branch
configuration, and secret handling require documented authorization.
