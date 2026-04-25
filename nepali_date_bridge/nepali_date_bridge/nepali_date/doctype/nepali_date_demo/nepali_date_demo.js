frappe.ui.form.on("Nepali Date Demo", {
	async refresh(frm) {
		await NepaliDateBridge.setupLinkedField(frm, "nepali_date_convert", "english_date_convert");
		await NepaliDateBridge.setupLinkedField(frm, "nepali_date_time_convert", "english_datetime_convert");
		await NepaliDateBridge.setupLinkedField(frm, "nepali_date_convert_one", "english_date_convert_one");
		await NepaliDateBridge.setupLinkedField(frm, "nepali_date_time_convert_one", "english_datetime_convert_one");
		await NepaliDateBridge.setupLinkedField(frm, "nepali_date_only", "english_date_shadow");
	},
	async english_date_convert(frm) {
		await NepaliDateBridge.syncAdToBs(frm, "english_date_convert", "nepali_date_convert");
	},
	async english_datetime_convert(frm) {
		await NepaliDateBridge.syncAdToBs(frm, "english_datetime_convert", "nepali_date_time_convert");
	},
	async english_date_convert_one(frm) {
		await NepaliDateBridge.syncAdToBs(frm, "english_date_convert_one", "nepali_date_convert_one");
	},
	async english_datetime_convert_one(frm) {
		await NepaliDateBridge.syncAdToBs(frm, "english_datetime_convert_one", "nepali_date_time_convert_one");
	},
	async english_date_shadow(frm) {
		await NepaliDateBridge.syncAdToBs(frm, "english_date_shadow", "nepali_date_only");
	},
});
