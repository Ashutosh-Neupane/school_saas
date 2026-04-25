from __future__ import annotations

import json
from pathlib import Path

import frappe


ROOT = Path(__file__).resolve().parent
MANIFEST_PATH = ROOT / "manifest.json"


def _load_manifest() -> dict:
	return json.loads(MANIFEST_PATH.read_text())


def _sync_app_domains() -> None:
	manifest = _load_manifest()
	for app in manifest.get("apps", []):
		doc = frappe.get_doc(
			{
				"doctype": "Trevo App Domain",
				"app_key": app["name"],
				"app_title": app["name"].replace("_", " ").title(),
				"category": app["category"].title(),
				"source_status": "Planned",
				"requires_ledger_impact": int(app["requires_ledger_impact"]),
				"depends_on_apps": "\n".join(
					manifest.get("shared_foundation", []) if app["name"] == "trevo_commerce_core" else []
				),
				"source_app": manifest.get("source_app", ""),
				"notes": "\n".join(app.get("owns", [])),
			}
		)
		doc.flags.ignore_permissions = True
		if frappe.db.exists("Trevo App Domain", {"app_key": app["name"]}):
			existing = frappe.get_doc("Trevo App Domain", {"app_key": app["name"]})
			existing.update(doc.as_dict())
			existing.save(ignore_permissions=True)
		else:
			doc.insert(ignore_permissions=True)


def after_install() -> None:
	if not frappe.db.exists("DocType", "Trevo App Domain"):
		return
	_sync_app_domains()


def after_migrate() -> None:
	if not frappe.db.exists("DocType", "Trevo App Domain"):
		return
	_sync_app_domains()
