window.NepaliDateBridge = (() => {
	const MODE_API = "nepali_date_bridge.api.calendar.get_mode_from_settings";
	const RENDER_API = "nepali_date_bridge.api.calendar.render_calendar";
	const AD_TO_BS_API = "nepali_date_bridge.api.convert.ad_to_bs";
	const BS_TO_AD_API = "nepali_date_bridge.api.convert.bs_to_ad";
	const HYBRID_MODE = "";
	const BS_MONTHS = [
		"Baisakh",
		"Jestha",
		"Ashar",
		"Shrawan",
		"Bhadra",
		"Ashwin",
		"Kartik",
		"Mangsir",
		"Poush",
		"Magh",
		"Falgun",
		"Chaitra",
	];

	const conversionCache = {
		ad_to_bs: new Map(),
		bs_to_ad: new Map(),
	};
	let calendarModePromise = null;
	let calendarMetaPromise = null;
	let controlOverrideInstalled = false;

	function normalizeDateString(value) {
		if (!value) {
			return "";
		}

		const normalized = String(value).trim().replace(/\//g, "-");
		return normalized.includes(" ") ? normalized.split(" ")[0] : normalized;
	}

	function hasBridgeRuntime() {
		return Boolean(window.frappe && window.$);
	}

	function hasPicker() {
		return typeof $.fn.nepaliDatePicker !== "undefined" && typeof window.NepaliFunctions !== "undefined";
	}

	function patchMonthLabels() {
		if (!window.NepaliFunctions || window.NepaliFunctions.__denimnationBridgeMonthsPatched) {
			return;
		}

		const months = BS_MONTHS.slice();
		window.NepaliFunctions.BS.GetMonths = () => months.slice();
		window.NepaliFunctions.BS.GetMonth = (index) => months[Number(index)] || null;
		window.NepaliFunctions.__denimnationBridgeMonthsPatched = true;
	}

	function bridgeCall(method, args) {
		return frappe.call({ method, args }).then((response) => response.message || {});
	}

	async function getCalendarMode() {
		if (typeof window.CALENDAR_MODE !== "undefined") {
			return window.CALENDAR_MODE || "";
		}

		if (!calendarModePromise) {
			calendarModePromise = bridgeCall(MODE_API).then((message) => {
				window.CALENDAR_MODE = message.mode || "";
				return window.CALENDAR_MODE;
			}).catch(() => {
				window.CALENDAR_MODE = "";
				return window.CALENDAR_MODE;
			});
		}

		return calendarModePromise;
	}

	async function getCalendarMeta() {
		if (window.NEPALI_CALENDAR_META) {
			return window.NEPALI_CALENDAR_META;
		}

		if (!calendarMetaPromise) {
			calendarMetaPromise = bridgeCall(RENDER_API).then((message) => {
				window.NEPALI_CALENDAR_META = message || {};
				return window.NEPALI_CALENDAR_META;
			}).catch(() => {
				window.NEPALI_CALENDAR_META = { month_names: BS_MONTHS.slice() };
				return window.NEPALI_CALENDAR_META;
			});
		}

		return calendarMetaPromise;
	}

	async function convertAdToBs(adDate) {
		const normalized = normalizeDateString(adDate);
		if (!normalized) {
			return "";
		}
		if (conversionCache.ad_to_bs.has(normalized)) {
			return conversionCache.ad_to_bs.get(normalized);
		}

		const promise = bridgeCall(AD_TO_BS_API, { date_string: normalized }).then((message) => {
			const bsDate = message.date || "";
			if (bsDate) {
				conversionCache.bs_to_ad.set(bsDate, Promise.resolve(normalized));
			}
			return bsDate;
		});
		conversionCache.ad_to_bs.set(normalized, promise);
		return promise;
	}

	async function convertBsToAd(bsDate) {
		const normalized = normalizeDateString(bsDate);
		if (!normalized) {
			return "";
		}
		if (conversionCache.bs_to_ad.has(normalized)) {
			return conversionCache.bs_to_ad.get(normalized);
		}

		const promise = bridgeCall(BS_TO_AD_API, { date_string: normalized }).then((message) => {
			const adDate = message.date || "";
			if (adDate) {
				conversionCache.ad_to_bs.set(adDate, Promise.resolve(normalized));
			}
			return adDate;
		});
		conversionCache.bs_to_ad.set(normalized, promise);
		return promise;
	}

	async function setupLinkedField(frm, bsField, adField) {
		const field = frm.fields_dict[bsField];
		if (!field || !field.input || !hasPicker()) {
			return;
		}

		patchMonthLabels();
		await getCalendarMeta();

		const input = $(field.input);
		input.attr("maxlength", 10);
		input.nepaliDatePicker({
			dateFormat: "YYYY-MM-DD",
			ndpYear: true,
			ndpMonth: true,
			ndpYearCount: 10,
			language: "english",
			onChange(event) {
				frappe.model.set_value(frm.doctype, frm.docname, bsField, normalizeDateString(event.bs));
				syncBsToAd(frm, bsField, adField);
			},
		});

		input.off(`change.nepali_date_bridge_${bsField}`).on(`change.nepali_date_bridge_${bsField}`, () => {
			syncBsToAd(frm, bsField, adField);
		});

		const adValue = normalizeDateString(frm.doc[adField] || "");
		const bsValue = normalizeDateString(frm.doc[bsField] || "");
		if (adValue) {
			await syncAdToBs(frm, adField, bsField);
		} else if (bsValue) {
			await syncBsToAd(frm, bsField, adField);
		}
	}

	async function syncAdToBs(frm, adField, bsField) {
		const adValue = normalizeDateString(frm.doc[adField] || "");
		if (!adValue || !frm.fields_dict[bsField]) {
			return;
		}

		const bsValue = await convertAdToBs(adValue);
		if (bsValue) {
			frappe.model.set_value(frm.doctype, frm.docname, bsField, bsValue);
		}
	}

	async function syncBsToAd(frm, bsField, adField) {
		const bsValue = normalizeDateString(frm.doc[bsField] || "");
		if (!bsValue || !frm.fields_dict[adField]) {
			return;
		}

		let adValue = await convertBsToAd(bsValue);
		const adControl = frm.fields_dict[adField];
		if (adControl && adControl.df.fieldtype === "Datetime" && adValue) {
			adValue = `${adValue} 00:00:00`;
		}

		if (adValue) {
			frappe.model.set_value(frm.doctype, frm.docname, bsField, bsValue);
			frappe.model.set_value(frm.doctype, frm.docname, adField, adValue);
		}
	}

	async function syncChildAdToBs(cdt, cdn, adField, bsField) {
		const row = locals[cdt][cdn];
		const adValue = normalizeDateString(row[adField] || "");
		if (!adValue) {
			return;
		}

		const bsValue = await convertAdToBs(adValue);
		if (bsValue) {
			frappe.model.set_value(cdt, cdn, bsField, bsValue);
		}
	}

	async function syncChildBsToAd(cdt, cdn, bsField, adField) {
		const row = locals[cdt][cdn];
		const bsValue = normalizeDateString(row[bsField] || "");
		if (!bsValue) {
			return;
		}

		const adValue = await convertBsToAd(bsValue);
		if (adValue) {
			frappe.model.set_value(cdt, cdn, bsField, bsValue);
			frappe.model.set_value(cdt, cdn, adField, adValue);
		}
	}

	async function applyCalendarMode(frm, bsField, adField) {
		const mode = await getCalendarMode();
		const showLegacyBsField = mode === "BS";

		frm.set_df_property(bsField, "hidden", showLegacyBsField ? 0 : 1);
		frm.set_df_property(adField, "read_only", showLegacyBsField ? 1 : 0);

		if (showLegacyBsField) {
			await setupLinkedField(frm, bsField, adField);
		}

		return showLegacyBsField;
	}

	function setControlValue(control, value) {
		if (!value) {
			return;
		}

		if (control.frm && control.df && control.df.fieldname) {
			control.frm.set_value(control.df.fieldname, value);
			return;
		}

		if (typeof control.parse_validate_and_set_in_model === "function") {
			control.parse_validate_and_set_in_model(value);
			return;
		}

		if (typeof control.set_value === "function") {
			control.set_value(value);
			return;
		}

		$(control.input).val(value).trigger("change");
	}

	function buildBridgeUi(control) {
		if (control._nepaliBridgeState || !control.input || !control.$input) {
			return control._nepaliBridgeState;
		}

		const $adInput = control.$input;
		const $host = $adInput.parent();
		if (!$host || !$host.length) {
			return null;
		}

		const $bridge = $(
			'<div class="nepali-date-bridge" style="display:none; margin-top:8px;"></div>'
		);
		const $toggle = $(
			'<button type="button" class="btn btn-default btn-xs" style="margin-bottom:8px;"></button>'
		);
		const $bsInput = $(
			'<input type="text" class="input-with-feedback form-control nepali-date-bridge-input" placeholder="YYYY-MM-DD">'
		);

		$bridge.append($toggle);
		$bridge.append($bsInput);
		$host.append($bridge);

		const state = {
			activeMode: "AD",
			bound: false,
			failed: false,
			inSync: false,
			$adInput,
			$bridge,
			$toggle,
			$bsInput,
		};

		control._nepaliBridgeState = state;
		return state;
	}

	async function bindBsPicker(control) {
		const state = buildBridgeUi(control);
		if (!state || state.bound || !hasPicker()) {
			return;
		}

		patchMonthLabels();
		await getCalendarMeta();

		state.$bsInput.nepaliDatePicker({
			dateFormat: "YYYY-MM-DD",
			ndpYear: true,
			ndpMonth: true,
			ndpYearCount: 10,
			language: "english",
			onChange(event) {
				applyBsValue(control, normalizeDateString(event.bs));
			},
		});

		state.$bsInput.on("change", () => {
			applyBsValue(control, normalizeDateString(state.$bsInput.val()));
		});

		state.bound = true;
	}

	async function applyBsValue(control, bsValue) {
		const state = buildBridgeUi(control);
		if (!state || state.inSync || !bsValue) {
			return;
		}

		try {
			state.inSync = true;
			const adValue = await convertBsToAd(bsValue);
			if (adValue) {
				setControlValue(control, adValue);
				state.$bsInput.val(bsValue);
			}
		} catch (_error) {
			state.failed = true;
			showNativeAdOnly(control);
		} finally {
			state.inSync = false;
		}
	}

	function showNativeAdOnly(control) {
		const state = buildBridgeUi(control);
		if (!state) {
			return;
		}

		state.activeMode = "AD";
		state.$adInput.show();
		state.$bridge.hide();
	}

	async function syncControlDisplay(control) {
		const state = buildBridgeUi(control);
		if (!state || state.failed) {
			return;
		}

		const mode = await getCalendarMode();
		const adValue = normalizeDateString(
			typeof control.get_value === "function" ? control.get_value() : state.$adInput.val()
		);

		if (mode === "AD") {
			showNativeAdOnly(control);
			return;
		}

		await bindBsPicker(control);

		const bsValue = adValue ? await convertAdToBs(adValue) : "";
		if (bsValue) {
			state.$bsInput.val(bsValue);
		} else if (!adValue) {
			state.$bsInput.val("");
		}

		if (mode === "BS") {
			state.activeMode = "BS";
			state.$toggle.hide();
			state.$adInput.hide();
			state.$bridge.show();
			return;
		}

		state.$toggle.show();
		state.$toggle.text(state.activeMode === "BS" ? "Switch to AD" : "Switch to BS");
		state.$bridge.show();

		if (!state.toggleBound) {
			state.$toggle.on("click", async () => {
				state.activeMode = state.activeMode === "BS" ? "AD" : "BS";
				await syncControlDisplay(control);
			});
			state.toggleBound = true;
		}

		if (state.activeMode === "BS") {
			state.$adInput.hide();
			state.$bsInput.show();
		} else {
			state.$adInput.show();
			state.$bsInput.hide();
		}
	}

	function installControlDateOverride() {
		if (controlOverrideInstalled || !hasBridgeRuntime() || !frappe.ui || !frappe.ui.form || !frappe.ui.form.ControlDate) {
			return;
		}

		const proto = frappe.ui.form.ControlDate.prototype;
		if (!proto || proto.__nepaliBridgePatched) {
			controlOverrideInstalled = true;
			return;
		}

		const originalMakeInput = proto.make_input;
		const originalRefreshInput = proto.refresh_input;
		const originalSetFormattedInput = proto.set_formatted_input;

		proto.make_input = function (...args) {
			const result = originalMakeInput ? originalMakeInput.apply(this, args) : undefined;
			syncControlDisplay(this).catch(() => showNativeAdOnly(this));
			return result;
		};

		proto.refresh_input = function (...args) {
			const result = originalRefreshInput ? originalRefreshInput.apply(this, args) : undefined;
			syncControlDisplay(this).catch(() => showNativeAdOnly(this));
			return result;
		};

		proto.set_formatted_input = function (...args) {
			const result = originalSetFormattedInput ? originalSetFormattedInput.apply(this, args) : undefined;
			syncControlDisplay(this).catch(() => showNativeAdOnly(this));
			return result;
		};

		proto.__nepaliBridgePatched = true;
		controlOverrideInstalled = true;
	}

	function resetSettingsCache() {
		delete window.CALENDAR_MODE;
		delete window.NEPALI_CALENDAR_META;
		calendarModePromise = null;
		calendarMetaPromise = null;
	}

	if (hasBridgeRuntime()) {
		patchMonthLabels();
		installControlDateOverride();
	}

	return {
		applyCalendarMode,
		convertAdToBs,
		convertBsToAd,
		getCalendarMeta,
		getCalendarMode,
		installControlDateOverride,
		resetSettingsCache,
		setupLinkedField,
		syncAdToBs,
		syncBsToAd,
		syncChildAdToBs,
		syncChildBsToAd,
	};
})();
