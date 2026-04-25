from __future__ import annotations

import json
from pathlib import Path

import frappe


ROOT = Path(__file__).resolve().parent


def _read_json(path: Path) -> dict | list:
	return json.loads(path.read_text()) if path.exists() else {}


@frappe.whitelist()
def get_domain_manifest():
	return _read_json(ROOT / "manifest.json")


@frappe.whitelist()
def get_generated_inventory_summary():
	return {
		"denimnation": _read_json(ROOT / "generated" / "denimnation_ecommerce_inventory.json"),
		"nepal_compliance_reference": _read_json(
			ROOT / "generated" / "nepal_compliance_reference_inventory.json"
		),
		"owner_matrix": _read_json(ROOT / "generated" / "trevo_owner_matrix.json"),
	}
