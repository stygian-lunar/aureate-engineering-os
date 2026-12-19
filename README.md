# Aureate Engineering OS

Aureate Engineering OS is an independently maintained engineering governance,
security, quality, automation, and AI-agent platform for the separate Aureate
application repository.

This repository contains no Aureate application runtime or business logic.

## Phase status

Phase 1 establishes the repository structure, governance, architecture,
Copilot configuration strategy, and validation system. Phase 2 adds the first
functional Security Department configuration, lifecycle model, scanner
inventory, and isolated fixture evaluation.

## Repository layout

- `.github/agents/` - Copilot workspace custom agents
- `.github/skills/` - portable Agent Skills
- `.github/hooks/` - Copilot hook configuration
- `.github/workflows/` - GitHub reusable automation
- `agents/` - organizational agent definitions and templates
- `docs/` - architecture, runbooks, and knowledge documentation
- `governance/` - charters, permissions, and release policy
- `policies/` - enforceable engineering and security policies
- `tools/acise/` - scanner and finding orchestration
- `tests/` - unit, integration, end-to-end, and security fixtures
- `evaluations/` - agent and model evaluations
- `evidence/` - recorded validation and review evidence

## Local requirements

The initial implementation uses the Python standard library and Git. Optional
tools are documented in `TOOL_INVENTORY.md`. It is designed to run on Apple
Silicon macOS and compatible Linux CI workers.

## Validation

Run the repository structure validation:

```bash
python3 tools/validate_repository.py
```

Run tests:

```bash
python3 -m unittest discover -s tests -p 'test_*.py'
```
