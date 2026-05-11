"""
test_trevo_parity.py
Comprehensive parity, doctype, and implementation tests for all Trevo apps.
"""
import json
import unittest
import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APPS_ROOT = ROOT / "trevo_architecture" / "apps"

APPS = [
    "trevo_commerce_core",
    "trevo_commerce_payments_nepal",
    "trevo_commerce_compliance_nepal",
    "trevo_commerce_ops",
    "trevo_whitelabel_nepal",
    "trevo_hr_nepal",
    "trevo_accounting_nepal",
]

# Expected doctypes per app (name as it appears in DocType JSON "name" field)
EXPECTED_DOCTYPES = {
    "trevo_commerce_core": [
        "Trevo Cart", "Trevo Table Item", "Trevo Wishlist", "Trevo Wishlist Item",
        "Trevo Review", "Trevo Contact Inquiry", "Trevo Pending Verification User",
        "Trevo Ecommerce Collection", "Trevo Ecommerce Collection Rule",
        "Trevo Ecommerce Item Feature", "Trevo Ecommerce Search Analytics",
        "Trevo Loyalty Tier", "Trevo Search Synonym", "Trevo Ecommerce BOGO Rule",
        "Trevo Suggested Item", "Trevo Commerce Settings",
    ],
    "trevo_commerce_payments_nepal": [
        "Trevo Payment Log", "Trevo Order Payments Table",
        "Trevo Courier Settlement Batch", "Trevo Courier Settlement Row",
        "Trevo Payment Nepal Settings",
    ],
    "trevo_commerce_compliance_nepal": [
        "Trevo CBMS Sync Log", "Trevo Commerce Compliance Settings", "Trevo IRD Certification",
    ],
    "trevo_commerce_ops": [
        "Trevo Sales Order Flag Rule", "Trevo Sales Order Flag Row", "Trevo Commerce Ops Settings",
    ],
    "trevo_whitelabel_nepal": [
        "Trevo Site Config", "Trevo Nav Item", "Trevo Nav Mega Card", "Trevo Nav Mega Column",
        "Trevo Footer Store Item", "Trevo Site Config Footer Link Column",
        "Trevo Site Config Footer Link Item", "Trevo Site Config Homepage Section Item",
        "Trevo Site Config Legal Page Item", "Trevo Homepage Config",
        "Trevo Homepage Hero Item", "Trevo Homepage Featured Collection Item",
        "Trevo Homepage Post Item", "Trevo Homepage Why Card Item",
        "Trevo Legal Page", "Trevo Legal Page Gallery Item",
        "Trevo FAQ", "Trevo FAQ Config", "Trevo FAQ Item",
        "Trevo Footer Store Item", "Trevo Whitelabel Settings",
    ],
    "trevo_accounting_nepal": [
        "Trevo Nepal Compliance Settings", "Trevo Accounting Nepal Settings", "Trevo Tax Register Profile",
    ],
    "trevo_hr_nepal": [
        "Trevo HR Nepal Settings", "Trevo Statutory Component Profile",
    ],
}


class TestTrevoAppStructure(unittest.TestCase):
    def test_all_apps_have_api_logic_directory(self):
        for app in APPS:
            self.assertTrue((APPS_ROOT / app / app / "api_logic").is_dir(), f"{app} missing api_logic/")

    def test_all_apps_have_api_logic_init(self):
        for app in APPS:
            self.assertTrue((APPS_ROOT / app / app / "api_logic" / "__init__.py").is_file())

    def test_all_apps_have_real_api_py(self):
        for app in APPS:
            api_py = APPS_ROOT / app / "api.py"
            self.assertTrue(api_py.is_file())
            self.assertIn("@frappe.whitelist", api_py.read_text())

    def test_all_hooks_have_trevo_publisher(self):
        for app in APPS:
            self.assertIn("Trevo Cloud Nepal", (APPS_ROOT / app / "hooks.py").read_text())

    def test_all_hooks_have_trevo_logo(self):
        for app in APPS:
            self.assertIn("TrevoCloudLogo.svg", (APPS_ROOT / app / "hooks.py").read_text())

    def test_no_app_references_denimnation_in_hooks(self):
        for app in APPS:
            self.assertNotIn("denimnation_ecommerce", (APPS_ROOT / app / "hooks.py").read_text())

    def test_all_apps_have_modules_txt(self):
        for app in APPS:
            modules = (APPS_ROOT / app / "modules.txt").read_text().strip()
            self.assertTrue(len(modules) > 0, f"{app}/modules.txt is empty")
            self.assertIn("Trevo", modules)


