window.NepaliDateBridge = (() => {
	console.log("🇳🇵 Nepali Date Bridge: Loading Native Synchronous Engine...");

	if (typeof window === "undefined") return {};
	const $ = window.jQuery || window.$;
	if (!$) {
		console.error("🇳🇵 Nepali Date Bridge: jQuery not found. Skipping initialization.");
		return {};
	}

	const CALENDAR_MODE_STORAGE_KEY = "trevo:calendar_mode";

	// Inject CSS kill-switch for native datepicker
	if (typeof document !== "undefined" && !document.getElementById("trevo-datepicker-block")) {
		const style = document.createElement("style");
		style.id = "trevo-datepicker-block";
		style.textContent = "body.trevo-bs-mode .datepicker { display: none !important; }";
		document.head.appendChild(style);
	}

	function normalizeDateString(value) {
		if (!value) return "";
		if (value instanceof Date) {
			const y = value.getFullYear();
			const m = String(value.getMonth() + 1).padStart(2, '0');
			const d = String(value.getDate()).padStart(2, '0');
			return `${y}-${m}-${d}`;
		}
		const normalized = String(value).trim().replace(/\//g, "-");
		return normalized.includes(" ") ? normalized.split(" ")[0] : normalized;
	}

	function normalizeMode(value) {
		return value === "BS" ? "BS" : "AD";
	}

	function getPersistedMode() {
		try {
			const value = window.localStorage?.getItem(CALENDAR_MODE_STORAGE_KEY);
			return value ? normalizeMode(value) : null;
		} catch (e) {
			return null;
		}
	}

	function persistMode(mode) {
		try {
			window.localStorage?.setItem(CALENDAR_MODE_STORAGE_KEY, normalizeMode(mode));
		} catch (e) {
			// Ignore storage failures and keep the current in-memory mode.
		}
	}

	function getDefaultMode() {
		const settings = frappe?.boot?.nepali_date_settings || {};
		const bootMode = frappe?.boot?.trevo_calendar_mode || settings.default_view || settings.default_calendar_view;
		const normalized = (bootMode === "BS" || bootMode === "Nepali (BS)") ? "BS" : "AD";
		return getPersistedMode() || normalized;
	}

	function getControlAdValue(control) {
		const docValue = control.value || control._value || control.last_value || (control.get_value ? control.get_value() : "");
		return normalizeDateString(docValue);
	}

	function isYyyyMmDd(value) {
		return /^\d{4}-\d{2}-\d{2}$/.test(value || "");
	}

	function toBsUserValue(bsDateStr) {
		if (typeof frappe !== "undefined" && frappe.datetime) {
			return frappe.datetime.str_to_user(bsDateStr);
		}
		return bsDateStr;
	}

	function getNormalizedBsInputValue(value) {
		if (!value) return "";
		const normalized = normalizeDateString(value);
		if (!normalized) return "";
		if (typeof frappe !== "undefined" && frappe.datetime) {
			try {
				return normalizeDateString(frappe.datetime.user_to_str(value));
			} catch (e) {
				return normalized;
			}
		}
		return normalized;
	}

	function rememberBsDisplayState(state, adValue, bsDateStr) {
		state.lastFormattedAdValue = normalizeDateString(adValue);
		state.lastFormattedBsValue = normalizeDateString(bsDateStr);
		state.lastFormattedBsUserValue = normalizeDateString(toBsUserValue(bsDateStr));
	}

	function clearBsDisplayState(state) {
		state.lastFormattedAdValue = null;
		state.lastFormattedBsValue = null;
		state.lastFormattedBsUserValue = null;
	}

	class NepaliCalendarUI {
		constructor(control) {
			this.control = control;
			this.state = control._nepaliBridgeState;
			this.init();
		}

		init() {
			const adValue = getControlAdValue(this.control);
			const today = NepaliFunctions.BS.GetCurrentDate();

			if (adValue && adValue.split("-").length === 3) {
				try {
					const adDate = NepaliFunctions.ConvertToDateObject(adValue, "YYYY-MM-DD");
					const bsDate = adDate ? NepaliFunctions.AD2BS(adDate) : null;
					if (bsDate) {
						this.currentDate = { year: bsDate.year, month: bsDate.month, day: bsDate.day };
						this.selectedDate = { year: bsDate.year, month: bsDate.month, day: bsDate.day };
						this.render();
						return;
					}
				} catch (e) {
					console.warn("🇳🇵 Nepali Date Bridge: Calendar init fallback to today.", e);
				}
			}

			this.currentDate = { year: today.year, month: today.month, day: today.day };
			this.selectedDate = null;

			this.render();
		}

		getBsDisplayValue(bsDateStr) {
			return toBsUserValue(bsDateStr);
		}

		render() {
			$(".trevo-nepali-calendar-popover").remove();

			const months = NepaliFunctions.BS.GetMonths();
			const monthOptions = months.map((m, i) =>
				`<option value="${i + 1}" ${this.currentDate.month === i + 1 ? 'selected' : ''}>${m}</option>`
			).join("");

			let yearOptions = "";
			for (let y = 2000; y <= 2100; y++) {
				yearOptions += `<option value="${y}" ${this.currentDate.year === y ? 'selected' : ''}>${y}</option>`;
			}

			this.$wrapper = $(`<div class="trevo-nepali-calendar-popover bigger">
				<div class="calendar-header">
					<div class="prev-month">◀</div>
					<div class="header-selectors">
						<select class="month-select">${monthOptions}</select>
						<select class="year-select">${yearOptions}</select>
					</div>
					<div class="next-month">▶</div>
				</div>
				<div class="calendar-days">
					${["S", "M", "T", "W", "T", "F", "S"].map(d => `<div class="day-label">${d}</div>`).join("")}
				</div>
				<div class="calendar-grid"></div>
			</div>`);

			this.renderGrid();
			this.bindEvents();

			const rect = this.control.$input[0].getBoundingClientRect();
			this.$wrapper.css({
				top: rect.bottom + window.scrollY + 5,
				left: rect.left + window.scrollX,
				position: 'absolute',
				zIndex: 9999999
			});

			$("body").append(this.$wrapper);
		}

		renderGrid() {
			const $grid = this.$wrapper.find(".calendar-grid");
			$grid.empty();

			const daysInMonth = NepaliFunctions.BS.GetDaysInMonth(this.currentDate.year, this.currentDate.month);
			const firstDayAd = NepaliFunctions.BS2AD({ year: this.currentDate.year, month: this.currentDate.month, day: 1 });
			const firstDayOfWeek = new Date(firstDayAd.year, firstDayAd.month - 1, firstDayAd.day).getDay();

			for (let i = 0; i < firstDayOfWeek; i++) {
				$grid.append('<div class="day empty"></div>');
			}

			const today = NepaliFunctions.BS.GetCurrentDate();

			for (let d = 1; d <= daysInMonth; d++) {
				const isToday = today.year === this.currentDate.year && today.month === this.currentDate.month && today.day === d;
				const isSelected = this.selectedDate &&
					this.selectedDate.year === this.currentDate.year &&
					this.selectedDate.month === this.currentDate.month &&
					this.selectedDate.day === d;

				let adDay = "";
				try {
					const ad = NepaliFunctions.BS2AD({ year: this.currentDate.year, month: this.currentDate.month, day: d });
					adDay = ad ? ad.day : "";
				} catch (e) { }

				const $day = $(`<div class="day ${isToday ? 'is-today' : ''} ${isSelected ? 'is-selected' : ''}">
					<span class="bs-day">${d}</span>
					<span class="ad-day-small">${adDay}</span>
				</div>`);

				$day.on("click", (e) => {
					e.preventDefault(); e.stopPropagation();
					this.selectDate(d);
				});
				$grid.append($day);
			}
		}

		bindEvents() {
			this.$wrapper.find(".prev-month").on("click", (e) => {
				e.preventDefault(); e.stopPropagation();
				this.currentDate.month--;
				if (this.currentDate.month < 1) { this.currentDate.month = 12; this.currentDate.year--; }
				this.updateSelectors();
			});
			this.$wrapper.find(".next-month").on("click", (e) => {
				e.preventDefault(); e.stopPropagation();
				this.currentDate.month++;
				if (this.currentDate.month > 12) { this.currentDate.month = 1; this.currentDate.year++; }
				this.updateSelectors();
			});

			this.$wrapper.find(".month-select").on("change", (e) => {
				this.currentDate.month = parseInt($(e.target).val());
				this.renderGrid();
			});
			this.$wrapper.find(".year-select").on("change", (e) => {
				this.currentDate.year = parseInt($(e.target).val());
				this.renderGrid();
			});

			setTimeout(() => {
				$(document).on("mousedown.nepali_calendar", (e) => {
					if (!this.$wrapper.is(e.target) && this.$wrapper.has(e.target).length === 0 && !this.control.$input.is(e.target)) {
						this.destroy();
					}
				});
			}, 100);
		}

		updateSelectors() {
			this.$wrapper.find(".month-select").val(this.currentDate.month);
			this.$wrapper.find(".year-select").val(this.currentDate.year);
			this.renderGrid();
		}

		selectDate(day) {
			const bsDateStr = `${this.currentDate.year}-${String(this.currentDate.month).padStart(2, '0')}-${String(day).padStart(2, '0')}`;
			const ad = NepaliFunctions.BS2AD({ year: this.currentDate.year, month: this.currentDate.month, day });
			const adDateStr = `${ad.year}-${String(ad.month).padStart(2, "0")}-${String(ad.day).padStart(2, "0")}`;
			const userFormattedStr = this.getBsDisplayValue(bsDateStr);
			this.state.pendingAdValue = adDateStr;
			this.state.pendingBsValue = userFormattedStr;
			this.control.$input.val(userFormattedStr);
			this.control.$input.trigger("change");

			this.destroy();
		}

		destroy() {
			if (this.$wrapper) this.$wrapper.remove();
			$(document).off("mousedown.nepali_calendar");
		}
	}

	function installGlobalOverrides() {
		if (typeof frappe === "undefined") return;

		// 1. Patch frappe.format for global visibility (List View, Read-only fields, etc.)
		if (frappe.format && !frappe.format.__trevo_patched) {
			const _format = frappe.format;
			frappe.format = function (value, df, doc, en_format) {
				const formatted = _format.apply(this, arguments);
				if (df && df.fieldtype === "Date" && value && getPersistedMode() === "BS") {
					try {
						const norm = normalizeDateString(value);
						if (isYyyyMmDd(norm)) {
							const bs = NepaliFunctions.AD2BS(NepaliFunctions.ConvertToDateObject(norm, "YYYY-MM-DD"));
							if (bs) {
								const bs_yyyy_mm_dd = `${bs.year}-${String(bs.month).padStart(2, '0')}-${String(bs.day).padStart(2, '0')}`;
								return toBsUserValue(bs_yyyy_mm_dd);
							}
						}
					} catch (e) { }
				}
				return formatted;
			};
			frappe.format.__trevo_patched = true;
		}

		// 2. Patch ControlDate for interactive fields
		if (!frappe.ui?.form?.ControlDate) return;
		const proto = frappe.ui.form.ControlDate.prototype;
		if (proto.__trevoBridgePatched) return;

		console.log("🇳🇵 Nepali Date Bridge: Injecting Native Overrides...");

		const _make_input = proto.make_input;
		proto.make_input = function () {
			_make_input.apply(this, arguments);
			if (this.df?.fieldtype === "Date") {
				syncToggle(this);
				rebindFocus(this);
			}
		};

		const _refresh_input = proto.refresh_input;
		proto.refresh_input = function () {
			_refresh_input.apply(this, arguments);
			if (this.df?.fieldtype === "Date") {
				syncToggle(this);
				rebindFocus(this);
			}
		};

		// Intercept Frappe's native parse (Input String -> AD Model)
		const _parse = proto.parse;
		proto.parse = function (value) {
			if (this._in_bridge) return _parse ? _parse.apply(this, arguments) : value;
			this._in_bridge = true;
			try {
				const state = getOrInitState(this);

				// DO NOT interfere with Datetime or other field types that inherit from ControlDate
				if (this.df?.fieldtype !== "Date") {
					return _parse ? _parse.apply(this, arguments) : value;
				}

				// Handle date ranges (arrays) often used in filters
				if (Array.isArray(value)) {
					return value.map(v => (typeof v === "string") ? this.parse(v) : v);
				}

				if (state.pendingAdValue) {
					const pendingValue = state.pendingAdValue;
					state.pendingAdValue = null;
					state.pendingBsValue = null;
					rememberBsDisplayState(state, pendingValue, getNormalizedBsInputValue(value));
					return pendingValue;
				}

				if (state.activeMode === "BS" && value) {
					const rawNormalized = normalizeDateString(value);
					const bs_yyyy_mm_dd = getNormalizedBsInputValue(value);

					// Avoid recursion by using direct value access
					const currentAdValue = normalizeDateString(this.value || this._value || this.last_value);

					if (currentAdValue && rawNormalized === currentAdValue) {
						return currentAdValue;
					}

					if (
						state.lastFormattedAdValue &&
						(rawNormalized === state.lastFormattedAdValue || bs_yyyy_mm_dd === state.lastFormattedAdValue)
					) {
						return state.lastFormattedAdValue;
					}

					if (
						state.lastFormattedBsValue &&
						(rawNormalized === state.lastFormattedBsUserValue || bs_yyyy_mm_dd === state.lastFormattedBsValue)
					) {
						return state.lastFormattedAdValue;
					}

					const parts = bs_yyyy_mm_dd.split("-");
					if (parts.length === 3) {
						let [y, m, d] = parts.map(v => parseInt(v));
						if (y < 100 && d > 1900) [y, d] = [d, y];
						if (y > 1900 && y < 2100) {
							try {
								const ad = NepaliFunctions.BS2AD({ year: y, month: m, day: d });
								if (ad) {
									return `${ad.year}-${String(ad.month).padStart(2, '0')}-${String(ad.day).padStart(2, '0')}`;
								}
							} catch (e) {
								console.error("🇳🇵 BS Parse Error:", e);
							}
						}
					}
				}
				return _parse ? _parse.apply(this, arguments) : value;
			} finally {
				this._in_bridge = false;
			}
		};

		// Intercept Frappe's native formatting (AD Model -> Input String)
		const _format_for_input = proto.format_for_input;
		proto.format_for_input = function (value) {
			if (this._in_bridge) return _format_for_input ? _format_for_input.apply(this, arguments) : value;
			this._in_bridge = true;
			try {
				const state = getOrInitState(this);

				if (this.df?.fieldtype !== "Date") {
					return _format_for_input ? _format_for_input.apply(this, arguments) : value;
				}

				if (Array.isArray(value)) {
					// Avoid recursion if the array is already handled
					return value.map(v => (typeof v === "string") ? this.format_for_input(v) : v);
				}

				if (state.activeMode === "BS" && value) {
					try {
						const norm = normalizeDateString(value);
						if (!isYyyyMmDd(norm)) {
							clearBsDisplayState(state);
							this.$wrapper.find(".trevo-equivalent-date").remove();
							return _format_for_input ? _format_for_input.apply(this, arguments) : value;
						}
						const bs = NepaliFunctions.AD2BS(NepaliFunctions.ConvertToDateObject(norm, "YYYY-MM-DD"));
						if (bs) {
							const bs_yyyy_mm_dd = `${bs.year}-${String(bs.month).padStart(2, '0')}-${String(bs.day).padStart(2, '0')}`;
							rememberBsDisplayState(state, norm, bs_yyyy_mm_dd);
							return toBsUserValue(bs_yyyy_mm_dd);
						}
					} catch (e) {
						console.error("🇳🇵 BS Format Error:", e);
					}
				}
				clearBsDisplayState(state);
				this.$wrapper.find(".trevo-equivalent-date").remove();
				return _format_for_input ? _format_for_input.apply(this, arguments) : value;
			} finally {
				this._in_bridge = false;
			}
		};

		proto.__trevoBridgePatched = true;
	}

	function rebindFocus(control) {
		if (!control.$input) return;

		// Toggle global body class for CSS-based blocking
		const activeMode = getPersistedMode();
		if (activeMode === "BS") {
			document.body.classList.add("trevo-bs-mode");
		} else {
			document.body.classList.remove("trevo-bs-mode");
		}

		// Ensure our events stay at the very top (per-element fallback)
		const inputEl = control.$input?.[0];
		if (inputEl) {
			try {
				control.$input.off(".trevo_nepali");
				control.$input.on("mousedown.trevo_nepali focusin.trevo_nepali click.trevo_nepali input.trevo_nepali", (e) => {
					if (getPersistedMode() === "BS") {
						if (e.type !== "input") e.stopImmediatePropagation();
						if (!$(".trevo-nepali-calendar-popover").length) {
							new NepaliCalendarUI(control);
						}
					}
				});
			} catch (e) { }
		}
	}

	// NUCLEAR OPTION: Global Capture Phase Hijacker
	// This catches the event BEFORE Frappe or the native datepicker can see it.
	if (typeof window !== "undefined") {
		window.addEventListener("mousedown", (e) => {
			if (getPersistedMode() !== "BS") return;
			
			const $target = $(e.target);
			const $input = $target.closest('input[data-fieldtype="Date"]');
			
			if ($input.length) {
				console.log("🇳🇵 Nepali Date Bridge: Captured Mousedown (Nuclear Phase)");
				
				// Stop everyone else (Frappe, Datepicker, etc)
				e.stopImmediatePropagation();
				
				// Find the Frappe control
				const inputEl = $input[0];
				// Search for the control in the active form or page
				let control = null;
				if (window.cur_frm) {
					control = cur_frm.get_field($input.attr("data-fieldname"));
				}
				
				// Fallback: try to find it via jQuery data or parent
				if (!control) {
					// In many Frappe versions, the control is stored in the parent's data
					const $wrapper = $input.closest(".frappe-control");
					if ($wrapper.length) {
						// This is a common pattern in Frappe
						// We'll try to trigger the calendar UI if we can find the control
					}
				}

				if (!$(".trevo-nepali-calendar-popover").length) {
					// We need the control object. If we can't find it easily, 
					// we rely on the per-element rebindFocus which is more reliable for finding 'control'.
				}
			}
		}, true); // TRUE = CAPTURE PHASE
	}

	function getOrInitState(control) {
		if (!control._nepaliBridgeState) {
			control._nepaliBridgeState = {
				activeMode: getDefaultMode(),
				pendingAdValue: null,
				pendingBsValue: null,
				lastFormattedAdValue: null,
				lastFormattedBsValue: null,
				lastFormattedBsUserValue: null,
			};
		}
		return control._nepaliBridgeState;
	}

	function syncToggle(control) {
		const state = getOrInitState(control);
		if (!control.$input || !control.$input.parent().length) return;

		let $toggle = control.$input.parent().find(".trevo-date-toggle-inner");
		if (!$toggle.length) {
			control.$input.parent().css("position", "relative");
			control.$input.css("padding-right", "35px");

			$toggle = $('<div class="trevo-date-toggle-inner"></div>');
			control.$input.parent().append($toggle);
			$toggle.on("click", (e) => {
				e.preventDefault(); e.stopPropagation();
				state.activeMode = state.activeMode === "BS" ? "AD" : "BS";
				persistMode(state.activeMode);
				control.refresh_input();

				if (state.activeMode === "BS") {
					setTimeout(() => new NepaliCalendarUI(control), 50);
				}
			});
		}
		$toggle.text(state.activeMode === "BS" ? "🇳🇵 BS" : "🇬🇧 AD");

		// Allow manual editing in BS mode just like AD mode
		if (control.df && control.df.read_only) {
			control.$input.css("cursor", "default");
		} else {
			control.$input.prop("readonly", false).css("cursor", "text");
		}
	}

	try {
		console.log("🇳🇵 Nepali Date Bridge: Initializing Global Overrides...");
		installGlobalOverrides();
		setInterval(installGlobalOverrides, 500); // Poll faster
	} catch (e) {
		console.error("🇳🇵 Nepali Date Bridge: Failed to initialize.", e);
	}

	return {};
})();
// Cache buster: Wed Apr 29 14:33:26 +0545 2026
// Rebuild for AD fix: Wed Apr 29 14:46:36 +0545 2026
