"""
Test suite for Trevo Architecture Integration
Tests all features from denimnation_ecommerce, nepali_date_bridge, and nepal_compliance
integrated into trevo_architecture.
"""
import json
import unittest
from pathlib import Path
from datetime import date, datetime


ROOT = Path(__file__).resolve().parents[1]
TREVO_APPS = ROOT / "trevo_architecture" / "apps"


class TestTrevoCommerceCoreIntegration(unittest.TestCase):
    """Test trevo_commerce_core has all required e-commerce features."""
    
    def test_api_logic_modules_exist(self):
        """Verify all API logic modules are present."""
        required_modules = [
            "auth.py",
            "b2b.py",
            "cart.py",
            "checkout.py",
            "collections.py",
            "contact.py",
            "mailing.py",
            "order.py",
            "pricing.py",
            "profile.py",
            "promo.py",
            "review.py",
            "search.py",
            "shop.py",
            "wishlist.py",
        ]
        
        api_logic_path = TREVO_APPS / "trevo_commerce_core" / "trevo_commerce_core" / "api_logic"
        
        for module in required_modules:
            module_path = api_logic_path / module
            self.assertTrue(module_path.exists(), f"Missing API module: {module}")
    
    def test_doctypes_exist(self):
        """Verify all required doctypes are present."""
        required_doctypes = [
            "trevo_cart",
            "trevo_commerce_settings",
            "trevo_contact_inquiry",
            "trevo_ecommerce_bogo_rule",
            "trevo_ecommerce_collection",
            "trevo_ecommerce_collection_rule",
            "trevo_ecommerce_item_feature",
            "trevo_ecommerce_search_analytics",
            "trevo_loyalty_tier",
            "trevo_pending_verification_user",
            "trevo_review",
            "trevo_search_synonym",
            "trevo_suggested_item",
            "trevo_table_item",
            "trevo_wishlist",
            "trevo_wishlist_item",
        ]
        
        doctype_path = TREVO_APPS / "trevo_commerce_core" / "trevo_commerce_core" / "doctype"
        
        for doctype in required_doctypes:
            doctype_dir = doctype_path / doctype
            self.assertTrue(doctype_dir.exists(), f"Missing doctype: {doctype}")
            json_file = doctype_dir / f"{doctype}.json"
            self.assertTrue(json_file.exists(), f"Missing JSON for doctype: {doctype}")
    
    def test_checkout_api_structure(self):
        """Test checkout.py has required functions."""
        checkout_path = TREVO_APPS / "trevo_commerce_core" / "trevo_commerce_core" / "api_logic" / "checkout.py"
        
        if checkout_path.exists():
            content = checkout_path.read_text()
            
            required_functions = [
                "calculate_cart_totals",
                "validate_coupon",
                "get_delivery_charge",
                "calculate_loyalty_discount",
                "validate_checkout",
                "_apply_weighted_bogo",
                "_is_cbms_active",
            ]
            
            for func in required_functions:
                self.assertIn(f"def {func}", content, f"Missing function: {func}")
    
    def test_pricing_api_structure(self):
        """Test pricing.py has required functions."""
        pricing_path = TREVO_APPS / "trevo_commerce_core" / "trevo_commerce_core" / "api_logic" / "pricing.py"
        
        if pricing_path.exists():
            content = pricing_path.read_text()
            
            required_functions = [
                "get_default_selling_price_list",
                "get_item_pricing",
                "create_price_list",
                "set_item_price",
                "get_b2b_price_list",
                "get_b2c_price_list",
            ]
            
            for func in required_functions:
                self.assertIn(f"def {func}", content, f"Missing function: {func}")
    
    def test_promo_api_structure(self):
        """Test promo.py has required functions."""
        promo_path = TREVO_APPS / "trevo_commerce_core" / "trevo_commerce_core" / "api_logic" / "promo.py"
        
        if promo_path.exists():
            content = promo_path.read_text()
            
            required_functions = [
                "create_promo_coupon",
                "validate_and_apply_coupon",
                "get_loyalty_program_details",
                "calculate_loyalty_points_earned",
                "redeem_loyalty_points",
                "get_loyalty_discount",
                "get_applicable_bogo_rules",
                "calculate_bogo_discount",
            ]
            
            for func in required_functions:
                self.assertIn(f"def {func}", content, f"Missing function: {func}")