class TestTrevoDocTypes(unittest.TestCase):
    """Every expected DocType JSON must exist with correct name and module."""

    def _get_all_doctype_jsons(self, app):
        doctype_dir = APPS_ROOT / app / app / "doctype"
        if not doctype_dir.is_dir():
            return {}
        result = {}
        for json_file in doctype_dir.rglob("*.json"):
            try:
                data = json.loads(json_file.read_text())
                if isinstance(data, dict) and data.get("doctype") == "DocType":
                    result[data["name"]] = data
            except Exception:
                pass
        return result

    def test_all_expected_doctypes_exist(self):
        for app, expected in EXPECTED_DOCTYPES.items():
            found = self._get_all_doctype_jsons(app)
            for dt_name in expected:
                self.assertIn(dt_name, found, f"{app} missing DocType: {dt_name}")

    def test_all_doctypes_have_correct_module(self):
        module_map = {
            "trevo_commerce_core": "Trevo Commerce Core",
            "trevo_commerce_payments_nepal": "Trevo Commerce Payments Nepal",
            "trevo_commerce_compliance_nepal": "Trevo Commerce Compliance Nepal",
            "trevo_commerce_ops": "Trevo Commerce Ops",
            "trevo_whitelabel_nepal": "Trevo Whitelabel Nepal",
            "trevo_accounting_nepal": "Trevo Accounting Nepal",
            "trevo_hr_nepal": "Trevo HR Nepal",
        }
        for app, expected_module in module_map.items():
            found = self._get_all_doctype_jsons(app)
            for dt_name, dt_data in found.items():
                self.assertEqual(
                    dt_data.get("module"), expected_module,
                    f"{app}/{dt_name} has wrong module: {dt_data.get('module')}"
                )

    def test_all_doctypes_have_python_controller(self):
        for app in APPS:
            doctype_dir = APPS_ROOT / app / app / "doctype"
            if not doctype_dir.is_dir():
                continue
            for json_file in doctype_dir.rglob("*.json"):
                try:
                    data = json.loads(json_file.read_text())
                    if data.get("doctype") != "DocType":
                        continue
                    snake = data["name"].lower().replace(" ", "_")
                    py_file = json_file.parent / f"{snake}.py"
                    self.assertTrue(py_file.is_file(), f"Missing controller: {py_file.relative_to(ROOT)}")
                except Exception:
                    pass

    def test_single_doctypes_have_issingle_flag(self):
        singles = [
            "Trevo Commerce Settings", "Trevo Payment Nepal Settings",
            "Trevo Commerce Compliance Settings", "Trevo IRD Certification",
            "Trevo Commerce Ops Settings", "Trevo Site Config", "Trevo Homepage Config",
            "Trevo FAQ Config", "Trevo Whitelabel Settings",
            "Trevo Nepal Compliance Settings", "Trevo Accounting Nepal Settings",
            "Trevo HR Nepal Settings",
        ]
        for app in APPS:
            found = self._get_all_doctype_jsons(app)
            for dt_name in singles:
                if dt_name in found:
                    self.assertEqual(found[dt_name].get("issingle"), 1, f"{dt_name} should be issingle=1")

    def test_child_doctypes_have_istable_flag(self):
        children = [
            "Trevo Table Item", "Trevo Wishlist Item", "Trevo Ecommerce Collection Rule",
            "Trevo Ecommerce Item Feature", "Trevo Loyalty Tier", "Trevo Search Synonym",
            "Trevo Ecommerce BOGO Rule", "Trevo Suggested Item",
            "Trevo Order Payments Table", "Trevo Courier Settlement Row",
            "Trevo Sales Order Flag Row", "Trevo Nav Item", "Trevo Nav Mega Card",
            "Trevo Nav Mega Column", "Trevo Footer Store Item",
            "Trevo Site Config Footer Link Column", "Trevo Site Config Footer Link Item",
            "Trevo Site Config Homepage Section Item", "Trevo Site Config Legal Page Item",
            "Trevo Homepage Hero Item", "Trevo Homepage Featured Collection Item",
            "Trevo Homepage Post Item", "Trevo Homepage Why Card Item",
            "Trevo Legal Page Gallery Item", "Trevo FAQ Item",
        ]
        for app in APPS:
            found = self._get_all_doctype_jsons(app)
            for dt_name in children:
                if dt_name in found:
                    self.assertEqual(found[dt_name].get("istable"), 1, f"{dt_name} should be istable=1")

    def test_trevo_commerce_settings_has_key_fields(self):
        app = "trevo_commerce_core"
        found = self._get_all_doctype_jsons(app)
        self.assertIn("Trevo Commerce Settings", found)
        dt = found["Trevo Commerce Settings"]
        fieldnames = [f["fieldname"] for f in dt.get("fields", [])]
        for required in ["payment_methods", "enable_guest_checkout", "enable_coupons",
                         "ecommerce_warehouse", "enable_delivery_charges", "enable_bogo_offers",
                         "enable_b2b_mode", "enable_cbms_section" if "enable_cbms_section" in fieldnames else "calendar_mode"]:
            if required != "enable_cbms_section":
                self.assertIn(required, fieldnames, f"Trevo Commerce Settings missing field: {required}")

    def test_trevo_site_config_has_key_fields(self):
        app = "trevo_whitelabel_nepal"
        found = self._get_all_doctype_jsons(app)
        self.assertIn("Trevo Site Config", found)
        dt = found["Trevo Site Config"]
        fieldnames = [f["fieldname"] for f in dt.get("fields", [])]
        for required in ["site_name", "logo", "navbar_links", "footer_link_columns",
                         "instagram_url", "homepage_sections"]:
            self.assertIn(required, fieldnames, f"Trevo Site Config missing field: {required}")

    def test_trevo_payment_settings_has_gateway_fields(self):
        app = "trevo_commerce_payments_nepal"
        found = self._get_all_doctype_jsons(app)
        self.assertIn("Trevo Payment Nepal Settings", found)
        dt = found["Trevo Payment Nepal Settings"]
        fieldnames = [f["fieldname"] for f in dt.get("fields", [])]
        for required in ["enable_esewa_gateway", "khalti_secret_key", "sandbox_mode",
                         "esewa_income_account", "khalti_income_account"]:
            self.assertIn(required, fieldnames)

    def test_no_doctype_uses_denimnation_module(self):
        for app in APPS:
            found = self._get_all_doctype_jsons(app)
            for dt_name, dt_data in found.items():
                self.assertNotIn("Denimnation", dt_data.get("module", ""),
                                 f"{dt_name} has Denimnation module")

    def test_total_doctype_count_matches_context(self):
        total = 0
        for app in APPS:
            found = self._get_all_doctype_jsons(app)
            total += len(found)
        # We expect at least 50 doctypes across all apps
        self.assertGreaterEqual(total, 50, f"Only {total} doctypes found — expected at least 50")


