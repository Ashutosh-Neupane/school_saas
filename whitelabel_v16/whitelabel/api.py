import frappe
import json

def whitelabel_patch():
	if frappe.db.exists("Page", "welcome-to-erpnext"):
		frappe.delete_doc("Page", "welcome-to-erpnext", force=1)
	
	if frappe.db.exists("Blog Post", "Welcome"):
		frappe.db.set_value("Blog Post", "Welcome", "content", "")

def boot_session(bootinfo):
	if frappe.session.user != "Guest":
		if frappe.db.exists("DocType", "Whitelabel Setting"):
			bootinfo.whitelabel_setting = frappe.get_doc("Whitelabel Setting", "Whitelabel Setting").as_dict()

@frappe.whitelist()
def ignore_update_popup():
	pass
