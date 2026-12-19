# Security Policy

## Release gates

High and critical findings block the relevant release until remediated,
independently verified, or handled through authorized and expiring accepted-risk
process.

## Required controls

- SAST
- DAST
- dependency and licence analysis
- secret detection
- container and infrastructure scanning
- API security testing
- secure coding review
- threat modeling
- AI agent security review
- model and dependency licence review

Deterministic scanners are required controls. AI-assisted analysis supplements
but never replaces deterministic evidence.

## Remediation procedure

1. Identify and reproduce safely.
2. Investigate the root cause.
3. Assess impact.
4. Prepare a minimal remediation.
5. Implement with authorization.
6. Add regression tests.
7. Run security checks.
8. Obtain independent verification.
9. Record closure evidence.

The finding implementer may not approve closure.

## Escalation

Stop and escalate for unclear root causes, repeated failures, destructive
operations, policy changes, secrets or privileged credentials, irreversible
deployment requests, or deployment to public systems without approval.

## Autonomous remediation limit

Remediation agents may make at most two bounded attempts for one finding.
After two failed attempts, stop and escalate. The implementing agent may never
approve closure; independent verification is mandatory.

## Suppression and accepted risk

Findings may not be suppressed or downgraded to avoid a release block. An
accepted-risk decision requires explicit human authorization, scope, expiry,
compensating controls, and evidence.
