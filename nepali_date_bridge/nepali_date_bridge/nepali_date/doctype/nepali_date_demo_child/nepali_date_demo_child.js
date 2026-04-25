frappe.ui.form.on("Nepali Date Demo Child", {
	english_date_child(frm, cdt, cdn) {
		NepaliDateBridge.syncChildAdToBs(cdt, cdn, "english_date_child", "nepali_date_child");
	},
	nepali_date_child(frm, cdt, cdn) {
		NepaliDateBridge.syncChildBsToAd(cdt, cdn, "nepali_date_child", "english_date_child");
	},
});
