import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "trevo_architecture" / "manifest.json"


class TrevoArchitectureTests(unittest.TestCase):
	def setUp(self):
		self.manifest = json.loads(MANIFEST_PATH.read_text())

	def test_manifest_has_all_target_apps(self):
		names = [app["name"] for app in self.manifest["apps"]]
		self.assertEqual(
			names,
			[
				"trevo_commerce_core",
				"trevo_commerce_payments_nepal",
				"trevo_commerce_compliance_nepal",
				"trevo_commerce_ops",
				"trevo_whitelabel_nepal",
				"trevo_hr_nepal",
				"trevo_accounting_nepal",
			],
		)

	def test_every_app_folder_contains_declared_docs(self):
		for app in self.manifest["apps"]:
			app_dir = ROOT / "trevo_architecture" / "apps" / app["name"]
			self.assertTrue(app_dir.is_dir(), f"Missing app directory: {app_dir}")
			for doc_name in app["docs"]:
				self.assertTrue((app_dir / doc_name).is_file(), f"Missing doc {doc_name} in {app['name']}")

	def test_ledger_impact_files_match_requirement(self):
		for app in self.manifest["apps"]:
			app_dir = ROOT / "trevo_architecture" / "apps" / app["name"]
			ledger_file = app_dir / "LEDGER_IMPACT.md"
			if app["requires_ledger_impact"]:
				self.assertTrue(ledger_file.is_file(), f"{app['name']} requires LEDGER_IMPACT.md")
			else:
				self.assertFalse(
					ledger_file.exists(),
					f"{app['name']} should not have LEDGER_IMPACT.md while requirement is false",
				)

	def test_settings_split_defined_for_active_commerce_apps(self):
		settings_split = self.manifest["settings_split"]
		for app_name in (
			"trevo_commerce_core",
			"trevo_commerce_payments_nepal",
			"trevo_commerce_compliance_nepal",
			"trevo_commerce_ops",
			"trevo_whitelabel_nepal",
		):
			self.assertIn(app_name, settings_split)
			self.assertGreater(len(settings_split[app_name]), 0)


if __name__ == "__main__":
	unittest.main()
