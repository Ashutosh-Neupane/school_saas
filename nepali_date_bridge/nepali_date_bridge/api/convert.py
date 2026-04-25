from __future__ import annotations

import frappe
from frappe import _

from nepali_date_bridge.core.bridge import ad_to_bs as bridge_ad_to_bs
from nepali_date_bridge.core.bridge import bs_to_ad as bridge_bs_to_ad


def _normalize_int(value, label):
	try:
		return int(value)
	except Exception:
		frappe.throw(_("{0} must be a valid integer.").format(label))


def _coerce_date_string(date_string=None, year=None, month=None, day=None, label="Date"):
	if date_string:
		base = str(date_string).strip().replace("/", "-").split(" ")[0]
		parts = base.split("-")
		if len(parts) != 3:
			frappe.throw(_("{0} must be in YYYY-MM-DD format.").format(label))
		return base

	if year is None or month is None or day is None:
		frappe.throw(_("{0} requires either date_string or year/month/day.").format(label))

	return f"{_normalize_int(year, f'{label} year'):04d}-{_normalize_int(month, f'{label} month'):02d}-{_normalize_int(day, f'{label} day'):02d}"


def _as_payload(date_string):
	year_str, month_str, day_str = date_string.split("-")
	return {
		"year": int(year_str),
		"month": int(month_str),
		"day": int(day_str),
		"date": date_string,
	}


@frappe.whitelist()
def ad_to_bs(date_string=None, year=None, month=None, day=None):
	ad_date = _coerce_date_string(date_string, year, month, day, label="AD date")
	return _as_payload(bridge_ad_to_bs(ad_date))


@frappe.whitelist()
def bs_to_ad(date_string=None, year=None, month=None, day=None):
	bs_date = _coerce_date_string(date_string, year, month, day, label="BS date")
	return _as_payload(bridge_bs_to_ad(bs_date))
