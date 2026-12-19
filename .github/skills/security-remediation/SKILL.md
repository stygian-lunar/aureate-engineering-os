---
name: security-remediation
description: Apply bounded, minimal security fixes and regression tests while preserving independent verification. Use for authorized remediation.
argument-hint: "[finding]"
---
# Security Remediation

1. Reproduce the finding safely and confirm its root cause.
2. Prepare the smallest fix and explain affected behavior.
3. Apply it only in an isolated working branch or authorized workspace.
4. Add or update a failing-then-passing regression test.
5. Run relevant tests and every available applicable scanner.
6. Submit evidence to an independent verifier.
7. Stop after two attempts; escalate unclear, destructive, or privileged work.
8. Never weaken tests, disable scanners, or approve your own fix.