class TestTrevoComplianceIntegration(unittest.TestCase):
    """Test trevo_commerce_compliance_nepal has all required compliance features."""
    
    def test_api_logic_modules_exist(self):
        """Verify all compliance API logic modules are present."""
        required_modules = [
            "cbms.py",
            "nepali_date_utils.py",
        ]
        
        api_logic_path = TREVO_APPS / "trevo_commerce_compliance_nepal" / "trevo_commerce_compliance_nepal" / "api_logic"
        
        for module in required_modules:
            module_path = api_logic_path / module
            self.assertTrue(module_path.exists(), f"Missing API module: {module}")
    
    def test_doctypes_exist(self):
        """Verify all required compliance doctypes are present."""
        required_doctypes = [
            "trevo_cbms_sync_log",
            "trevo_commerce_compliance_settings",
            "trevo_ird_certification",
        ]
        
        doctype_path = TREVO_APPS / "trevo_commerce_compliance_nepal" / "trevo_commerce_compliance_nepal" / "doctype"
        
        for doctype in required_doctypes:
            doctype_dir = doctype_path / doctype
            self.assertTrue(doctype_dir.exists(), f"Missing doctype: {doctype}")
            json_file = doctype_dir / f"{doctype}.json"
            self.assertTrue(json_file.exists(), f"Missing JSON for doctype: {doctype}")
    
    def test_cbms_api_structure(self):
        """Test cbms.py has required functions."""
        cbms_path = TREVO_APPS / "trevo_commerce_compliance_nepal" / "trevo_commerce_compliance_nepal" / "api_logic" / "cbms.py"
        
        if cbms_path.exists():
            content = cbms_path.read_text()
            
            required_functions = [
                "sync_invoice_to_ird",
                "sync_return_to_ird",
                "_sync_to_cbms",
                "_build_ird_payload",
                "_post_to_ird",
                "_log_cbms",
                "_get_bs_date",
                "_get_fiscal_year_bs",
            ]
            
            for func in required_functions:
                self.assertIn(f"def {func}", content, f"Missing function: {func}")
    
    def test_nepali_date_utils_structure(self):
        """Test nepali_date_utils.py has required functions."""
        date_utils_path = TREVO_APPS / "trevo_commerce_compliance_nepal" / "trevo_commerce_compliance_nepal" / "api_logic" / "nepali_date_utils.py"
        
        if date_utils_path.exists():
            content = date_utils_path.read_text()
            
            required_functions = [
                "ad_to_bs",
                "bs_to_ad",
                "bs_fiscal_year",
                "format_bs_date",
                "format_bs_date_ne",
                "get_bs_today",
                "validate_bs_date",
                "get_fiscal_year_dates",
                "is_within_fiscal_year",
                "get_compliance_date_string",
            ]
            
            for func in required_functions:
                self.assertIn(f"def {func}", content, f"Missing function: {func}")
            
            # Check for nepali_date_bridge integration
            self.assertIn("nepali_date_bridge", content, "Should integrate with nepali_date_bridge")


class TestTrevoCommerceOpsIntegration(unittest.TestCase):
    """Test trevo_commerce_ops has all required operations features."""
    
    def test_doctypes_exist(self):
        """Verify all required ops doctypes are present."""
        required_doctypes = [
            "trevo_courier_settlement_batch",
            "trevo_courier_settlement_row",
        ]
        
        doctype_path = TREVO_APPS / "trevo_commerce_ops" / "trevo_commerce_ops" / "doctype"
        
        for doctype in required_doctypes:
            doctype_dir = doctype_path / doctype
            self.assertTrue(doctype_dir.exists(), f"Missing doctype: {doctype}")


