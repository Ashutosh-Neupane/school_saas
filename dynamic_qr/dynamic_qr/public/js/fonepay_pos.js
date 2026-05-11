frappe.provide('erpnext.PointOfSale');

function setup_fonepay_override() {
    // Wait until Frappe has loaded the core POS classes
    if (!erpnext.PointOfSale || !erpnext.PointOfSale.Payment) {
        setTimeout(setup_fonepay_override, 100);
        return;
    }

    // Ensure we only patch once
    if (erpnext.PointOfSale.Payment.fonepay_patched) return;

    const OriginalPayment = erpnext.PointOfSale.Payment;

    erpnext.PointOfSale.Payment = class FonepayPayment extends OriginalPayment {
        static fonepay_patched = true;

        constructor(opts) {
            super(opts);
        }

        bind_events() {
            super.bind_events();
            const me = this;

            // Fetch the configured Mode of Payment for Fonepay
            frappe.db.get_single_value("Fonepay Settings", "payment_method").then(val => {
                me.fonepay_mop = val || "Fonepay";
            });

            // Unbind the original click handler and add our own
            this.$component.off("click", ".submit-order-btn");
            this.$component.on("click", ".submit-order-btn", () => {
                const doc = this.events.get_frm().doc;
                
                // Find if the user has allocated any amount to the Fonepay Mode of Payment
                const fonepay_payment = (doc.payments || []).find(p => p.mode_of_payment === me.fonepay_mop && p.amount > 0);

                if (fonepay_payment) {
                    // Intercept and open QR modal for the specific Fonepay amount
                    this.handle_fonepay_payment(doc, fonepay_payment.amount);
                } else {
                    // Normal flow
                    const paid_amount = doc.paid_amount;
                    const items = doc.items;

                    if (!items.length || (paid_amount == 0 && doc.additional_discount_percentage != 100)) {
                        const message = items.length ? __("You cannot submit the order without payment.") : __("You cannot submit empty order.");
                        frappe.show_alert({ message, indicator: "orange" });
                        return;
                    }

                    if (!this.validate_reqd_invoice_fields()) return;

                    this.events.submit_invoice();
                }
            });
        }

        handle_fonepay_payment(doc, amount) {
            const me = this;
            frappe.dom.freeze(__("Generating Fonepay QR..."));

            frappe.call({
                method: "dynamic_qr.api.generate_fonepay_qr",
                args: {
                    amount: amount,
                    remarks1: doc.name,
                    remarks2: "POS Order",
                    prn: doc.name + "-" + Date.now()
                },
                callback: function(r) {
                    frappe.dom.unfreeze();
                    if (r.message && r.message.success) {
                        me.show_fonepay_qr_modal(r.message);
                    } else {
                        frappe.msgprint(__("Failed to generate Fonepay QR: {0}", [r.message ? r.message.message : "Unknown Error"]));
                    }
                }
            });
        }

        show_fonepay_qr_modal(data) {
            const me = this;
            const dialog = new frappe.ui.Dialog({
                title: __("Scan QR with Fonepay"),
                fields: [
                    {
                        fieldtype: "HTML",
                        fieldname: "qr_html",
                        options: `
                            <div class="text-center">
                                <div id="fonepay-qr-container" style="padding: 20px; display: flex; justify-content: center;"></div>
                                <p class="text-muted" id="fonepay-status-text">${__("Waiting for payment confirmation...")}</p>
                                <div class="btn btn-primary btn-sm mt-3" id="check-status-btn">${__("Check Status Manually")}</div>
                            </div>
                        `
                    }
                ],
                primary_action_label: __("Close"),
                primary_action() {
                    dialog.hide();
                },
                on_hide() {
                    if (me.ws) {
                        console.log("Closing Fonepay WebSocket connection...");
                        me.ws.close();
                        me.ws = null;
                    }
                }
            });

            dialog.show();

            // Render QR Code
            const qr_container = dialog.get_field("qr_html").$wrapper.find("#fonepay-qr-container");
            const qr_message = data.qrMessage;
            
            const qr_url = `https://api.qrserver.com/v1/create-qr-code/?size=250x250&data=${encodeURIComponent(qr_message)}`;
            qr_container.html(`<img src="${qr_url}" alt="Fonepay QR" style="max-width: 100%; border: 1px solid #eee; border-radius: 8px;" />`);

            // WebSocket Connection
            const ws_url = data.thirdpartyQrWebSocketUrl;
            if (ws_url) {
                this.setup_fonepay_websocket(ws_url, dialog, data.prn);
            }

            // Manual Status Check
            dialog.$wrapper.find("#check-status-btn").on("click", () => {
                me.check_manual_status(data.prn, dialog);
            });
        }

        setup_fonepay_websocket(url, dialog, prn) {
            const me = this;
            try {
                const ws = new WebSocket(url);
                this.ws = ws;

                ws.onmessage = function(event) {
                    const data = JSON.parse(event.data);
                    console.log("Fonepay WS Message:", data);
                    
                    if (data.transactionStatus) {
                        const status = JSON.parse(data.transactionStatus);
                        if (status.paymentSuccess === true) {
                            me.on_payment_success(dialog);
                        } else if (status.message === "VERIFIED") {
                            dialog.$wrapper.find("#fonepay-status-text").text(__("QR Scanned. Processing..."));
                            frappe.show_alert({ message: __("QR Scanned. Processing..."), indicator: "blue" });
                        }
                    }
                };

                ws.onerror = function(err) {
                    console.error("Fonepay WebSocket Error:", err);
                };

                ws.onclose = function() {
                    console.log("Fonepay WebSocket Closed");
                };
            } catch (e) {
                console.error("Failed to establish WebSocket connection:", e);
            }
        }

        on_payment_success(dialog) {
            const me = this;
            frappe.show_alert({ message: __("Payment Successful!"), indicator: "green" });
            
            // Ensure the amount is set correctly in the POS Invoice
            const doc = me.events.get_frm().doc;
            const fonepay_payment = doc.payments.find(p => p.mode_of_payment === me.fonepay_mop);
            if (fonepay_payment) {
                frappe.model.set_value(fonepay_payment.doctype, fonepay_payment.name, "amount", doc.paid_amount);
            }

            // Visual feedback in the modal
            const status_text = dialog.$wrapper.find("#fonepay-status-text");
            status_text.html(`<b style="color: var(--green-600);">${__("Payment Verified Successfully!")}</b>`);
            dialog.$wrapper.find("#check-status-btn").hide();

            setTimeout(() => {
                dialog.hide();
                // Submit the invoice
                me.events.submit_invoice();
            }, 1000);
        }

        check_manual_status(prn, dialog) {
            const me = this;
            const $btn = dialog.$wrapper.find("#check-status-btn");
            const original_text = $btn.text();

            $btn.prop("disabled", true).text(__("Checking..."));

            frappe.call({
                method: "dynamic_qr.api.check_qr_status",
                args: { prn: prn },
                callback: function(r) {
                    $btn.prop("disabled", false).text(original_text);
                    if (r.message && r.message.paymentStatus === "success") {
                        me.on_payment_success(dialog);
                    } else {
                        frappe.show_alert({ message: __("Payment still pending..."), indicator: "orange" });
                    }
                },
                error: function() {
                    $btn.prop("disabled", false).text(original_text);
                }
            });
        }
    };
}

setup_fonepay_override();
