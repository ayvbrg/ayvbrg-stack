import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("catalog", Path(__file__).resolve().parents[1] / "check-catalog.py")
catalog = importlib.util.module_from_spec(spec)
spec.loader.exec_module(catalog)


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.scratch = tempfile.TemporaryDirectory()
        self.addCleanup(self.scratch.cleanup)
        self.root = Path(self.scratch.name)
        self.write("skills/demo/SKILL.md", "---\nname: demo\ndescription: Demonstrate a valid skill.\ndisable-model-invocation: true\n---\n\n# Demo\n")
        self.write("skills/demo/agents/openai.yaml", 'interface:\n  display_name: Demo\n  short_description: Demonstrate a valid catalog skill\n  default_prompt: Use $demo for this task.\npolicy:\n  allow_implicit_invocation: false\n')
        self.write("pstack-provenance.json", json.dumps({"skills": [{"name": "demo", "invocation": "explicit"}]}))
        self.write("REFERENCE.md", "## Skill catalog\n\n## Local utilities\n")
        self.assertEqual(catalog.check(self.root, write_index=True), [])

    def write(self, file, text):
        path = self.root / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def change(self, file, old, new):
        path = self.root / file
        path.write_text(path.read_text().replace(old, new))

    def assert_error(self, expected):
        self.assertTrue(any(expected in error for error in catalog.check(self.root)))

    def test_valid_catalog(self):
        self.assertEqual(catalog.check(self.root), [])

    def test_missing_dependency_and_anchor(self):
        path = self.root / "skills/demo/SKILL.md"
        path.write_text(path.read_text() + "\n[Missing](absent.md)\n[Heading](#absent)\n")
        self.assert_error("missing absent.md")
        self.assert_error("missing anchor #absent")

    def test_stale_sidecar(self):
        self.change("skills/demo/agents/openai.yaml", "allow_implicit_invocation: false", "allow_implicit_invocation: true")
        self.assert_error("invocation policies disagree")

    def test_duplicate_name(self):
        self.write("skills/other/SKILL.md", (self.root / "skills/demo/SKILL.md").read_text())
        self.assert_error("name must match directory")

    def test_stale_index_and_missing_heading(self):
        self.change("REFERENCE.md", "Demonstrate a valid skill.", "Stale description.")
        self.assert_error("catalog is stale")
        self.change("REFERENCE.md", "## Skill catalog", "## Removed")
        self.assert_error("missing catalog boundary headings")

    def test_wrong_model_runner(self):
        self.write("skills/ayvbrg-mode/references/delegates.md", "| feature | A | `gpt-6.1-sol` | medium | `claude-code` |\n")
        self.assert_error("requires runner codex")

    def test_agent_metadata_drift(self):
        self.write("agents/codex/demo.toml", 'name = "demo"\ndescription = "First description"\n')
        self.write("agents/claude-code/demo.md", '---\nname: demo\ndescription: Different description\n---\n')
        self.assert_error("agent name/description differs")


if __name__ == "__main__":
    unittest.main()
