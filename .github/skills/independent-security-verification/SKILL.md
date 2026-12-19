---
name: independent-security-verification
description: Independently verify or reject a security remediation with reproducible evidence. Use after FIX_SUBMITTED.
argument-hint: "[finding]"
---
# Independent Security Verification

1. Re-open the original finding and confirm reproduction details.
2. Review the fix separately without implementing changes.
3. Retest the vulnerable path and alternate representations.
4. Inspect regression test quality and deterministic scanner evidence.
5. Reject ineffective, incomplete, or evidence-poor fixes.
6. Record VERIFIED or REJECTED evidence and remaining risk.
7. Never approve a fix in the same role or work session.
