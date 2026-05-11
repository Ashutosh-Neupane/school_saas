import frappe

@frappe.whitelist()
def get_mode_from_settings():
	settings = frappe.get_single("Nepali Date Settings")
	mode = "AD" if settings.default_calendar_view == "Gregorian (AD)" else "BS"
	return {"mode": mode}

def extend_bootinfo(bootinfo):
	settings = frappe.get_single("Nepali Date Settings")
	bootinfo.nepali_date_settings = {
		"default_view": "AD" if settings.default_calendar_view == "Gregorian (AD)" else "BS",
		"fiscal_year_start": settings.fiscal_year_start_month,
		"date_format": settings.nepali_date_format
	}
