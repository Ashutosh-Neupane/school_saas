import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class TrevoScaffoldTests(unittest.TestCase):
	def test_trevo_architecture_app_scaffold_exists(self):
		required = [
			ROOT / "trevo_architecture" / "hooks.py",
			ROOT / "trevo_architecture" / "modules.txt",
			ROOT / "trevo_architecture" / "pyproject.toml",
			ROOT / "trevo_architecture" / "api.py",
			ROOT / "trevo_architecture" / "install.py",
		]
		for path in required:
			self.assertTrue(path.is_file(), f"Missing scaffold file: {path}")

	def test_architecture_doctypes_exist(self):
		doctype_dir = ROOT / "trevo_architecture" / "trevo_architecture" / "doctype"
		expected = {
			"trevo_app_domain",
			"trevo_source_surface",
			"trevo_extraction_mapping",
			"trevo_doctype_blueprint",
		}
		self.assertTrue(doctype_dir.is_dir())
		self.assertEqual(expected, {path.name for path in doctype_dir.iterdir() if path.is_dir()})

	def test_docker_override_exists(self):
		self.assertTrue((ROOT / "Dockerfile.trevo_architecture").is_file())
		self.assertTrue((ROOT / "docker-compose.trevo_architecture.yml").is_file())

	def test_manifest_and_inventory_targets_align(self):
		manifest = json.loads((ROOT / "trevo_architecture" / "manifest.json").read_text())
		self.assertEqual(manifest["source_app"], "denimnation_ecommerce")
		self.assertIn("nepali_date_bridge", manifest["shared_foundation"])

	def test_generated_inventory_files_exist(self):
		generated_dir = ROOT / "trevo_architecture" / "generated"
		expected = {
			"SOURCE_APP_DISSECTION.md",
			"denimnation_ecommerce_inventory.json",
			"nepal_compliance_reference_inventory.json",
			"trevo_owner_matrix.json",
		}
		self.assertTrue(generated_dir.is_dir())
		self.assertEqual(expected, {path.name for path in generated_dir.iterdir() if path.is_file()})


if __name__ == "__main__":
	unittest.main()
