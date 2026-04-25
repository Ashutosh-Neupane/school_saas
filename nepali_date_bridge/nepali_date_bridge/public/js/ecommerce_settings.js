frappe.ui.form.on("Ecommerce Settings", {
	refresh(frm) {
		NepaliDateBridge.resetSettingsCache();
	},
	enable_cbms(frm) {
		NepaliDateBridge.resetSettingsCache();
	},
	calendar_mode() {
		NepaliDateBridge.resetSettingsCache();
	},
});
