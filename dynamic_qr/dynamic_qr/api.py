import frappe
import hmac
import hashlib
import requests
import json
import time
from frappe import _

@frappe.whitelist()
def generate_fonepay_qr(amount, remarks1, remarks2, sales_invoice=None, tax_amount=0, tax_refund=0):
    """
    Generates Fonepay Dynamic QR data.
    """
    settings = frappe.get_single("Fonepay Settings")
    if not settings.merchant_code:
        frappe.throw(_("Please configure Fonepay Settings first."))

    # Generate PRN: Sales Invoice Name + Datetime in milliseconds
    timestamp_ms = int(round(time.time() * 1000))
    if sales_invoice:
        prn = f"{sales_invoice}-{timestamp_ms}"
    else:
        # Fallback if no sales invoice is provided
        prn = f"QR-{timestamp_ms}"

    url_base = settings.live_url if settings.is_live else settings.dev_url
    url = f"{url_base}/merchant/merchantDetailsForThirdParty/thirdPartyDynamicQrDownload"
    
    # Message for HMAC
    if tax_amount > 0 or tax_refund > 0:
        message = f"{amount},{prn},{settings.merchant_code},{remarks1},{remarks2},{tax_amount},{tax_refund}"
    else:
        message = f"{amount},{prn},{settings.merchant_code},{remarks1},{remarks2}"
    
    secret_key = settings.get_password("secret_key")
    data_validation = generate_hmac_sha512(secret_key, message)
    
    payload = {
        "amount": str(amount),
        "remarks1": remarks1,
        "remarks2": remarks2,
        "prn": prn,
        "merchantCode": settings.merchant_code,
        "dataValidation": data_validation,
        "username": settings.username,
        "password": settings.get_password("password")
    }
    
    if tax_amount > 0:
        payload["taxAmount"] = str(tax_amount)
    if tax_refund > 0:
        payload["taxRefund"] = str(tax_refund)

    try:
        response = requests.post(url, json=payload, headers={"Content-Type": "application/json"}, verify=False)
        
        try:
            response_data = response.json()
        except Exception:
            frappe.log_error(f"Fonepay API returned non-JSON response. Status: {response.status_code}. Body: {response.text}", "Fonepay Integration Error")
            frappe.throw(_("Fonepay server is currently unavailable (Status {0}). Please try again later.").format(response.status_code))
        
        if response_data.get("success"):
            # Create a transaction record
            doc = frappe.get_doc({
                "doctype": "Fonepay Transaction",
                "amount": amount,
                "prn": prn,
                "remarks1": remarks1,
                "remarks2": remarks2,
                "sales_invoice": sales_invoice,
                "status": "Pending",
                "qr_message": response_data.get("qrMessage"),
                "ws_url": response_data.get("thirdpartyQrWebSocketUrl"),
                "tax_amount": tax_amount,
                "tax_refund": tax_refund
            })
            doc.insert(ignore_permissions=True)
            return response_data
        else:
            frappe.log_error(f"Fonepay QR Generation Failed: {response.text}", "Fonepay Integration")
            return response_data
            
    except frappe.exceptions.ValidationError:
        raise
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Fonepay Integration Error")
        frappe.throw(_("Failed to communicate with Fonepay server."))

@frappe.whitelist()
def check_qr_status(prn):
    """
    Checks the status of a Fonepay QR request.
    """
    settings = frappe.get_single("Fonepay Settings")
    url_base = settings.live_url if settings.is_live else settings.dev_url
    url = f"{url_base}/merchant/merchantDetailsForThirdParty/thirdPartyDynamicQrGetStatus"
    
    message = f"{prn},{settings.merchant_code}"
    secret_key = settings.get_password("secret_key")
    data_validation = generate_hmac_sha512(secret_key, message)
    
    payload = {
        "prn": prn,
        "merchantCode": settings.merchant_code,
        "dataValidation": data_validation,
        "username": settings.username,
        "password": settings.get_password("password")
    }
    
    try:
        response = requests.post(url, json=payload, headers={"Content-Type": "application/json"}, verify=False)
        
        try:
            response_data = response.json()
        except Exception:
            return {"success": False, "message": f"Fonepay server is currently unavailable (Status {response.status_code})."}
        
        # Update transaction record
        if frappe.db.exists("Fonepay Transaction", {"prn": prn}):
            doc = frappe.get_doc("Fonepay Transaction", {"prn": prn})
            prev_status = doc.status
            
            if response_data.get("paymentStatus"):
                status_map = {
                    "success": "Success",
                    "failed": "Failed",
                    "pending": "Pending"
                }
                new_status = status_map.get(response_data.get("paymentStatus"), "Pending")
                doc.status = new_status
                doc.fonepay_trace_id = response_data.get("fonepayTraceId")
                doc.payment_status = response_data.get("paymentStatus")
                doc.save(ignore_permissions=True)
                
                # Update linked Sales Invoice if it exists and status is success
                if doc.sales_invoice and doc.fonepay_trace_id and new_status == "Success":
                    frappe.db.set_value("Sales Invoice", doc.sales_invoice, "fonepay_trace_id", doc.fonepay_trace_id)
                
                # Removed redundant Payment Entry creation. 
                # POS Invoice handles its own accounting when submitted.
        
        return response_data
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Fonepay Status Check Error")
        return {"success": False, "message": str(e)}

@frappe.whitelist()
def post_tax_refund(fonepay_trace_id, prn, invoice_number, invoice_date, amount):
    """
    Posts tax refund information to Fonepay/IRD.
    """
    settings = frappe.get_single("Fonepay Settings")
    url_base = settings.live_url if settings.is_live else settings.dev_url
    url = f"{url_base}/merchant/merchantDetailsForThirdParty/thirdPartyPostTaxRefund"
    
    # Message: fonepayTraceId,merchantPRN,invoiceNumber,invoiceDate,transactionAmount,merchantCode
    message = f"{fonepay_trace_id},{prn},{invoice_number},{invoice_date},{amount},{settings.merchant_code}"
    secret_key = settings.get_password("secret_key")
    data_validation = generate_hmac_sha512(secret_key, message)
    
    payload = {
        "fonepayTraceId": str(fonepay_trace_id),
        "merchantPRN": prn,
        "invoiceNumber": invoice_number,
        "invoiceDate": invoice_date,
        "transactionAmount": str(amount),
        "merchantCode": settings.merchant_code,
        "dataValidation": data_validation,
        "username": settings.username,
        "password": settings.get_password("password")
    }
    
    try:
        response = requests.post(url, json=payload, headers={"Content-Type": "application/json"}, verify=False)
        response_data = response.json()
        
        if response_data.get("success"):
            if frappe.db.exists("Fonepay Transaction", {"prn": prn}):
                doc = frappe.get_doc("Fonepay Transaction", {"prn": prn})
                doc.invoice_number = invoice_number
                doc.invoice_date = invoice_date
                doc.save(ignore_permissions=True)
                
        return response_data
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Fonepay Tax Refund Error")
        return {"success": False, "message": str(e)}

def generate_hmac_sha512(key, message):
    byte_key = bytes(key, 'UTF-8')
    message_bytes = bytes(message, 'UTF-8')
    return hmac.new(byte_key, message_bytes, hashlib.sha512).hexdigest().lower()
