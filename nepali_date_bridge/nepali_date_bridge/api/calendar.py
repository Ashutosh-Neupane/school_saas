from __future__ import annotations

import frappe

from nepali_date_bridge.core.bridge import nepali_dateBridge_properly, render_calendar_payload

SETTINGS_CACHE_KEY = "nepali_date_bridge:calendar_mode"


def _resolve_settings_getter():
	try:
		return frappe.get_attr("denimnation_ecommerce.api.settings.get_calendar_mode")
	except Exception:
		return None


@frappe.whitelist()
def get_mode_from_settings():
	nepali_dateBridge_properly()
	cached = frappe.cache().get_value(SETTINGS_CACHE_KEY)
	if cached is not None:
		return {"mode": cached}

	getter = _resolve_settings_getter()
	mode = ""
	if getter:
		result = getter()
		mode = (result.get("mode") if isinstance(result, dict) else result) or ""

	mode = mode if mode in {"AD", "BS", ""} else ""
	frappe.cache().set_value(SETTINGS_CACHE_KEY, mode)
	return {"mode": mode}


@frappe.whitelist()
def render_calendar(year=None, month=None, date_string=None):
	nepali_dateBridge_properly()
	payload = render_calendar_payload(year=year, month=month, ad_date=date_string)
	payload["mode"] = get_mode_from_settings()["mode"]
	return payload
