# Tool Inventory

## Verified environment

| Tool | Status | Version or evidence |
| --- | --- | --- |
| macOS | Available | 26.6, arm64 |
| Git | Available | 2.50.1 |
| Python | Available | 3.9.6 |
| Node.js | Available | `/opt/homebrew/bin/node` |
| npm/npx | Available | `/opt/homebrew/bin/npm`, `/opt/homebrew/bin/npx` |
| Java | Available | `/usr/bin/java` |
| Ruby | Available | `/usr/bin/ruby` |
| Ollama | Available | `llama3.2:3b` |

## Verified unavailable

VS Code CLI, GitHub CLI, Docker, Podman, Semgrep, Gitleaks, Trivy,
OSV-Scanner, Bandit, SpotBugs, Checkov, ZAP, Maven, Gradle, Go, Cargo, Rust,
and uv were not found in this environment.

## Integration policy

Before integration, record version, licence, provenance, supported platforms,
installation method, and least-privilege usage. AI is not a release gate or
security control by itself.

## Phase 2 scanner assessment

| Scanner | Category | License | macOS arm64 assessment | Current status |
| --- | --- | --- | --- | --- |
| Semgrep OSS | SAST | LGPL-2.1 | Compatible; OSS binary/package possible | Unavailable |
| Gitleaks | Secret detection | MIT | Compatible native binary | Unavailable |
| Trivy | Filesystem/container | Apache-2.0 | Compatible native binary | Unavailable |
| OSV-Scanner | Dependency advisory | Apache-2.0 | Compatible native binary | Unavailable |
| Bandit | Python SAST | Apache-2.0 | Python package, Python 3.9 compatibility | Unavailable |
| SpotBugs | Java bytecode SAST | LGPL-2.1 | Java-based | Unavailable |
| OWASP Dependency-Check | Dependency SAST | Apache-2.0 | Java-based CLI | Unavailable |
| OWASP ZAP | DAST | Apache-2.0 | Native or Docker on macOS arm64 | Unavailable |

No paid service is required. Local validation reports all eight as `UNAVAILABLE`
because their executables were not found in `PATH`.