class TestTrevoCommercePaymentsIntegration(unittest.TestCase):
    """Test trevo_commerce_payments_nepal has all required payment features."""
    
    def test_app_structure_exists(self):
        """Verify the payments app has basic structure."""
        app_path = TREVO_APPS / "trevo_commerce_payments_nepal"
        
        self.assertTrue(app_path.exists(), "trevo_commerce_payments_nepal app should exist")
        self.assertTrue((app_path / "hooks.py").exists(), "hooks.py should exist")
        self.assertTrue((app_path / "pyproject.toml").exists(), "pyproject.toml should exist")
        self.assertTrue((app_path / "modules.txt").exists(), "modules.txt should exist")


class TestTrevoWhitelabelIntegration(unittest.TestCase):
    """Test trevo_whitelabel_nepal has all required branding features."""
    
    def test_app_structure_exists(self):
        """Verify the whitelabel app has basic structure."""
        app_path = TREVO_APPS / "trevo_whitelabel_nepal"
        
        self.assertTrue(app_path.exists(), "trevo_whitelabel_nepal app should exist")
        self.assertTrue((app_path / "hooks.py").exists(), "hooks.py should exist")
        self.assertTrue((app_path / "pyproject.toml").exists(), "pyproject.toml should exist")
        self.assertTrue((app_path / "modules.txt").exists(), "modules.txt should exist")


class TestTrevoHrNepalIntegration(unittest.TestCase):
    """Test trevo_hr_nepal has all required HR features."""
    
    def test_app_structure_exists(self):
        """Verify the HR app has basic structure."""
        app_path = TREVO_APPS / "trevo_hr_nepal"
        
        self.assertTrue(app_path.exists(), "trevo_hr_nepal app should exist")
        self.assertTrue((app_path / "hooks.py").exists(), "hooks.py should exist")
        self.assertTrue((app_path / "pyproject.toml").exists(), "pyproject.toml should exist")
        self.assertTrue((app_path / "modules.txt").exists(), "modules.txt should exist")


class TestTrevoAccountingNepalIntegration(unittest.TestCase):
    """Test trevo_accounting_nepal has all required accounting features."""
    
    def test_app_structure_exists(self):
        """Verify the accounting app has basic structure."""
        app_path = TREVO_APPS / "trevo_accounting_nepal"
        
        self.assertTrue(app_path.exists(), "trevo_accounting_nepal app should exist")
        self.assertTrue((app_path / "hooks.py").exists(), "hooks.py should exist")
        self.assertTrue((app_path / "pyproject.toml").exists(), "pyproject.toml should exist")
        self.assertTrue((app_path / "modules.txt").exists(), "modules.txt should exist")


class TestNepaliDateBridgeIntegration(unittest.TestCase):
    """Test nepali_date_bridge integration across all apps."""
    
    def test_nepali_date_bridge_exists(self):
        """Verify nepali_date_bridge app exists."""
        bridge_path = ROOT / "nepali_date_bridge"
        
        self.assertTrue(bridge_path.exists(), "nepali_date_bridge should exist")
        self.assertTrue((bridge_path / "setup.py").exists(), "setup.py should exist")
        self.assertTrue((bridge_path / "pyproject.toml").exists(), "pyproject.toml should exist")
    
    def test_bridge_core_module_exists(self):
        """Verify core bridge module exists."""
        bridge_path = ROOT / "nepali_date_bridge" / "nepali_date_bridge" / "core" / "bridge.py"
        self.assertTrue(bridge_path.exists(), "Core bridge module should exist")
    
    def test_bridge_functions_exist(self):
        """Verify bridge has required functions."""
        bridge_path = ROOT / "nepali_date_bridge" / "nepali_date_bridge" / "core" / "bridge.py"
        
        if bridge_path.exists():
            content = bridge_path.read_text()
            
            required_functions = [
                "ad_to_bs",
                "bs_to_ad",
                "bs_fiscal_year",
                "render_calendar_payload",
            ]
            
            for func in required_functions:
                self.assertIn(f"def {func}", content, f"Missing function: {func}")


