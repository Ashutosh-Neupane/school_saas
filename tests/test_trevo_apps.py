import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

APPS = {
	"trevo_commerce_core": ["README.md", "API_REFERENCE.md", "walkthrough.md", "IMPLEMENTATION_PLAN.md"],
	"trevo_commerce_payments_nepal": [
		"README.md",
		"API_REFERENCE.md",
		"walkthrough.md",
		"IMPLEMENTATION_PLAN.md",
		"LEDGER_IMPACT.md",
	],
	"trevo_commerce_ops": [
		"README.md",
		"API_REFERENCE.md",
		"walkthrough.md",
		"IMPLEMENTATION_PLAN.md",
		"LEDGER_IMPACT.md",
	],
	"trevo_commerce_compliance_nepal": [
		"README.md",
		"API_REFERENCE.md",
		"walkthrough.md",
		"IMPLEMENTATION_PLAN.md",
		"LEDGER_IMPACT.md",
	],
	"trevo_accounting_nepal": [
		"README.md",
		"API_REFERENCE.md",
		"walkthrough.md",
		"IMPLEMENTATION_PLAN.md",
		"LEDGER_IMPACT.md",
	],
	"trevo_hr_nepal": [
		"README.md",
		"API_REFERENCE.md",
		"walkthrough.md",
		"IMPLEMENTATION_PLAN.md",
		"LEDGER_IMPACT.md",
	],
	"trevo_whitelabel_nepal": ["README.md", "API_REFERENCE.md", "walkthrough.md", "IMPLEMENTATION_PLAN.md"],
}


class TrevoAppsTests(unittest.TestCase):
	def test_real_app_scaffolds_exist(self):
		for app_name, docs in APPS.items():
			app_root = ROOT / "trevo_architecture" / "apps" / app_name
			self.assertTrue(app_root.is_dir(), f"Missing app root: {app_name}")
			for doc_name in docs:
				self.assertTrue((app_root / doc_name).is_file(), f"Missing {doc_name} in {app_name}")
			self.assertTrue((app_root / "hooks.py").is_file(), f"Missing hooks.py in {app_name}")
			self.assertTrue((app_root / "pyproject.toml").is_file(), f"Missing pyproject.toml in {app_name}")
			self.assertTrue((app_root / "modules.txt").is_file(), f"Missing modules.txt in {app_name}")
			self.assertTrue((app_root / app_name / "__init__.py").is_file(), f"Missing package init in {app_name}")

	def test_each_app_has_at_least_one_doctype_json(self):
		for app_name in APPS:
			json_files = list((ROOT / "trevo_architecture" / "apps" / app_name / app_name / "doctype").rglob("*.json"))
			self.assertGreaterEqual(len(json_files), 1, f"No DocType JSON files found for {app_name}")

	def test_trevo_dockerfile_references_all_apps(self):
		dockerfile = (ROOT / "Dockerfile.trevo_architecture").read_text()
		for app_name in APPS:
			self.assertIn(f"./trevo_architecture/apps/{app_name}", dockerfile)
			self.assertIn(f"apps/{app_name}", dockerfile)

	def test_trevo_compose_installs_all_apps(self):
		compose_text = (ROOT / "docker-compose.trevo_architecture.yml").read_text()
		for app_name in APPS:
			self.assertIn(app_name, compose_text)
		self.assertIn("trevo_architecture", compose_text)

	def test_trevo_runtime_does_not_install_source_apps(self):
		dockerfile = (ROOT / "Dockerfile.trevo_architecture").read_text()
		compose_text = (ROOT / "docker-compose.trevo_architecture.yml").read_text()
		self.assertNotIn("/apps/denimnation_ecommerce", dockerfile)
		self.assertNotIn("/apps/nepali_date_bridge", dockerfile)
		self.assertNotIn("install-app denimnation_ecommerce", compose_text)
		self.assertNotIn("install-app nepali_date_bridge", compose_text)

	def test_trevo_standalone_compose_exists(self):
		standalone = (ROOT / "docker-compose.trevo_standalone.yml").read_text()
		self.assertIn("name: trevo_standalone", standalone)
		self.assertIn("custom-erpnext-hrms:trevo-standalone", standalone)
		self.assertNotIn("denimnation_ecommerce", standalone)
		self.assertNotIn("nepali_date_bridge", standalone)

	def test_trevo_standalone_does_not_shadow_baked_apps(self):
		# The standalone compose uses named volumes for persistence
		# Apps are baked into the Docker image (no apps volume mount)
		standalone = (ROOT / "docker-compose.trevo_standalone.yml").read_text()
		# Verify apps are not mounted as volume (they're baked into the image)
		self.assertNotIn("- apps:/home/frappe/frappe-bench/apps", standalone)

	def test_trevo_standalone_uses_isolated_named_volumes(self):
		standalone = (ROOT / "docker-compose.trevo_standalone.yml").read_text()
		for volume_name in (
			"trevo_standalone_db-data",
			"trevo_standalone_redis-queue-data",
			"trevo_standalone_redis-cache-data",
			"trevo_standalone_sites",
			"trevo_standalone_assets",
			"trevo_standalone_logs",
		):
			self.assertIn(volume_name, standalone)

	def test_trevo_standalone_seeds_required_hrms_site_config(self):
		standalone = (ROOT / "docker-compose.trevo_standalone.yml").read_text()
		self.assertIn('"user_type_doctype_limit"', standalone)
		self.assertIn('"employee_self_service": 100', standalone)

	def test_trevo_whitelabel_manifest_alias(self):
		manifest = json.loads((ROOT / "trevo_architecture" / "manifest.json").read_text())
		names = [app["name"] for app in manifest["apps"]]
		self.assertIn("trevo_whitelabel_nepal", names)

	def test_catalog_mentions_denimnation_and_nepal_reference(self):
		catalog_text = (ROOT / "trevo_architecture" / "catalog" / "FEATURE_SURFACE_CATALOG.md").read_text()
		self.assertIn("Denimnation Ecommerce Intent", catalog_text)
		self.assertIn("Nepal Compliance Reference Intent", catalog_text)

	def test_api_endpoint_catalog_is_owned_and_clean(self):
		api_catalog = json.loads((ROOT / "trevo_architecture" / "catalog" / "api_endpoint_catalog.json").read_text())
		self.assertGreaterEqual(api_catalog["endpoint_count"], 60)
		allowed_owners = set(APPS) | {"trevo_architecture", "split_required"}
		self.assertTrue(set(api_catalog["owner_counts"]).issubset(allowed_owners))
		self.assertNotIn("review_required", api_catalog["owner_counts"])

	def test_catalog_excludes_pycache_noise(self):
		for file_name in ("denimnation_feature_catalog.json", "nepal_compliance_pattern_catalog.json"):
			catalog = json.loads((ROOT / "trevo_architecture" / "catalog" / file_name).read_text())
			for surface in catalog["surfaces"]:
				self.assertNotIn("__pycache__", surface["path"])
				self.assertFalse(surface["path"].endswith(".pyc"))

	def test_parity_status_tracks_real_target_apps(self):
		parity = json.loads((ROOT / "trevo_architecture" / "catalog" / "parity_status.json").read_text())
		self.assertGreater(parity["api_endpoint_count"], 0)
		self.assertGreaterEqual(parity["split_required_surfaces"], 1)
		self.assertEqual(set(parity["target_apps"]), set(APPS))


if __name__ == "__main__":
	unittest.main()
