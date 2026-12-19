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

### ADR-005: Use an explicit vulnerability lifecycle

- Status: Accepted
- Decision: Findings use a deterministic state machine and independent closure
  verification.
- Consequences: Closure evidence is machine-testable and implementers cannot
  approve their own remediation.

### ADR-006: Keep scanner discovery separate from scanner execution

- Status: Accepted
- Decision: Scanner inventory metadata is deterministic; local execution checks
  only explicitly configured executables and reports unavailable tools.
- Consequences: Missing scanners cannot be mistaken for passing scans.
