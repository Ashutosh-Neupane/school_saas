window.NepaliDateBridge = (() => {
	const settingsCache = {};

	function hasPicker() {
		return typeof $.fn.nepaliDatePicker !== "undefined" && typeof NepaliFunctions !== "undefined";
	}

	function normalizeDateString(value) {
		if (!value) {
			return "";
		}
		value = String(value).trim().replace(/\//g, "-");
		if (value.includes(" ")) {
			return value.split(" ")[0];
		}
		return value;
	}

	function toDatetimeString(adDate) {
		return `${adDate} 00:00:00`;
	}

	function convert(method, args) {
		return frappe.call({
			method,
			args,
		});
	}

	async function syncAdToBs(frm, adField, bsField) {
		const adValue = normalizeDateString(frm.doc[adField] || "");
		if (!adValue || !frm.fields_dict[bsField]) {
			return;
		}
		const response = await convert("nepali_date_bridge.api.convert_ad_to_bs", { date_string: adValue });
		const bsValue = response.message && response.message.date;
		if (!bsValue) {
			return;
		}
		frappe.model.set_value(frm.doctype, frm.docname, bsField, bsValue);
	}

	async function syncBsToAd(frm, bsField, adField) {
		const bsValue = normalizeDateString(frm.doc[bsField] || "");
		if (!bsValue || !frm.fields_dict[adField]) {
			return;
		}
		const response = await convert("nepali_date_bridge.api.convert_bs_to_ad", { date_string: bsValue });
		let adValue = response.message && response.message.date;
		if (!adValue) {
			return;
		}
		const field = frm.fields_dict[adField];
		if (field && field.df.fieldtype === "Datetime") {
			adValue = toDatetimeString(adValue);
		}
		frappe.model.set_value(frm.doctype, frm.docname, bsField, bsValue);
		frappe.model.set_value(frm.doctype, frm.docname, adField, adValue);
	}

	function bindManualBsEntry(frm, bsField, adField) {
		const field = frm.fields_dict[bsField];
		if (!field || !field.input) {
			return;
		}
		$(field.input)
			.off(`change.nepali_date_bridge_${bsField}`)
			.on(`change.nepali_date_bridge_${bsField}`, () => {
				syncBsToAd(frm, bsField, adField);
			});
	}

	async function setupLinkedField(frm, bsField, adField) {
		if (!hasPicker() || !frm.fields_dict[bsField] || !frm.fields_dict[bsField].input) {
			return;
		}

		const input = $(frm.fields_dict[bsField].input);
		input.attr("maxlength", 10);
		input.nepaliDatePicker({
			ndpYear: true,
			ndpMonth: true,
			ndpYearCount: 10,
			onChange(e) {
				frappe.model.set_value(frm.doctype, frm.docname, bsField, normalizeDateString(e.bs));
				syncBsToAd(frm, bsField, adField);
			},
		});

		bindManualBsEntry(frm, bsField, adField);

		const adValue = normalizeDateString(frm.doc[adField] || "");
		const bsValue = normalizeDateString(frm.doc[bsField] || "");
		if (adValue) {
			await syncAdToBs(frm, adField, bsField);
			return;
		}
		if (bsValue) {
			await syncBsToAd(frm, bsField, adField);
		}
	}

	async function syncChildAdToBs(cdt, cdn, adField, bsField) {
		const row = locals[cdt][cdn];
		const adValue = normalizeDateString(row[adField] || "");
		if (!adValue) {
			return;
		}
		const response = await convert("nepali_date_bridge.api.convert_ad_to_bs", { date_string: adValue });
		const bsValue = response.message && response.message.date;
		if (!bsValue) {
			return;
		}
		frappe.model.set_value(cdt, cdn, bsField, bsValue);
	}

	async function syncChildBsToAd(cdt, cdn, bsField, adField) {
		const row = locals[cdt][cdn];
		const bsValue = normalizeDateString(row[bsField] || "");
		if (!bsValue) {
			return;
		}
		const response = await convert("nepali_date_bridge.api.convert_bs_to_ad", { date_string: bsValue });
		const adValue = response.message && response.message.date;
		if (!adValue) {
			return;
		}
		frappe.model.set_value(cdt, cdn, bsField, bsValue);
		frappe.model.set_value(cdt, cdn, adField, adValue);
	}

	async function getEcommerceDateContext() {
		if (settingsCache.dateContext) {
			return settingsCache.dateContext;
		}
		const [enableCbms, dateMode] = await Promise.all([
			frappe.db.get_single_value("Ecommerce Settings", "enable_cbms"),
			frappe.db.get_single_value("Ecommerce Settings", "custom_date_calendar_mode"),
		]);
		settingsCache.dateContext = {
			enable_cbms: Number(enableCbms || 0) === 1,
			date_mode: dateMode || "English",
		};
		return settingsCache.dateContext;
	}

	async function applyCalendarMode(frm, bsField, adField, { forceNepali = false } = {}) {
		const context = await getEcommerceDateContext();
		const useNepali = forceNepali || context.enable_cbms || context.date_mode === "Nepali";
		frm.set_df_property(bsField, "hidden", useNepali ? 0 : 1);
		frm.set_df_property(adField, "read_only", useNepali ? 1 : 0);
		if (useNepali) {
			await setupLinkedField(frm, bsField, adField);
		}
		return useNepali;
	}

	function resetSettingsCache() {
		delete settingsCache.dateContext;
	}

	return {
		applyCalendarMode,
		convert,
		getEcommerceDateContext,
		resetSettingsCache,
		setupLinkedField,
		syncAdToBs,
		syncBsToAd,
		syncChildAdToBs,
		syncChildBsToAd,
	};
})();
