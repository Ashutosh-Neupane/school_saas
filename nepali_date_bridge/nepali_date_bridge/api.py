import frappe

from nepali_date_bridge.api.calendar import get_mode_from_settings, render_calendar
from nepali_date_bridge.api.convert import ad_to_bs, bs_to_ad
from nepali_date_bridge.core.bridge import ad_to_bs as _ad_to_bs
from nepali_date_bridge.core.bridge import bs_fiscal_year as _bs_fiscal_year
from nepali_date_bridge.core.bridge import bs_to_ad as _bs_to_ad


@frappe.whitelist()
def convert_bs_to_ad(date_string):
	result = bs_to_ad(date_string=date_string)
	result["date"] = _bs_to_ad(date_string)
	return result


@frappe.whitelist()
def convert_ad_to_bs(date_string):
	result = ad_to_bs(date_string=date_string)
	result["date"] = _ad_to_bs(date_string)
	return result


@frappe.whitelist()
def get_bs_fiscal_year(date_string):
	return {"fiscal_year": _bs_fiscal_year(date_string)}
