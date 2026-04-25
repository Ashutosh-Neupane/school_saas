frappe.ui.form.on("Order Payments Table", {
	async payment_date(frm, cdt, cdn) {
		await NepaliDateBridge.syncChildAdToBs(cdt, cdn, "payment_date", "custom_bs_payment_date");
	},
	async custom_bs_payment_date(frm, cdt, cdn) {
		await NepaliDateBridge.syncChildBsToAd(cdt, cdn, "custom_bs_payment_date", "payment_date");
	},
});
