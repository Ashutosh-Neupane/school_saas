import frappe

def create_custom_fields():
	"""
	REMOVAL MODE: Deletes all custom 'nepali_date' fields as requested by the user.
	The user wants a purely virtual experience without database modifications.
	"""
	doctypes = [
		"Sales Order", "Sales Invoice", "Purchase Order", "Purchase Invoice",
		"Delivery Note", "Purchase Receipt", "Quotation", "Journal Entry", "Payment Entry"
	]

	for doctype in doctypes:
		frappe.db.delete("Custom Field", {"dt": doctype, "fieldname": "nepali_date"})
		print(f"🗑️ Removed nepali_date from {doctype}")
	
	frappe.db.commit()
	frappe.clear_cache()
