# Copilot Configuration Strategy

## Supported baseline

- Repository instructions: `.github/copilot-instructions.md`
- Cross-agent instructions: `AGENTS.md`
- Workspace custom agents: `.github/agents/*.agent.md`
- Agent Skills: `.github/skills/<skill-name>/SKILL.md`
- Copilot hooks: `.github/hooks/*.json`
- Prompt files: not part of the new baseline; Local prompt files are deprecated

VS Code Copilot customizations apply only after the intended harness and session
target are selected. The VS Code CLI is not currently available for discovery
validation, and cloud hook configuration is not assumed to match local execution.

## Agent design

Use custom agents only for recurring role-specific workflows. Use skills for
task-specific portable capabilities. Keep project-wide rules in instructions.

The custom agent format uses YAML frontmatter with `name`, `description`, and
`tools`, followed by Markdown instructions. Tool names must match the selected
harness. Phase 1 templates use only the documented `read` and `search` tools
for read-only roles.

Modifying templates must explicitly list the minimum built-in aliases required
for the task. This repository's generic modifying template uses `read`,
`search`, `edit`, and `execute`; role-specific templates may further narrow
that set. Omitting `tools` is not an approved permission model because it can
make all available tools eligible.

## Hooks

Copilot hook support is in preview and differs across CLI, VS Code, and cloud
sessions. Repository hooks belong under `.github/hooks/*.json`. Configuration
must be executed and observed before being considered active.

## Subagents

Subagent delegation must have an explicit scope and stop condition. Security
remediation and verification must use separate agents. Delegation does not
replace deterministic validation or independent approval.

## Limitations

- No VS Code CLI or GitHub CLI is installed in the shell.
- No repository Copilot configuration could be executed in this discovery pass.
- Hook configuration is therefore documented but deferred to a tested
  implementation.
