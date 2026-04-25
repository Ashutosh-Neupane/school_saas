from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
GENERATED_DIR = ROOT / "generated"

DENIM_ROOT = WORKSPACE / "denimnation_ecommerce" / "denimnation_ecommerce"
DENIM_MODULE_ROOT = DENIM_ROOT / "denimnation_ecommerce"
NEPAL_ROOT = WORKSPACE / "nepal_compliance_reference" / "nepal_compliance"
NEPAL_MODULE_ROOT = NEPAL_ROOT / "nepal_compliance"


DENIM_DOCTYPE_OWNERS = {
	"cart": "trevo_commerce_core",
	"contact_inquiry": "trevo_commerce_core",
	"ecommerce_bogo_rule": "trevo_commerce_core",
	"ecommerce_collection": "trevo_commerce_core",
	"ecommerce_collection_rule": "trevo_commerce_core",
	"ecommerce_item_feature": "trevo_commerce_core",
	"ecommerce_search_analytics": "trevo_commerce_core",
	"loyalty_tier": "trevo_commerce_core",
	"pending_verification_user": "trevo_commerce_core",
	"review": "trevo_commerce_core",
	"search_synonym": "trevo_commerce_core",
	"suggested_item": "trevo_commerce_core",
	"wishlist": "trevo_commerce_core",
	"wishlist_item": "trevo_commerce_core",
	"cbms_sync_log": "trevo_commerce_compliance_nepal",
	"payment_log": "trevo_commerce_payments_nepal",
	"order_payments_table": "trevo_commerce_payments_nepal",
	"courier_settlement_batch": "trevo_commerce_ops",
	"courier_settlement_row": "trevo_commerce_ops",
	"sales_order_flag_row": "trevo_commerce_ops",
	"sales_order_flag_rule": "trevo_commerce_ops",
	"faq": "trevo_whitelabel",
	"faq_config": "trevo_whitelabel",
	"faq_item": "trevo_whitelabel",
	"footer_store_item": "trevo_whitelabel",
	"homepage_config": "trevo_whitelabel",
	"homepage_featured_collection_item": "trevo_whitelabel",
	"homepage_hero_item": "trevo_whitelabel",
	"homepage_post_item": "trevo_whitelabel",
	"homepage_why_card_item": "trevo_whitelabel",
	"legal_page": "trevo_whitelabel",
	"legal_page_gallery_item": "trevo_whitelabel",
	"nav_item": "trevo_whitelabel",
	"nav_mega_card": "trevo_whitelabel",
	"nav_mega_column": "trevo_whitelabel",
	"site_config": "trevo_whitelabel",
	"site_config_footer_link_column": "trevo_whitelabel",
	"site_config_footer_link_item": "trevo_whitelabel",
	"site_config_homepage_section_item": "trevo_whitelabel",
	"site_config_legal_page_item": "trevo_whitelabel",
}

DENIM_MODULE_OWNERS = {
	"auth.py": "trevo_commerce_core",
	"b2b.py": "trevo_commerce_core",
	"cart.py": "trevo_commerce_core",
	"checkout.py": "trevo_commerce_core",
	"collections.py": "trevo_commerce_core",
	"contact.py": "trevo_commerce_core",
	"filters.py": "trevo_commerce_core",
	"mailing.py": "trevo_commerce_core",
	"order.py": "trevo_commerce_core",
	"price_list_manager.py": "trevo_commerce_core",
	"pricing.py": "trevo_commerce_core",
	"profile.py": "trevo_commerce_core",
	"promo.py": "trevo_commerce_core",
	"review_api.py": "trevo_commerce_core",
	"search.py": "trevo_commerce_core",
	"shop.py": "trevo_commerce_core",
	"utils.py": "trevo_commerce_core",
	"wishlist.py": "trevo_commerce_core",
	"payment_controller.py": "trevo_commerce_payments_nepal",
	"payments.py": "trevo_commerce_payments_nepal",
	"cbms.py": "trevo_commerce_compliance_nepal",
	"fulfilment.py": "trevo_commerce_ops",
	"config.py": "split_required",
	"legal.py": "trevo_whitelabel",
}

NEPAL_PATTERN_OWNERS = {
	"cbms_settings": "trevo_commerce_compliance_nepal",
	"ird_certification": "trevo_commerce_compliance_nepal",
	"nepal_compliance_doctype": "trevo_accounting_nepal",
	"nepal_compliance_role": "trevo_accounting_nepal",
	"nepal_compliance_settings": "trevo_accounting_nepal",
}


def _ensure_generated_dir() -> None:
	GENERATED_DIR.mkdir(exist_ok=True)


def _path_str(path: Path, base: Path) -> str:
	return path.relative_to(base).as_posix()


def _surface_entry(path: Path, base: Path, surface_type: str, owner: str, notes: str = "") -> dict:
	name = path.stem if path.is_file() else path.name
	return {
		"name": name,
		"path": _path_str(path, base),
		"surface_type": surface_type,
		"proposed_owner": owner,
		"notes": notes,
	}


