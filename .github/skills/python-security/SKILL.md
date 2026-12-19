---
name: python-security
description: Review Python input handling, dependencies, dynamic execution, serialization, secrets, and framework security. Use for Python security analysis.
argument-hint: "[Python component]"
---
# Python Security

1. Trace tainted inputs to SQL, shell, template, file, and deserialization sinks.
2. Review dynamic execution, YAML/pickle usage, subprocess arguments, and eval.
3. Check framework authentication, authorization, CSRF, and secret handling.
4. Pin and audit dependencies and hashes where appropriate.
5. Use fixtures and tests rather than real credentials or external services.
6. Escalate privileged or destructive execution before running it.