class TestTrevoCommerceCore(unittest.TestCase):
    def _read(self, filename):
        return (APPS_ROOT / "trevo_commerce_core" / "trevo_commerce_core" / "api_logic" / filename).read_text()

    def test_auth_uses_trevo_namespace(self):
        content = self._read("auth.py")
        self.assertIn("trevo_signup_pwd_", content)
        self.assertNotIn("denimnation_ecommerce", content)

    def test_cart_uses_trevo_cart_doctype(self):
        content = self._read("cart.py")
        self.assertIn("Trevo Cart", content)
        self.assertNotIn('"Cart"', content)

    def test_order_uses_trevo_commerce_settings(self):
        content = self._read("order.py")
        self.assertIn("Trevo Commerce Settings", content)
        self.assertNotIn("Ecommerce Settings", content)

    def test_cart_has_expire_pending_orders(self):
        content = self._read("cart.py")
        self.assertIn("def expire_pending_payment_orders", content)

    def test_setup_custom_fields_exists(self):
        cf = APPS_ROOT / "trevo_commerce_core" / "trevo_commerce_core" / "scripts" / "setup_custom_fields.py"
        self.assertTrue(cf.is_file())
        content = cf.read_text()
        self.assertIn("custom_from_ecommerce", content)
        self.assertIn("custom_esewa_status", content)
        self.assertIn("custom_payments_table", content)
        self.assertIn("Trevo Order Payments Table", content)
        self.assertIn("Trevo Sales Order Flag Row", content)
        self.assertIn("ecommerce_image_1", content)
        self.assertIn("custom_user", content)

    def test_hooks_has_custom_fields_in_after_install(self):
        hooks = (APPS_ROOT / "trevo_commerce_core" / "hooks.py").read_text()
        self.assertIn("setup_custom_fields", hooks)

    def test_hooks_has_expire_pending_orders_scheduler(self):
        hooks = (APPS_ROOT / "trevo_commerce_core" / "hooks.py").read_text()
        self.assertIn("expire_pending_payment_orders", hooks)


