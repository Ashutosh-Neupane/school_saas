frappe.ui.form.on("Sales Invoice", {
	async refresh(frm) {
		await NepaliDateBridge.applyCalendarMode(frm, "custom_bs_posting_date", "posting_date");
	},
	async posting_date(frm) {
		await NepaliDateBridge.syncAdToBs(frm, "posting_date", "custom_bs_posting_date");
	},
	async custom_bs_posting_date(frm) {
		await NepaliDateBridge.syncBsToAd(frm, "custom_bs_posting_date", "posting_date");
	},
});