def build_denim_inventory() -> dict:
	surfaces = []

	for path in sorted((DENIM_MODULE_ROOT / "doctype").iterdir()):
		if not path.is_dir() or path.name == "__pycache__":
			continue
		owner = DENIM_DOCTYPE_OWNERS.get(path.name, "split_required" if path.name == "ecommerce_settings" else "review_required")
		note = ""
		if path.name == "ecommerce_settings":
			note = "Fields must be split across core, payments, compliance, ops, and whitelabel settings doctypes."
		surfaces.append(_surface_entry(path, DENIM_ROOT, "doctype", owner, note))

	for path in sorted((DENIM_ROOT / "api_logic").glob("*.py")):
		if path.name == "__init__.py":
			continue
		owner = DENIM_MODULE_OWNERS.get(path.name, "review_required")
		surfaces.append(_surface_entry(path, DENIM_ROOT, "api_logic", owner))

	for path in sorted((DENIM_ROOT / "www").rglob("*")):
		if path.is_dir():
			continue
		owner = "trevo_commerce_payments_nepal" if "payment/" in _path_str(path, DENIM_ROOT) else "trevo_commerce_core"
		surfaces.append(_surface_entry(path, DENIM_ROOT, "www", owner))

	for path in sorted((DENIM_MODULE_ROOT / "report").iterdir()):
		if path.is_dir():
			owner = "trevo_commerce_ops" if path.name in {"low_stock_items", "unfulfilled_sales_order_items"} else "trevo_commerce_core"
			surfaces.append(_surface_entry(path, DENIM_ROOT, "report", owner))

	for path in sorted((DENIM_MODULE_ROOT / "dashboard_chart").iterdir()):
		if path.is_dir():
			owner = "trevo_commerce_ops" if "order" in path.name else "trevo_commerce_core"
			surfaces.append(_surface_entry(path, DENIM_ROOT, "dashboard_chart", owner))

	for path in sorted((DENIM_MODULE_ROOT / "number_card").iterdir()):
		if path.is_dir():
			owner = "trevo_commerce_ops"
			surfaces.append(_surface_entry(path, DENIM_ROOT, "number_card", owner))

	for path in sorted((DENIM_MODULE_ROOT / "workspace").iterdir()):
		if path.is_dir():
			surfaces.append(_surface_entry(path, DENIM_ROOT, "workspace", "trevo_commerce_ops"))

	for path in sorted((DENIM_ROOT / "public").iterdir()):
		if path.name == "__pycache__":
			continue
		surfaces.append(_surface_entry(path, DENIM_ROOT, "public", "trevo_whitelabel"))

	return {
		"source_app": "denimnation_ecommerce",
		"purpose": "Storefront commerce source app with mixed domains that must be decomposed.",
		"surface_counts": dict(Counter(surface["surface_type"] for surface in surfaces)),
		"owner_counts": dict(Counter(surface["proposed_owner"] for surface in surfaces)),
		"surfaces": surfaces,
	}


def build_nepal_inventory() -> dict:
	surfaces = []

	for path in sorted((NEPAL_MODULE_ROOT / "doctype").iterdir()):
		if not path.is_dir() or path.name == "__pycache__":
			continue
		owner = NEPAL_PATTERN_OWNERS.get(path.name, "reference_only")
		surfaces.append(
			_surface_entry(
				path,
				NEPAL_ROOT,
				"doctype_pattern",
				owner,
				"Reference pattern only. Do not copy GPL DocType JSON directly.",
			)
		)

	for path in sorted((NEPAL_ROOT / "api").glob("*.py")):
		if path.name.startswith("test_"):
			continue
		surfaces.append(
			_surface_entry(
				path,
				NEPAL_ROOT,
				"api_pattern",
				"reference_only",
				"Use naming, validation, and focused helper patterns only.",
			)
		)

	for path in sorted((NEPAL_ROOT / "overrides").glob("*.py")):
		surfaces.append(
			_surface_entry(
				path,
				NEPAL_ROOT,
				"override_pattern",
				"reference_only",
				"Shows how to extend ERPNext core documents without cloning the originals.",
			)
		)

	for path in sorted((NEPAL_ROOT / "custom_code").iterdir()):
		if path.is_dir():
			surfaces.append(
				_surface_entry(
					path,
					NEPAL_ROOT,
					"custom_code_pattern",
					"reference_only",
					"Pattern for domain-specific extension packages.",
				)
			)

	for parent in ("report", "workspace", "print_format"):
		root = NEPAL_MODULE_ROOT / parent
		if root.exists():
			for path in sorted(root.iterdir()):
				if path.is_dir():
					surfaces.append(
						_surface_entry(
							path,
							NEPAL_ROOT,
							parent,
							"reference_only",
							"Useful as reporting/workspace organization pattern only.",
						)
					)

	for parent in ("public", "templates", "www"):
		root = NEPAL_ROOT / parent
		if root.exists():
			for path in sorted(root.iterdir()):
				surfaces.append(
					_surface_entry(
						path,
						NEPAL_ROOT,
						parent,
						"reference_only",
						"Use folder layout and separation ideas only.",
					)
				)

	return {
		"source_app": "nepal_compliance_reference",
		"purpose": "GPL reference app studied for coding and compliance patterns, not for code copying.",
		"surface_counts": dict(Counter(surface["surface_type"] for surface in surfaces)),
		"owner_counts": dict(Counter(surface["proposed_owner"] for surface in surfaces)),
		"surfaces": surfaces,
	}


