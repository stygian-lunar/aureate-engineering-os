# Approval Matrix

| Action | Autonomous authorization | Human approval required |
| --- | --- | --- |
| Routine source or test changes | Allowed in an isolated branch/workspace | Protected branch or release publication |
| Security fix | Allowed after finding assignment; max two attempts | Policy risk, destructive or privileged action |
| Destructive commands | Not allowed | Named human owner and rollback/evidence |
| Secrets and credentials | Never read, log, or expose | Authorized credential owner only |
| Database migrations | Not allowed autonomously | Security, data, and operations approvers |
| Branch protection | Not allowed | Repository administrator |
| Security policy modification | Not allowed | Named governance approver |
| Production deployment | Not allowed | Explicit release approver and rollback owner |
| Accepted risk | Not allowed autonomously | Named approver, scope, expiry, and compensating controls |
| External or public scanning | Not allowed | Written target authorization and scope |

Human approvals must be recorded with approver, scope, timestamp, expiry where
applicable, and decision evidence.
