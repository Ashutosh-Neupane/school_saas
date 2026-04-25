from __future__ import annotations

from datetime import date, datetime

import frappe
from frappe import _

BS_MONTHS = [
	"Baisakh",
	"Jestha",
	"Ashar",
	"Shrawan",
	"Bhadra",
	"Ashwin",
	"Kartik",
	"Mangsir",
	"Poush",
	"Magh",
	"Falgun",
	"Chaitra",
]

BS_WEEKDAYS_SHORT = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]


def nepali_dateBridge_properly():
	"""Single supported conversion adapter for the whole bridge app."""
	try:
		from nepali.date_converter import converter
	except Exception as exc:
		frappe.throw(
			_(
				"The Python package 'nepali' is not available in this bench environment. "
				"Please install it before using the Hybrid Nepali Date System."
			),
			title=_("Missing Dependency"),
		)
		raise exc
	return converter


def _coerce_ad_date(value):
	if isinstance(value, datetime):
		return value.date()
	if isinstance(value, date):
		return value
	if isinstance(value, str):
		return datetime.strptime(value.split(" ")[0].replace("/", "-"), "%Y-%m-%d").date()
	raise ValueError(f"Unsupported AD date value: {value!r}")


def normalize_bs_string(value):
	return (value or "").strip().replace("/", "-")


def _split_bs_parts(value):
	year_str, month_str, day_str = normalize_bs_string(value).split("-")
	return int(year_str), int(month_str), int(day_str)


def ad_to_bs(value):
	converter = nepali_dateBridge_properly()
	ad_value = _coerce_ad_date(value)
	year, month, day = converter.english_to_nepali(ad_value.year, ad_value.month, ad_value.day)
	return f"{year:04d}-{month:02d}-{day:02d}"


def bs_to_ad(value):
	converter = nepali_dateBridge_properly()
	year, month, day = _split_bs_parts(value)
	ad_year, ad_month, ad_day = converter.nepali_to_english(year, month, day)
	return f"{ad_year:04d}-{ad_month:02d}-{ad_day:02d}"


def bs_fiscal_year(value):
	bs_value = ad_to_bs(value)
	year_str, month_str, _day_str = bs_value.split("-")
	year = int(year_str)
	month = int(month_str)
	start_year = year if month >= 4 else year - 1
	end_year = start_year + 1
	return f"{start_year}.{end_year % 1000:03d}"


def render_calendar_payload(year=None, month=None, ad_date=None):
	converter = nepali_dateBridge_properly()
	if ad_date:
		bs_date = ad_to_bs(ad_date)
		bs_year, bs_month, _bs_day = _split_bs_parts(bs_date)
	else:
		today = date.today()
		bs_year, bs_month, _bs_day = converter.english_to_nepali(today.year, today.month, today.day)

	if year is not None:
		bs_year = int(year)
	if month is not None:
		bs_month = int(month)

	return {
		"year": bs_year,
		"month": bs_month,
		"month_name": BS_MONTHS[bs_month - 1],
		"month_names": BS_MONTHS,
		"weekday_names_short": BS_WEEKDAYS_SHORT,
	}
