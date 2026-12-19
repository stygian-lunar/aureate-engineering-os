#!/usr/bin/env python3
"""Validate the Engineering OS Phase 1 repository structure."""

import json
from pathlib import Path


REQUIRED_DIRECTORIES = (
    ".github/agents",
    ".github/skills",
    ".github/hooks",
    ".github/workflows",
    "agents/templates",
    "docs/knowledge",
    "governance",
    "policies",
    "tools/acise",
    "tests/fixtures/security",
    "evaluations",
    "evidence",
)

REQUIRED_FILES = (
    "README.md",
    "GOVERNANCE.md",
    "SECURITY.md",
    "ARCHITECTURE.md",
    "IMPLEMENTATION_PLAN.md",
    "PROGRESS.md",
    "DECISIONS.md",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "TESTING.md",
    "DEPLOYMENT.md",
    "AGENT_CATALOG.md",
    "TOOL_INVENTORY.md",
    ".github/copilot-instructions.md",
    ".github/copilot-strategy.md",
    "AGENTS.md",
)

REQUIRED_TEMPLATE_FILES = (
    "agents/templates/read-only.agent.md.template",
    "agents/templates/modifying.agent.md.template",
    "agents/templates/SKILL.md.template",
)

REQUIRED_PHASE2_FILES = (
    ".github/agents/security-lead.agent.md",
    ".github/agents/security-auditor.agent.md",
    ".github/agents/vulnerability-hunter.agent.md",
    ".github/agents/remediation-engineer.agent.md",
    ".github/agents/independent-security-verifier.agent.md",
    ".github/skills/secure-code-review/SKILL.md",
    ".github/skills/vulnerability-discovery/SKILL.md",
    ".github/skills/vulnerability-triage/SKILL.md",
    ".github/skills/java-spring-security/SKILL.md",
    ".github/skills/python-security/SKILL.md",
    ".github/skills/api-security/SKILL.md",
    ".github/skills/dependency-vulnerability-analysis/SKILL.md",
    ".github/skills/security-remediation/SKILL.md",
    ".github/skills/independent-security-verification/SKILL.md",
    "tools/acise/scanner_inventory.json",
    "tools/acise/scanner_validation.py",
    "tools/acise/vulnerability_lifecycle.py",
    "tools/acise/evaluate_security_fixtures.py",
    "governance/approval-matrix.md",
    "governance/vulnerability-lifecycle.md",
)


def validate_frontmatter(path: Path, required_fields: tuple[str, ...]) -> list[str]:
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    if not text.startswith("---\n"):
        return [f"invalid frontmatter: {path.as_posix()}"]

    end = text.find("\n---\n", 4)
    if end == -1:
        return [f"invalid frontmatter: {path.as_posix()}"]

    frontmatter = text[4:end]
    missing = [field for field in required_fields if f"{field}:" not in frontmatter]
    if missing:
        return [
            f"missing frontmatter field(s) {', '.join(missing)}: {path.as_posix()}"
        ]
    return []


def validate(root: Path) -> list[str]:
    errors = []
    for relative in REQUIRED_DIRECTORIES:
        if not (root / relative).is_dir():
            errors.append("missing directory: " + relative)
    for relative in REQUIRED_FILES:
        if not (root / relative).is_file():
            errors.append("missing file: " + relative)
    for relative in REQUIRED_TEMPLATE_FILES:
        path = root / relative
        if not path.is_file():
            errors.append("missing file: " + relative)
    for relative in REQUIRED_PHASE2_FILES:
        path = root / relative
        if not path.is_file():
            errors.append("missing file: " + relative)

    read_only = root / "agents/templates/read-only.agent.md.template"
    errors.extend(validate_frontmatter(read_only, ("name", "description", "tools")))

    modifying = root / "agents/templates/modifying.agent.md.template"
    modifying_errors = validate_frontmatter(
        modifying, ("name", "description", "tools", "target")
    )
    errors.extend(modifying_errors)
    if modifying.is_file():
        text = modifying.read_text(encoding="utf-8")
        if "tools: ['read', 'search', 'edit', 'execute']" not in text:
            errors.append(
                "modifying agent template must explicitly list read, search, edit, and execute tools"
            )

    skill = root / "agents/templates/SKILL.md.template"
    errors.extend(validate_frontmatter(skill, ("name", "description")))
    if skill.is_file():
        text = skill.read_text(encoding="utf-8")
        if "argument-hint:" not in text:
            errors.append(
                "skill template must document the supported argument-hint field"
            )

    for path in sorted((root / ".github/agents").glob("*.agent.md")):
        errors.extend(validate_frontmatter(path, ("name", "description", "tools", "target")))

    for path in sorted((root / ".github/skills").glob("*/SKILL.md")):
        errors.extend(validate_frontmatter(path, ("name", "description")))
        text = path.read_text(encoding="utf-8")
        name_line = next(
            (line for line in text.splitlines() if line.startswith("name: ")),
            "",
        )
        if name_line:
            declared_name = name_line.split(":", 1)[1].strip()
            if declared_name != path.parent.name:
                errors.append(
                    "skill name does not match directory: {}".format(path.as_posix())
                )

    inventory_path = root / "tools/acise/scanner_inventory.json"
    if inventory_path.is_file():
        try:
            inventory = json.loads(inventory_path.read_text(encoding="utf-8"))
            if len(inventory.get("scanners", [])) != 8:
                errors.append("scanner inventory must contain exactly 8 named scanners")
        except json.JSONDecodeError as exc:
            errors.append("invalid scanner inventory JSON: {}".format(exc))
    return errors


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    errors = validate(root)
    if errors:
        print("Repository validation failed:")
        for error in errors:
            print("- " + error)
        return 1
    print("Repository validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