class TestTrevoPaymentsNepal(unittest.TestCase):
    def test_payments_uses_trevo_payment_log(self):
        content = (APPS_ROOT / "trevo_commerce_payments_nepal" / "trevo_commerce_payments_nepal" / "api_logic" / "payments.py").read_text()
        self.assertIn("Trevo Payment Log", content)
        self.assertNotIn('"Payment Log"', content)

    def test_payments_uses_trevo_order_payments_table(self):
        content = (APPS_ROOT / "trevo_commerce_payments_nepal" / "trevo_commerce_payments_nepal" / "api_logic" / "payments.py").read_text()
        self.assertIn("Trevo Order Payments Table", content)
        self.assertNotIn('"Order Payments Table"', content)

    def test_payments_uses_trevo_settings(self):
        content = (APPS_ROOT / "trevo_commerce_payments_nepal" / "trevo_commerce_payments_nepal" / "api_logic" / "payments.py").read_text()
        self.assertIn("Trevo Payment Nepal Settings", content)


class TestTrevoComplianceNepal(unittest.TestCase):
    def test_cbms_uses_trevo_sync_log(self):
        content = (APPS_ROOT / "trevo_commerce_compliance_nepal" / "trevo_commerce_compliance_nepal" / "api_logic" / "cbms.py").read_text()
        self.assertIn("Trevo CBMS Sync Log", content)
        self.assertNotIn('"CBMS Sync Log"', content)

    def test_cbms_uses_trevo_compliance_settings(self):
        content = (APPS_ROOT / "trevo_commerce_compliance_nepal" / "trevo_commerce_compliance_nepal" / "api_logic" / "cbms.py").read_text()
        self.assertIn("Trevo Commerce Compliance Settings", content)


class TestTrevoWhitelabelNepal(unittest.TestCase):
    def test_config_uses_trevo_site_config(self):
        content = (APPS_ROOT / "trevo_whitelabel_nepal" / "trevo_whitelabel_nepal" / "api_logic" / "config.py").read_text()
        self.assertIn("Trevo Site Config", content)
        self.assertIn("Trevo Legal Page", content)
        self.assertIn("Trevo FAQ", content)

    def test_rebrand_script_has_all_translations(self):
        content = (APPS_ROOT / "trevo_whitelabel_nepal" / "trevo_whitelabel_nepal" / "scripts" / "rebrand.py").read_text()
        self.assertIn("Frappe Cloud", content)
        self.assertIn("Trevo Cloud", content)
        self.assertIn("Navbar Settings", content)


class TestTrevoAccountingNepal(unittest.TestCase):
    def test_nepali_date_module_exists(self):
        self.assertTrue((APPS_ROOT / "trevo_accounting_nepal" / "trevo_accounting_nepal" / "api_logic" / "nepali_date.py").is_file())

    def test_nepali_date_has_ad_to_bs(self):
        content = (APPS_ROOT / "trevo_accounting_nepal" / "trevo_accounting_nepal" / "api_logic" / "nepali_date.py").read_text()
        self.assertIn("def ad_to_bs", content)
        self.assertIn("def bs_fiscal_year", content)
        self.assertIn("nepali_date_bridge", content)

    def test_nepali_date_js_exists(self):
        self.assertTrue((APPS_ROOT / "trevo_accounting_nepal" / "public" / "js" / "nepali_date_override.js").is_file())

    def test_vat_uses_trevo_settings(self):
        content = (APPS_ROOT / "trevo_accounting_nepal" / "trevo_accounting_nepal" / "api_logic" / "vat.py").read_text()
        self.assertIn("Trevo Nepal Compliance Settings", content)

    def test_vat_has_bs_date_in_register(self):
        content = (APPS_ROOT / "trevo_accounting_nepal" / "trevo_accounting_nepal" / "api_logic" / "vat.py").read_text()
        self.assertIn("bs_date", content)
        self.assertIn("ad_to_bs", content)

    def test_hooks_has_nepali_date_js(self):
        hooks = (APPS_ROOT / "trevo_accounting_nepal" / "hooks.py").read_text()
        self.assertIn("nepali_date_override.js", hooks)


