import tempfile
import unittest
from pathlib import Path

from tools.validate_repository import validate


class RepositoryValidationTests(unittest.TestCase):
    def test_empty_temporary_repository_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            errors = validate(Path(directory))
        self.assertTrue(errors)

    def test_current_repository_validation_passes(self):
        root = Path(__file__).resolve().parent.parent
        self.assertEqual(validate(root), [])

    def test_modifying_template_must_be_explicitly_scoped(self):
        root = Path(__file__).resolve().parent.parent
        template = root / "agents/templates/modifying.agent.md.template"
        text = template.read_text(encoding="utf-8")
        self.assertIn("tools: ['read', 'search', 'edit', 'execute']", text)
        self.assertIn("target: github-copilot", text)

    def test_missing_template_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for relative in (
                "agents/templates",
                ".github/agents",
                ".github/skills",
                ".github/hooks",
                ".github/workflows",
            ):
                (root / relative).mkdir(parents=True, exist_ok=True)
            (root / "agents/templates/read-only.agent.md.template").write_text(
                "---\nname: test\ndescription: test\ntools: ['read', 'search']\n---\n",
                encoding="utf-8",
            )
            (root / "agents/templates/SKILL.md.template").write_text(
                "---\nname: test\ndescription: test\nargument-hint: '[target]'\n---\n",
                encoding="utf-8",
            )
            errors = validate(root)
        self.assertTrue(
            any("missing file: agents/templates/modifying.agent.md.template" in error
                for error in errors)
        )


if __name__ == "__main__":
    unittest.main()
