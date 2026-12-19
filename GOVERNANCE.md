# Engineering Governance

## Organizational charter

Aureate Engineering OS is organized into Engineering Leadership, Application
Engineering, Application Security, Quality Engineering, DevOps and Reliability,
and AI Research and Knowledge.

## Authority boundaries

- Engineering Leadership coordinates work and resolves technical conflicts.
- Application teams implement authorized application changes in the application
  repository and submit evidence.
- Application Security defines security policy, triages findings, and has
  authority to block unsafe releases.
- Quality Engineering owns test strategy and may block releases on unresolved
  release-quality gates.
- DevOps and Reliability owns build, deployment, and infrastructure evidence,
  but cannot bypass protected release controls.
- AI Research and Knowledge may propose improvements but cannot silently
  modify protected policies.

## Permission model

| Area | Read-only roles | Modifying roles | Prohibited |
| --- | --- | --- | --- |
| Source and tests | Review, auditor, test roles | Authorized engineering roles | No direct protected-branch push |
| Security findings | Auditors and verifiers | Triage and remediation roles | Implementer cannot self-approve |
| Security policy | All review roles | Authorized governance maintainers | Automated silent modification |
| Secrets and credentials | No content access | Provisioning roles outside agents | Logging or exposure |
| Releases | Quality and security roles | Release roles | Public deployment without approval |

## Remediation lifecycle

`DETECTED -> TRIAGED -> ASSIGNED -> IN_PROGRESS -> FIX_SUBMITTED -> VERIFYING -> CLOSED`

Supporting states: `FALSE_POSITIVE`, `ACCEPTED_RISK`, `BLOCKED`, `REOPENED`.

Closing a high or critical finding requires independent verification and
regression evidence. Accepted risk requires a named approver and expiry.

The detailed state machine is in
[vulnerability-lifecycle.md](governance/vulnerability-lifecycle.md), and the
approval matrix is in [approval-matrix.md](governance/approval-matrix.md).
