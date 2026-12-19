# Aureate Engineering OS repository instructions

- This repository is independent from the Aureate application repository.
- Do not add application runtime, business logic, or production deployment code.
- Prefer the smallest testable change and preserve audit evidence.
- Use Python standard-library tools for cross-platform automation unless a
  stronger existing tool is justified.
- Never weaken tests or scanners to make a check pass.
- Security findings require independent verification before closure.
- Never modify governance or protected security policies without documented
  authorization.
- Never expose, log, or commit secrets or credentials.
- Record meaningful decisions, progress, known limitations, and verification
  evidence in the required project documents.
- Run the smallest relevant validation after each change.
