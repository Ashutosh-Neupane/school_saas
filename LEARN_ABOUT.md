# Learn About Frappe, ERPNext, and `denimnation_ecommerce`

This note is a focused learning map for integrating `denimnation_ecommerce` with Frappe and ERPNext.

## 1. Frappe Basics to Learn

### DocTypes
- A DocType is the main data model in Frappe.
- Single DocTypes store one configuration record, like `Ecommerce Settings`.
- Normal DocTypes store many records, like `Cart`, `Wishlist`, `Delivery Location`, and `Sales Order`.

### Child Tables
- Child tables hold rows inside a parent document.
- Examples in this app:
  - `Cart.item_table`
  - `Sales Order.custom_payments_table`
  - `Ecommerce Settings.search_synonyms`
  - `Ecommerce Settings.bogo_rules`

### Whitelisted API Methods
- Public/backend API entry points live in [`api.py`](/Users/ashutoshneupane/Desktop/School_saas/denimnation_ecommerce/denimnation_ecommerce/api.py).
- `@frappe.whitelist(allow_guest=True)` means frontend can call the method without login.
- `@standard_api_response` wraps responses into a consistent shape.

### Hooks
- Hooks define how the app plugs into Frappe Desk and framework events.
- Important examples for this app:
  - app tile registration
  - app home route
  - cache invalidation hooks
  - scheduled jobs

### Caching
- Frappe uses Redis-backed cache helpers.
- This app uses cache for product/site config/homepage responses.
- Learn when to cache and when to invalidate.

## 2. ERPNext Commerce Concepts to Learn

### Cart vs Order
- Cart is temporary shopping intent.
- `Sales Order` is the operational commitment.
- In this app, cart should stay soft and stock gets reserved only after order placement.

### Checkout Calculation
- Learn how totals are built from:
  - item subtotal
  - BOGO discounts
  - promo coupon discount
  - loyalty redemption
  - delivery charge

### Dynamic Settings
- Frontend behavior should come from backend settings, not hardcoded values.
- In this app, dynamic feature flags include:
  - guest checkout
  - coupons
  - delivery charges
  - loyalty
  - BOGO
  - allowed payment methods
  - allowed delivery types

## 3. Scheduler and Background Jobs

You specifically asked about scheduler for sending mail.

### What Scheduler Does
- Frappe scheduler runs background jobs automatically.
- Typical uses:
  - send abandoned cart emails
  - clear expired reservations
  - sync stock summaries
  - generate nightly reports

### How to Use It
- Put the job in `hooks.py` under scheduler events.
- Write the actual logic in a Python function.
- Keep scheduler jobs idempotent so reruns are safe.

### For Email Sending in This App
- OTP responses still return OTP in dev mode.
- Production direction should be:
  - generate a 6-digit OTP
  - store it temporarily in cache/database
  - send it through `frappe.sendmail()`
  - never return the OTP in API response outside dev/test

### Good Scheduler Use Cases for `denimnation_ecommerce`
- abandoned cart recovery mail
- low-stock digest mail to store managers
- nightly health check
- coupon expiry cleanup
- future checkout-hold cleanup if you ever add short reservations

## 4. Accounting Concepts to Learn in ERPNext

### Journal Entry
- A Journal Entry is a manual accounting document used to move balances between accounts.
- Use it when you need a direct accounting adjustment outside a sales/purchase flow.

### Sales Invoice
- This is the main revenue recognition document.
- It impacts receivables, income, taxes, and sometimes POS cash/bank.

### Payment Entry
- Used to record or reconcile incoming/outgoing payments.
- Often used for bank receipt, advance allocation, or settlement clearing.

### Clearing Account
- A temporary holding account.
- In your courier settlement flow, this is useful when the courier collected the cash but has not remitted it yet.

## 5. Stock Concepts to Learn in ERPNext

### Stock Ledger
- Tracks physical quantity/value movement.
- It changes when stock actually moves.

### Stock Entry
- Used for internal stock operations:
  - material transfer
  - repack
  - manufacture
  - issue/receipt

### Delivery Note
- This is the ecommerce dispatch event.
- It usually reduces stock and can trigger COGS under perpetual inventory.

### Stock Reservation
- Operational hold, not accounting.
- In this app, reservation belongs closer to `Sales Order`, not cart.

### Pick List
- Warehouse picking document.
- Helps warehouse team gather items before dispatch.

## 6. What We Have Done in `denimnation_ecommerce`

### App and Desk
- fixed Frappe v16 app-screen integration
- restored workspace/icon behavior cleanly
- added app permission logic

### Ecommerce APIs
- added/cleaned frontend APIs in [`api.py`](/Users/ashutoshneupane/Desktop/School_saas/denimnation_ecommerce/denimnation_ecommerce/api.py)
- standardized response shape
- added product stock fields
- added delivery/profile/newsletter wrappers

### Settings and Install Safety
- made `Ecommerce Settings` install correctly on fresh sites
- added required missing fields
- added health check and demo seed scripts

### Fulfilment
- added bulk pick list and fulfilment document creation
- added generated-doc lookup and bulk PDF flow

### Operations and Docs
- added API docs
- added accounting and ledger notes
- added tests for desk setup and fulfilment workflows

## 7. What to Study Next, in Order

1. Frappe DocType, child table, and hooks lifecycle.
2. Whitelisted APIs, permissions, guest vs authenticated calls.
3. Scheduler events and `frappe.sendmail()`.
4. ERPNext sales flow:
   `Sales Order -> Pick List -> Delivery Note -> Sales Invoice -> Payment Entry`
5. Stock ledger, stock reservation, stock entry, and perpetual inventory.
6. Journal Entry, clearing accounts, advances, and invoice settlement.
7. Caching, background jobs, and idempotent scripts.

## 8. Practical Rule for This App

Use this mental model when building future features:

- Cart is intent.
- `Sales Order` is commitment.
- `Delivery Note` is stock movement.
- `Sales Invoice` is revenue.
- `Payment Entry` or settlement is cash reconciliation.

If you learn those five stages properly, most ecommerce integration decisions in ERPNext become much easier.
