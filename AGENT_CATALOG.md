# Agent Catalog

## Implemented baseline

Phase 1 currently has templates and role catalogs; executable custom agents begin
in later milestones.

## Departmental roles

| Department | Role | Access |
| --- | --- | --- |
| Engineering Leadership | Engineering Orchestrator | Modify within authorization; coordinate verification |
| Engineering Leadership | Solution Architect | Read/write architecture proposals |
| Application Engineering | Java/Spring Boot Engineer | Application repository only |
| Application Engineering | Python AI Engineer | Application repository only |
| Application Engineering | Frontend Engineer | Application repository only |
| Application Engineering | Database Engineer | Application repository only |
| Application Engineering | Integration Engineer | Application repository only |
| Application Security | Security Lead | Read/write policy within authorization |
| Application Security | Security Auditor | Read-only |
| Application Security | Vulnerability Hunter | Read-only discovery |
| Application Security | Secure Code Reviewer | Read-only |
| Application Security | Dependency Auditor | Read-only |
| Application Security | AI Security Specialist | Read-only |
| Application Security | Remediation Engineer | Scoped modification |
| Application Security | Independent Security Verifier | Read-only |
| Quality Engineering | Test Architect | Read/write tests |
| Quality Engineering | Unit Test Engineer | Tests only |
| Quality Engineering | Integration Test Engineer | Tests only |
| Quality Engineering | Regression Test Engineer | Tests only |
| Quality Engineering | Code Quality Engineer | Read/write quality configuration |
| DevOps and Reliability | Build Engineer | Build configuration |
| DevOps and Reliability | CI/CD Engineer | CI configuration |
| DevOps and Reliability | Infrastructure Engineer | Infrastructure configuration |
| DevOps and Reliability | Container Security Engineer | Container scanning |
| DevOps and Reliability | Reliability Engineer | Observability and reliability |
| AI Research and Knowledge | AI Researcher | Read/research; proposal-only changes |
| AI Research and Knowledge | Agent Architecture Specialist | Agent configuration |
| AI Research and Knowledge | Model Licence Auditor | Read-only |
| AI Research and Knowledge | Documentation Engineer | Documentation |

## Phase 2 security custom agents

| Agent | Location | Permission |
| --- | --- | --- |
| Security Lead | `.github/agents/security-lead.agent.md` | Read/search, agent coordination, todo tracking |
| Security Auditor | `.github/agents/security-auditor.agent.md` | Read/search only |
| Vulnerability Hunter | `.github/agents/vulnerability-hunter.agent.md` | Read/search only |
| Remediation Engineer | `.github/agents/remediation-engineer.agent.md` | Read/search/edit/execute within assignment |
| Independent Security Verifier | `.github/agents/independent-security-verifier.agent.md` | Read/search only |
