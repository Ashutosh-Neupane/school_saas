# Dynamic QR Integration (Fonepay)

This Frappe application provides a robust integration with Fonepay's Merchant Integration for generating and verifying dynamic QR codes.

## Features

- **Dynamic QR Generation**: Generate QR codes for specific amounts with unique PRNs.
- **Sales Invoice Integration**: Automatically links transactions to Sales Invoices and updates them with Fonepay Trace IDs.
- **Real-time Status Polling**: Methods to check payment status and update internal records.
- **Tax Refund Support**: Logic to post mandatory IRD information for tax-inclusive transactions.
- **Secure Credential Management**: Encrypted storage for Merchant Code, Username, Password, and Secret Keys.

## DocTypes

### 1. Fonepay Settings (Singleton)
Stores global configuration for the Fonepay API.
- **Merchant Code**: Unique identifier provided by Fonepay.
- **Username/Password**: API credentials.
- **Secret Key**: Used for HMAC-SHA512 data validation.
- **Is Live**: Toggle between Dev and Live URLs.

### 2. Fonepay Transaction
Logs every QR request and its lifecycle.
- **PRN**: Unique Product Reference Number (linked to Sales Invoice).
- **Amount**: Transaction value.
- **Status**: Pending, Success, Failed, or Verified.
- **Sales Invoice**: Link to the Frappe Sales Invoice.
- **Fonepay Trace ID**: The transaction ID returned by Fonepay upon success.

## Core Functions (`api.py`)

### `generate_fonepay_qr`
Generates the QR message by communicating with Fonepay's `thirdPartyDynamicQrDownload` endpoint.
- **PRN Generation**: The PRN is constructed as `[Sales Invoice Name]-[Timestamp in Milliseconds]`. This ensures uniqueness even for retried payments on the same invoice.
- **Request Payload**: Includes amount, remarks, PRN, and a `dataValidation` token.

### `check_qr_status`
Polls the Fonepay server to verify if a payment has been completed.
- **Automatic Updates**: If the payment is successful, it updates the `Fonepay Transaction` status and sets the `fonepay_trace_id` in the linked **Sales Invoice**.

## HMAC-SHA512 Encryption Logic

Fonepay requires a `dataValidation` token for every request to ensure data integrity. This token is an HMAC-SHA512 hash generated using your **Secret Key**.

### 1. QR Generation Signature
**Message Format**: `AMOUNT,PRN,MERCHANT-CODE,REMARKS1,REMARKS2`
- Values are separated by commas.
- If tax is included: `AMOUNT,PRN,MERCHANT-CODE,REMARKS1,REMARKS2,TAXAMOUNT,TAXREFUND`.

### 2. Status Check Signature
**Message Format**: `PRN,MERCHANT-CODE`

### 3. Tax Refund Signature
**Message Format**: `fonepayTraceId,merchantPRN,invoiceNumber,invoiceDate,transactionAmount,merchantCode`

### Implementation in Python:
```python
def generate_hmac_sha512(key, message):
    byte_key = bytes(key, 'UTF-8')
    message_bytes = bytes(message, 'UTF-8')
    return hmac.new(byte_key, message_bytes, hashlib.sha512).hexdigest().lower()
```

## Installation & Setup

1. **Install App**: `bench get-app dynamic_qr` and `bench install-app dynamic_qr`.
2. **Configure Settings**: Navigate to **Fonepay Settings** and enter your credentials.
3. **Custom Fields**: The app automatically adds a `fonepay_trace_id` field to the **Sales Invoice** via fixtures.

## Usage Example

```python
# Calling from Python
from dynamic_qr.dynamic_qr.api import generate_fonepay_qr

response = generate_fonepay_qr(
    amount=150.50,
    remarks1="Order #001",
    remarks2="Table 5",
    sales_invoice="ACC-SINV-2024-00001"
)
```

## Troubleshooting (502 Errors)
If you encounter a `502 Bad Gateway` error in **Test Mode**, it usually indicates that the Fonepay Dev Server is down or its SSL certificate has expired. Check the server status with:
`curl -Ik https://dev-merchantapi.fonepay.com/api`
