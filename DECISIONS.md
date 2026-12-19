# Decisions

## 2026-12-19

### ADR-001: Keep application and Engineering OS repositories separate

- Status: Accepted
- Decision: No application runtime or business logic belongs in this repository.
- Consequences: Integration code must remain pinned and minimal.

### ADR-002: Use Python standard library for the initial tooling

- Status: Accepted
- Decision: Avoid third-party dependencies until validation or scanner needs
  justify a manifest.
- Consequences: Apple Silicon and Linux CI receive a small baseline dependency
  surface.

### ADR-003: Use native Copilot locations

- Status: Accepted
- Decision: Store workspace agents in `.github/agents/`, skills in
  `.github/skills/`, instructions in `.github/`, and hook candidates in
  `.github/hooks/`.
- Consequences: Shared configuration follows the documented Copilot locations
  rather than VS Code-only custom locations.

### ADR-004: Keep prompt files out of the Phase 1 baseline

- Status: Accepted
- Decision: Local prompt files are deprecated and not the primary Copilot
  workflow. Reusable workflows will be implemented as skills.
- Consequences: Prompt files are not added until a supported migration need
  exists.
