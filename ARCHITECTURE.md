# Architecture

## Repository boundary

Engineering OS is a standalone maintenance and governance repository. It must
not contain Aureate application business logic or runtime code. The application
repository remains independently buildable and deployable.

## Major subsystems

```text
.github/                Copilot and GitHub automation configuration
agents/                 Agent roles and templates
governance/             Organizational and permission policy
policies/               Machine-readable policy inputs
tools/acise/            ACISE scanner orchestration and finding model
knowledge/              Curated technical and security knowledge
evaluations/            Agent, model, and workflow evaluations
tests/                  Unit, integration, E2E, and security fixtures
evidence/               Validation and review evidence
```

## Security architecture

ACISE separates scanner discovery, execution, normalization, policy evaluation,
and evidence recording. Each scanner is version-pinned and licence-reviewed.
Scanner output is normalized into findings rather than inferred by an LLM.

ACISE here is the **Aureate Continuous Integration Security Engine**. It is a
deterministic orchestration foundation, not a security conclusion produced by
an LLM.

## Agent architecture

Agents are role-specific Copilot custom agents or skills. Read-only agents use
only read/search tools. Modifying agents operate on explicit scoped inputs.
Security implementation and verification remain separate roles.

## Phase 2 security department

The Security Department contains a coordinating lead, read-only auditor,
read-only vulnerability hunter, scoped remediation engineer, and read-only
independent verifier. Skills provide review procedures but do not execute
scanner or remediation commands unless invoked with explicit authorization.

ACISE currently provides:

- Scanner inventory and local executable discovery.
- Finding and lifecycle data structures.
- Isolated deterministic security fixtures.
- A fixture evaluation workflow.

Scanner findings are normalized from deterministic tools. Agent analysis
supplements evidence and cannot replace it.