def build_owner_matrix(denim_inventory: dict, nepal_inventory: dict) -> dict:
	matrix = defaultdict(lambda: {"denimnation_sources": [], "reference_patterns": [], "why": ""})
	why = {
		"trevo_commerce_core": "Owns customer-facing commerce behavior and core transaction orchestration.",
		"trevo_commerce_payments_nepal": "Owns gateway integration, payment state, and settlement-ready payment tracking.",
		"trevo_commerce_compliance_nepal": "Owns Nepal fiscal and CBMS-specific compliance behavior.",
		"trevo_commerce_ops": "Owns fulfilment, pick-list, settlement, and operational dashboards.",
		"trevo_whitelabel": "Owns theme, navigation, homepage, legal content presentation, and brand assets.",
		"trevo_hr_nepal": "Reserved for future Nepal HR compliance work.",
		"trevo_accounting_nepal": "Reserved for future Nepal accounting compliance work.",
		"split_required": "Source surface must be broken apart before extraction because current ownership is mixed.",
		"reference_only": "Pattern source only. Never copy GPL implementation directly.",
		"review_required": "Ambiguous or low-signal source that needs manual review during extraction.",
	}

	for surface in denim_inventory["surfaces"]:
		matrix[surface["proposed_owner"]]["denimnation_sources"].append(surface["path"])

	for surface in nepal_inventory["surfaces"]:
		matrix[surface["proposed_owner"]]["reference_patterns"].append(surface["path"])

	for key, value in matrix.items():
		value["why"] = why.get(key, "")

	return dict(sorted(matrix.items()))


def build_markdown(denim_inventory: dict, nepal_inventory: dict, owner_matrix: dict) -> str:
	lines = [
		"# Source App Dissection",
		"",
		"## Denimnation Ecommerce Intent",
		"",
		"`denimnation_ecommerce` is trying to be a full storefront, payments app, compliance app, ops app, CMS app, and brand layer at the same time.",
		"",
		"### Key Signals",
	]
	for surface_type, count in sorted(denim_inventory["surface_counts"].items()):
		lines.append(f"- {surface_type}: {count}")

	lines.extend(
		[
			"",
			"### Extraction Pressure Points",
			"- `Ecommerce Settings` must be split because it mixes storefront, gateways, accounts, CBMS, warehouse, and branding-adjacent behavior.",
			"- `www/payment` should move fully into the payments app.",
			"- fulfilment and settlement assets belong in ops, not in storefront core.",
			"- CMS and homepage/legal/navigation assets belong in whitelabel.",
			"",
			"## Nepal Compliance Reference Intent",
			"",
			"`nepal_compliance_reference` is trying to make ERPNext and HRMS legally usable in Nepal through focused settings, overrides, reports, workspaces, and date utilities.",
			"",
			"### Useful Patterns To Reuse Conceptually",
			"- focused compliance settings doctypes instead of dumping everything into one ecommerce settings document",
			"- override core ERPNext doctypes when compliance changes behavior of native documents",
			"- separate `api`, `overrides`, `custom_code`, `report`, `workspace`, and `public` concerns clearly",
			"- build Nepal-specific desk surfaces so finance and HR users can see compliance state directly",
			"",
			"### Do Not Reuse Directly",
			"- DocType JSON",
			"- Python implementation",
			"- SQL/report definitions",
			"- templates and print formats",
			"",
			"## Proposed Trevo Ownership Summary",
		]
	)

	for owner, info in owner_matrix.items():
		lines.append(f"### {owner}")
		lines.append(f"- Why: {info['why']}")
		lines.append(f"- Denimnation surfaces: {len(info['denimnation_sources'])}")
		lines.append(f"- Reference patterns: {len(info['reference_patterns'])}")
		lines.append("")

	return "\n".join(lines).rstrip() + "\n"


def main() -> None:
	_ensure_generated_dir()
	denim_inventory = build_denim_inventory()
	nepal_inventory = build_nepal_inventory()
	owner_matrix = build_owner_matrix(denim_inventory, nepal_inventory)

	(GENERATED_DIR / "denimnation_ecommerce_inventory.json").write_text(
		json.dumps(denim_inventory, indent=2) + "\n"
	)
	(GENERATED_DIR / "nepal_compliance_reference_inventory.json").write_text(
		json.dumps(nepal_inventory, indent=2) + "\n"
	)
	(GENERATED_DIR / "trevo_owner_matrix.json").write_text(json.dumps(owner_matrix, indent=2) + "\n")
	(GENERATED_DIR / "SOURCE_APP_DISSECTION.md").write_text(
		build_markdown(denim_inventory, nepal_inventory, owner_matrix)
	)


if __name__ == "__main__":
	main()