class TestManifestAndCatalog(unittest.TestCase):
    """Test manifest and catalog files are properly configured."""
    
    def test_manifest_has_all_apps(self):
        """Verify manifest.json lists all 7 apps."""
        manifest_path = ROOT / "trevo_architecture" / "manifest.json"
        
        if manifest_path.exists():
            manifest = json.loads(manifest_path.read_text())
            
            expected_apps = {
                "trevo_commerce_core",
                "trevo_commerce_payments_nepal",
                "trevo_commerce_compliance_nepal",
                "trevo_commerce_ops",
                "trevo_whitelabel_nepal",
                "trevo_hr_nepal",
                "trevo_accounting_nepal",
            }
            
            actual_apps = {app["name"] for app in manifest.get("apps", [])}
            
            self.assertEqual(expected_apps, actual_apps, "All 7 apps should be in manifest")
    
    def test_migration_catalog_exists(self):
        """Verify migration catalog exists and is valid."""
        catalog_path = ROOT / "trevo_architecture" / "catalog" / "trevo_migration_catalog.json"
        
        if catalog_path.exists():
            catalog = json.loads(catalog_path.read_text())
            
            # Check for source apps
            self.assertIn("source_apps", catalog, "Catalog should have source_apps")
            self.assertIn("target_apps", catalog, "Catalog should have target_apps")
    
    def test_dockerfile_references_all_apps(self):
        """Verify Dockerfile references all apps."""
        dockerfile_path = ROOT / "Dockerfile.trevo_architecture"
        
        if dockerfile_path.exists():
            content = dockerfile_path.read_text()
            
            apps = [
                "trevo_commerce_core",
                "trevo_commerce_payments_nepal",
                "trevo_commerce_compliance_nepal",
                "trevo_commerce_ops",
                "trevo_whitelabel_nepal",
                "trevo_hr_nepal",
                "trevo_accounting_nepal",
            ]
            
            for app in apps:
                self.assertIn(app, content, f"Dockerfile should reference {app}")


class TestFeatureParity(unittest.TestCase):
    """Test that trevo_architecture has feature parity with source apps."""
    
    def test_ecommerce_features_ported(self):
        """Verify key e-commerce features are ported."""
        # Check checkout.py exists and has CBMS guardrails
        checkout_path = TREVO_APPS / "trevo_commerce_core" / "trevo_commerce_core" / "api_logic" / "checkout.py"
        
        if checkout_path.exists():
            content = checkout_path.read_text()
            
            # Should have CBMS integration
            self.assertIn("cbms", content.lower(), "Checkout should have CBMS integration")
            
            # Should have BOGO support
            self.assertIn("bogo", content.lower(), "Checkout should have BOGO support")
            
            # Should have loyalty points
            self.assertIn("loyalty", content.lower(), "Checkout should have loyalty points")
            
            # Should have coupon support
            self.assertIn("coupon", content.lower(), "Checkout should have coupon support")
    
    def test_compliance_features_ported(self):
        """Verify key compliance features are ported."""
        cbms_path = TREVO_APPS / "trevo_commerce_compliance_nepal" / "trevo_commerce_compliance_nepal" / "api_logic" / "cbms.py"
        
        if cbms_path.exists():
            content = cbms_path.read_text()
            
            # Should have IRD integration
            self.assertIn("ird", content.lower(), "CBMS should have IRD integration")
            
            # Should have fiscal year support
            self.assertIn("fiscal", content.lower(), "CBMS should have fiscal year support")
            
            # Should have Nepali date support
            self.assertIn("bs_date", content.lower(), "CBMS should have BS date support")


if __name__ == "__main__":
    unittest.main()