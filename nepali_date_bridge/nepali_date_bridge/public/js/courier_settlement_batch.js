frappe.ui.form.on("Courier Settlement Batch", {
	async refresh(frm) {
		await NepaliDateBridge.applyCalendarMode(frm, "custom_bs_settlement_date", "settlement_date");
	},
	async settlement_date(frm) {
		await NepaliDateBridge.syncAdToBs(frm, "settlement_date", "custom_bs_settlement_date");
	},
	async custom_bs_settlement_date(frm) {
		await NepaliDateBridge.syncBsToAd(frm, "custom_bs_settlement_date", "settlement_date");
	},
});
