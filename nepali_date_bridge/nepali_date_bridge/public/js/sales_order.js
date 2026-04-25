frappe.ui.form.on("Sales Order", {
	async refresh(frm) {
		await NepaliDateBridge.applyCalendarMode(frm, "custom_bs_transaction_date", "transaction_date");
	},
	async transaction_date(frm) {
		await NepaliDateBridge.syncAdToBs(frm, "transaction_date", "custom_bs_transaction_date");
	},
	async custom_bs_transaction_date(frm) {
		await NepaliDateBridge.syncBsToAd(frm, "custom_bs_transaction_date", "transaction_date");
	},
});