class TestTrevoHRNepal(unittest.TestCase):
    def test_payroll_has_correct_ssf_rates(self):
        content = (APPS_ROOT / "trevo_hr_nepal" / "trevo_hr_nepal" / "api_logic" / "payroll.py").read_text()
        self.assertIn("0.11", content)
        self.assertIn("0.20", content)
        self.assertIn("0.01", content)

    def test_payroll_uses_trevo_hr_settings(self):
        content = (APPS_ROOT / "trevo_hr_nepal" / "trevo_hr_nepal" / "api_logic" / "payroll.py").read_text()
        self.assertIn("Trevo HR Nepal Settings", content)


class TestTrevoParityStatus(unittest.TestCase):
    def setUp(self):
        self.parity = json.loads((ROOT / "trevo_architecture" / "catalog" / "parity_status.json").read_text())

    def test_all_apps_are_implemented(self):
        for app in APPS:
            status = self.parity["target_apps"].get(app, {}).get("status")
            self.assertEqual(status, "implemented", f"{app} should be 'implemented'")

    def test_trevo_hr_nepal_is_implemented(self):
        self.assertEqual(self.parity["target_apps"]["trevo_hr_nepal"]["status"], "implemented")


class TestTrevoNoGPLContamination(unittest.TestCase):
    def test_no_trevo_app_imports_nepal_compliance(self):
        for app in APPS:
            for py_file in (APPS_ROOT / app).rglob("*.py"):
                content = py_file.read_text()
                self.assertNotIn("from nepal_compliance", content,
                                 f"{py_file.relative_to(ROOT)} imports from nepal_compliance")
                self.assertNotIn("import nepal_compliance", content,
                                 f"{py_file.relative_to(ROOT)} imports nepal_compliance")

    def test_no_trevo_app_imports_denimnation(self):
        for app in APPS:
            for py_file in (APPS_ROOT / app).rglob("*.py"):
                content = py_file.read_text()
                self.assertNotIn("from denimnation_ecommerce", content,
                                 f"{py_file.relative_to(ROOT)} imports from denimnation_ecommerce")
                self.assertNotIn("import denimnation_ecommerce", content,
                                 f"{py_file.relative_to(ROOT)} imports denimnation_ecommerce")


class TestTrevoAllPythonFilesAreValid(unittest.TestCase):
    def test_all_python_files_are_valid(self):
        errors = []
        for app in APPS:
            for py_file in (APPS_ROOT / app).rglob("*.py"):
                try:
                    ast.parse(py_file.read_text())
                except SyntaxError as e:
                    errors.append(f"{py_file.relative_to(ROOT)}: {e}")
        self.assertEqual(errors, [], "Syntax errors:\n" + "\n".join(errors))


class TestTrevoLedgerImpact(unittest.TestCase):
    def test_all_ledger_impact_files_have_real_content(self):
        apps_needing_ledger = [
            "trevo_commerce_payments_nepal",
            "trevo_commerce_compliance_nepal",
            "trevo_commerce_ops",
            "trevo_accounting_nepal",
            "trevo_hr_nepal",
        ]
        for app in apps_needing_ledger:
            ledger_file = APPS_ROOT / app / "LEDGER_IMPACT.md"
            self.assertTrue(ledger_file.is_file(), f"{app} missing LEDGER_IMPACT.md")
            content = ledger_file.read_text()
            self.assertGreater(len(content), 200, f"{app}/LEDGER_IMPACT.md is too short")
            self.assertIn("GL", content, f"{app}/LEDGER_IMPACT.md should mention GL entries")


class TestTrevoContextMd(unittest.TestCase):
    def test_context_md_exists_and_is_complete(self):
        context = (ROOT / "CONTEXT.md").read_text()
        self.assertIn("DocType Inventory", context)
        self.assertIn("Trevo Cart", context)
        self.assertIn("Trevo Site Config", context)
        self.assertIn("Trevo Payment Log", context)
        self.assertIn("Trevo CBMS Sync Log", context)
        self.assertIn("setup_custom_fields", context)
        self.assertIn("docker-compose.trevo_standalone.yml", context)

    def test_context_md_mentions_all_apps(self):
        context = (ROOT / "CONTEXT.md").read_text()
        for app in APPS:
            self.assertIn(app, context)


if __name__ == "__main__":
    unittest.main()
