# Trevo / DenimNation Ecommerce / Nepal Compliance Complete Context

> Generated as a comprehensive implementation context from `CONTEXT.md`, `denimnation_ecommerce`, `trevo_architecture/catalog`, and current Trevo app scaffolds. This file is intended to be the main working context for implementing parity feature-by-feature, with smaller domain contexts for APIs, DocTypes, reports, roles, permissions, hooks, compliance, payments, operations, and whitelabel/CMS surfaces.

- Generated: 2026-04-26 10:04:17 Asia/Kathmandu
- Product goal: Nepal-ready commercial ERPNext/Frappe commerce suite with Trevo-owned implementations.
- Source business app: `denimnation_ecommerce`
- Compliance pattern source: `nepal_compliance_reference` / cataloged as reference-only patterns
- Target architecture: modular Trevo apps under `trevo_architecture/apps/*`
- GPL rule: use Nepal compliance reference for concepts and patterns only; do not copy GPL code, DocType JSON, SQL, templates, reports, or print formats.

## Table of Contents
1. [Executive Summary](#executive-summary)
2. [Architecture Split](#architecture-split)
3. [Feature Surface Catalog](#feature-surface-catalog)
4. [Implementation Context Packs](#implementation-context-packs)
5. [DenimNation Source DocTypes](#denimnation-source-doctypes)
6. [DenimNation Source API Inventory](#denimnation-source-api-inventory)
7. [DenimNation Reports and Desk Surfaces](#denimnation-reports-and-desk-surfaces)
8. [Nepal Compliance Reference Patterns](#nepal-compliance-reference-patterns)
9. [Trevo Target App Inventory](#trevo-target-app-inventory)
10. [Role and Permission Model](#role-and-permission-model)
11. [API Endpoint Ownership](#api-endpoint-ownership)
12. [Settings Split Plan](#settings-split-plan)
13. [Workflows](#workflows)
14. [Reports](#reports)
15. [Testing and Parity Checklist](#testing-and-parity-checklist)
16. [Implementation Backlog](#implementation-backlog)

---

## Executive Summary

Trevo must implement all relevant DenimNation ecommerce capability while decomposing the old monolithic app into clear Frappe apps. The old app combines storefront, carts, wishlist, auth, B2B, checkout, payments, CBMS compliance, fulfillment, reports, dashboard cards, whitelabel branding, homepage CMS, legal pages, FAQ, and setup scripts. The Trevo architecture separates these into independently installable apps with explicit ownership boundaries.

### Source and Target Counts

| Area | Count / Status |
|---|---:|
| DenimNation source surfaces | 105 |
| Nepal compliance reference surfaces | 47 |
| API endpoints cataloged | 68 |
| Unassigned endpoints | 0 |
| Split-required source surfaces | 2 |

### Non-negotiable Implementation Rules

- Every DenimNation business feature must have an owner in a Trevo app or be explicitly marked reference-only/review-required.
- No mixed-domain settings DocType should remain monolithic; split settings into commerce core, payments Nepal, compliance Nepal, ops, whitelabel, accounting, and HR as applicable.
- CBMS/IRD compliance must never create zero-rate line items when CBMS is active; discounts must be header-level or weighted safely.
- Nepal compliance reference is pattern-only. Trevo must maintain original implementation ownership.
- Guest-safe endpoints must be explicit and isolated from privileged manager workflows.
- Roles must separate Customer/Cart User, Commerce Manager, Operations Manager, Payments Manager, Compliance Manager, Accounts User/Manager, HR Manager, and System Manager.

---

## Architecture Split

| Target App | Responsibility | Source pressure | Status |
|---|---|---|---|
| `trevo_commerce_core` | Owns customer-facing commerce behavior and core transaction orchestration. | Denim surfaces: 38, reference patterns: 0, endpoints: 47 | implemented |
| `trevo_commerce_payments_nepal` | Owns gateway integration, payment state, and settlement-ready payment tracking. | Denim surfaces: 15, reference patterns: 0, endpoints: 3 | implemented |
| `trevo_commerce_compliance_nepal` | Owns Nepal fiscal and CBMS-specific compliance behavior. | Denim surfaces: 2, reference patterns: 2, endpoints: 2 | implemented |
| `trevo_commerce_ops` | Owns fulfilment, pick-list, settlement, and operational dashboards. | Denim surfaces: 13, reference patterns: 0, endpoints: 8 | implemented |
| `trevo_whitelabel_nepal` | Owns theme, navigation, homepage, legal content presentation, and brand assets. | Denim surfaces: 25, reference patterns: 0, endpoints: 5 | implemented |
| `trevo_hr_nepal` | Trevo-owned domain app | Denim surfaces: 0, reference patterns: 0, endpoints: 0 | implemented |
| `trevo_accounting_nepal` | Reserved for future Nepal accounting compliance work. | Denim surfaces: 0, reference patterns: 3, endpoints: 0 | implemented |

### Architecture Data Flow

```text
Customer / Guest
  -> Trevo Commerce Core: auth, profile, catalog, search, collections, cart, wishlist, checkout, order
  -> Trevo Commerce Payments Nepal: eSewa, Khalti, COD, bank transfer, payment logs, callbacks
  -> ERPNext Sales Order / Sales Invoice / Delivery Note
  -> Trevo Commerce Ops: flagging, reservation handover, pick list, fulfillment docs, bulk PDFs, courier settlement
  -> Trevo Commerce Compliance Nepal: CBMS/IRD sync, BS date, fiscal year, sync logs
  -> Trevo Accounting Nepal: VAT registers, PAN threshold checks, backdating rules, Nepali date fields
  -> Trevo Whitelabel Nepal: site config, homepage, nav, footer, legal pages, FAQ, brand assets
  -> Trevo HR Nepal: Nepal payroll, SSF/CIT/income tax, leave and backdating controls
```

---

## Feature Surface Catalog

### DenimNation Surface Counts

| Surface Type | Count |
|---|---:|
| doctype | 42 |
| api_logic | 25 |
| www | 13 |
| report | 4 |
| dashboard_chart | 3 |
| number_card | 4 |
| workspace | 1 |
| script | 8 |
| public | 5 |

### Owner Counts

| Owner | DenimNation Surfaces |
|---|---:|
| `trevo_commerce_core` | 38 |
| `trevo_commerce_compliance_nepal` | 2 |
| `trevo_commerce_ops` | 13 |
| `split_required` | 2 |
| `trevo_whitelabel_nepal` | 25 |
| `trevo_commerce_payments_nepal` | 15 |
| `review_required` | 2 |
| `trevo_architecture` | 8 |

### All Source Surfaces by Owner

#### `reference_only`

Pattern source only. Never copy GPL implementation directly.


**Nepal compliance reference patterns:**
- `api/employee_benefit_claim.py`
- `overrides/custom_sales_invoice.py`
- `overrides/employee_benefit_claim.py`
- `overrides/salary_slip.py`
- `overrides/salary_structure.py`
- `custom_code/holiday_list`
- `custom_code/leave_allocation`
- `custom_code/leave_type`
- `custom_code/payroll`
- `nepal_compliance/report/audit_log`
- `nepal_compliance/report/audit_trail`
- `nepal_compliance/report/balance_confirmation`
- `nepal_compliance/report/landing_cost_voucher`
- `nepal_compliance/report/materialized_report`
- `nepal_compliance/report/monthly_purchase_register`
- `nepal_compliance/report/monthly_sales_register`
- `nepal_compliance/report/party_wise_purchase_register`
- `nepal_compliance/report/party_wise_sales_register`
- `nepal_compliance/report/purchase_register_ird`
- `nepal_compliance/report/purchase_return_register_ird`
- `nepal_compliance/report/purchase_return_vat_register`
- `nepal_compliance/report/purchase_vat_register`
- `nepal_compliance/report/sales_cancellation_register`
- `nepal_compliance/report/sales_register_ird`
- `nepal_compliance/report/sales_return_register_ird`
- `nepal_compliance/report/sales_return_vat_register`
- `nepal_compliance/report/sales_vat_register`
- `nepal_compliance/report/vat_return_report`
- `nepal_compliance/workspace/nepal_compliance`
- `nepal_compliance/print_format/invoice_nepal_compliance`
- `nepal_compliance/print_format/invoice_nepal_compliance_copy`
- `nepal_compliance/print_format/purchase_invoice_nepal_compliance`
- `nepal_compliance/print_format/sales_invoice_nepal_compliance`
- `setup/install.py`
- `setup/uninstall.py`
- `public/css`
- `public/icon`
- `public/js`
- `public/node_modules`
- `templates/__init__.py`
- `templates/pages`
- `www/__init__.py`

#### `review_required`

Ambiguous or low-signal source that needs manual review during extraction.

**DenimNation sources:**
- `denimnation_ecommerce/doctype/table_item`
- `api_logic/errors.py`

#### `split_required`

Source surface must be broken apart before extraction because current ownership is mixed.

**DenimNation sources:**
- `denimnation_ecommerce/doctype/ecommerce_settings`
- `api_logic/config.py`

#### `trevo_accounting_nepal`

Reserved for future Nepal accounting compliance work.


**Nepal compliance reference patterns:**
- `nepal_compliance/doctype/nepal_compliance_doctype`
- `nepal_compliance/doctype/nepal_compliance_role`
- `nepal_compliance/doctype/nepal_compliance_settings`

#### `trevo_architecture`

Support/utility ownership.

**DenimNation sources:**
- `scripts/checkout_permission_manager.py`
- `scripts/fix_navbar_and_svgs.py`
- `scripts/rebrand_to_trevo.py`
- `scripts/repaint_svgs.py`
- `scripts/seed_demo_store.py`
- `scripts/seed_denimnation_config.py`
- `scripts/seed_doctypes.py`
- `scripts/setup_payment_accounts.py`

#### `trevo_commerce_compliance_nepal`

Owns Nepal fiscal and CBMS-specific compliance behavior.

**DenimNation sources:**
- `denimnation_ecommerce/doctype/cbms_sync_log`
- `api_logic/cbms.py`

**Nepal compliance reference patterns:**
- `nepal_compliance/doctype/cbms_settings`
- `nepal_compliance/doctype/ird_certification`

#### `trevo_commerce_core`

Owns customer-facing commerce behavior and core transaction orchestration.

**DenimNation sources:**
- `denimnation_ecommerce/doctype/cart`
- `denimnation_ecommerce/doctype/contact_inquiry`
- `denimnation_ecommerce/doctype/ecommerce_bogo_rule`
- `denimnation_ecommerce/doctype/ecommerce_collection`
- `denimnation_ecommerce/doctype/ecommerce_collection_rule`
- `denimnation_ecommerce/doctype/ecommerce_item_feature`
- `denimnation_ecommerce/doctype/ecommerce_search_analytics`
- `denimnation_ecommerce/doctype/loyalty_tier`
- `denimnation_ecommerce/doctype/pending_verification_user`
- `denimnation_ecommerce/doctype/review`
- `denimnation_ecommerce/doctype/search_synonym`
- `denimnation_ecommerce/doctype/suggested_item`
- `denimnation_ecommerce/doctype/wishlist`
- `denimnation_ecommerce/doctype/wishlist_item`
- `api_logic/auth.py`
- `api_logic/b2b.py`
- `api_logic/cart.py`
- `api_logic/checkout.py`
- `api_logic/collections.py`
- `api_logic/contact.py`
- `api_logic/filters.py`
- `api_logic/mailing.py`
- `api_logic/order.py`
- `api_logic/price_list_manager.py`
- `api_logic/pricing.py`
- `api_logic/profile.py`
- `api_logic/promo.py`
- `api_logic/review_api.py`
- `api_logic/search.py`
- `api_logic/shop.py`
- `api_logic/utils.py`
- `api_logic/wishlist.py`
- `www/collections/index.html`
- `www/collections/index.py`
- `denimnation_ecommerce/report/top_5_ecommerce_best_sellers`
- `denimnation_ecommerce/report/top_5_ecommerce_searches`
- `denimnation_ecommerce/dashboard_chart/top_5_ecommerce_best_sellers`
- `denimnation_ecommerce/dashboard_chart/top_5_ecommerce_searches`

#### `trevo_commerce_ops`

Owns fulfilment, pick-list, settlement, and operational dashboards.

**DenimNation sources:**
- `denimnation_ecommerce/doctype/courier_settlement_batch`
- `denimnation_ecommerce/doctype/courier_settlement_row`
- `denimnation_ecommerce/doctype/sales_order_flag_row`
- `denimnation_ecommerce/doctype/sales_order_flag_rule`
- `api_logic/fulfilment.py`
- `denimnation_ecommerce/report/low_stock_items`
- `denimnation_ecommerce/report/unfulfilled_sales_order_items`
- `denimnation_ecommerce/dashboard_chart/7_day_ecommerce_order_volume`
- `denimnation_ecommerce/number_card/abandoned_carts_(24h)`
- `denimnation_ecommerce/number_card/low_stock_items`
- `denimnation_ecommerce/number_card/today's_ecommerce_orders`
- `denimnation_ecommerce/number_card/today's_ecommerce_revenue`
- `denimnation_ecommerce/workspace/ecommerce_command_center`

#### `trevo_commerce_payments_nepal`

Owns gateway integration, payment state, and settlement-ready payment tracking.

**DenimNation sources:**
- `denimnation_ecommerce/doctype/order_payments_table`
- `denimnation_ecommerce/doctype/payment_log`
- `api_logic/payment_controller.py`
- `api_logic/payments.py`
- `www/payment/callback/__init__.py`
- `www/payment/callback/index.html`
- `www/payment/callback/index.py`
- `www/payment/failure/__init__.py`
- `www/payment/failure/index.html`
- `www/payment/failure/index.py`
- `www/payment/index.html`
- `www/payment/index.py`
- `www/payment/success/__init__.py`
- `www/payment/success/index.html`
- `www/payment/success/index.py`

#### `trevo_whitelabel_nepal`

Owns theme, navigation, homepage, legal content presentation, and brand assets.

**DenimNation sources:**
- `denimnation_ecommerce/doctype/faq`
- `denimnation_ecommerce/doctype/faq_config`
- `denimnation_ecommerce/doctype/faq_item`
- `denimnation_ecommerce/doctype/footer_store_item`
- `denimnation_ecommerce/doctype/homepage_config`
- `denimnation_ecommerce/doctype/homepage_featured_collection_item`
- `denimnation_ecommerce/doctype/homepage_hero_item`
- `denimnation_ecommerce/doctype/homepage_post_item`
- `denimnation_ecommerce/doctype/homepage_why_card_item`
- `denimnation_ecommerce/doctype/legal_page`
- `denimnation_ecommerce/doctype/legal_page_gallery_item`
- `denimnation_ecommerce/doctype/nav_item`
- `denimnation_ecommerce/doctype/nav_mega_card`
- `denimnation_ecommerce/doctype/nav_mega_column`
- `denimnation_ecommerce/doctype/site_config`
- `denimnation_ecommerce/doctype/site_config_footer_link_column`
- `denimnation_ecommerce/doctype/site_config_footer_link_item`
- `denimnation_ecommerce/doctype/site_config_homepage_section_item`
- `denimnation_ecommerce/doctype/site_config_legal_page_item`
- `api_logic/legal.py`
- `public/dist`
- `public/images`
- `public/js`
- `public/scss`
- `public/.gitkeep`

---

## Implementation Context Packs

### Commerce Core Context

Owns customer-facing storefront and checkout orchestration: auth/OTP, profile, province/city/delivery locations, product listing/detail, filters, collections, search analytics, carts, wishlists, reviews, contact inquiry, B2B price/credit context, checkout validation, coupon/loyalty/BOGO, order placement and customer order views.

**Definition of done:**
- DocTypes exist with Trevo names and correct fields/permissions.
- Public APIs are whitelisted only where intended and use standard response contracts.
- Hooks/scheduled tasks are registered in the owning app.
- Tests cover happy path, permission boundaries, and edge cases.
- Desk reports/workspaces/cards expose the feature to the correct roles.
- No source app dependency remains except deliberate compatibility shims.

### Payments Nepal Context

Owns payment gateway settings and execution: eSewa/Khalti/COD/Bank Transfer/Pay on Account exposure, sandbox/production base URLs, portal callback URLs, payment initiation, gateway verification, order payment rows, payment logs, success/failure callbacks, and accounting account mapping for gateway proceeds.

**Definition of done:**
- DocTypes exist with Trevo names and correct fields/permissions.
- Public APIs are whitelisted only where intended and use standard response contracts.
- Hooks/scheduled tasks are registered in the owning app.
- Tests cover happy path, permission boundaries, and edge cases.
- Desk reports/workspaces/cards expose the feature to the correct roles.
- No source app dependency remains except deliberate compatibility shims.

### Compliance Nepal Context

Owns CBMS/IRD ecommerce compliance: CBMS credentials, PAN, fiscal year, BS dates, invoice submit/cancel hooks, BillViewModel/BillReturnViewModel payloads, response-code mapping, request/response logging, retryability rules, zero-rate prevention coordination with checkout.

**Definition of done:**
- DocTypes exist with Trevo names and correct fields/permissions.
- Public APIs are whitelisted only where intended and use standard response contracts.
- Hooks/scheduled tasks are registered in the owning app.
- Tests cover happy path, permission boundaries, and edge cases.
- Desk reports/workspaces/cards expose the feature to the correct roles.
- No source app dependency remains except deliberate compatibility shims.

### Commerce Ops Context

Owns warehouse operations: eligible order queues, flag rules and flag rows, reservation handover, Pick List creation, Delivery Note and Sales Invoice generation, paid-order invoice creation, bulk pick lists, bulk PDF generation/status, low-stock dashboards, unfulfilled reports, courier settlement operations.

**Definition of done:**
- DocTypes exist with Trevo names and correct fields/permissions.
- Public APIs are whitelisted only where intended and use standard response contracts.
- Hooks/scheduled tasks are registered in the owning app.
- Tests cover happy path, permission boundaries, and edge cases.
- Desk reports/workspaces/cards expose the feature to the correct roles.
- No source app dependency remains except deliberate compatibility shims.

### Whitelabel Nepal Context

Owns all public brand/CMS surfaces: site config, homepage config, nav and mega menu, footer columns/items/stores/legal links, homepage hero/featured/crafted/banner/why/posts content, legal pages and galleries, FAQ config/groups/items, brand colors, logos, social links, cache invalidation, SVG repaint/rebrand scripts.

**Definition of done:**
- DocTypes exist with Trevo names and correct fields/permissions.
- Public APIs are whitelisted only where intended and use standard response contracts.
- Hooks/scheduled tasks are registered in the owning app.
- Tests cover happy path, permission boundaries, and edge cases.
- Desk reports/workspaces/cards expose the feature to the correct roles.
- No source app dependency remains except deliberate compatibility shims.

### Accounting Nepal Context

Owns VAT/accounting compliance outside ecommerce-specific CBMS: Nepal compliance settings, accounting settings, tax register profiles, sales/purchase VAT registers, sales register IRD, PAN threshold warnings, backdating prevention, BS date custom field population.

**Definition of done:**
- DocTypes exist with Trevo names and correct fields/permissions.
- Public APIs are whitelisted only where intended and use standard response contracts.
- Hooks/scheduled tasks are registered in the owning app.
- Tests cover happy path, permission boundaries, and edge cases.
- Desk reports/workspaces/cards expose the feature to the correct roles.
- No source app dependency remains except deliberate compatibility shims.

### HR Nepal Context

Owns Nepal HR/payroll compliance: SSF employee/employer, CIT, income tax slabs, Nepal payroll summary, leave balance, BS calendar tasks, HR backdating controls, statutory component profiles.

**Definition of done:**
- DocTypes exist with Trevo names and correct fields/permissions.
- Public APIs are whitelisted only where intended and use standard response contracts.
- Hooks/scheduled tasks are registered in the owning app.
- Tests cover happy path, permission boundaries, and edge cases.
- Desk reports/workspaces/cards expose the feature to the correct roles.
- No source app dependency remains except deliberate compatibility shims.

---

## DenimNation Source DocTypes

Total source DocTypes inventoried: **42**.

### Cart

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/cart/cart.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `None`; Submittable: `0`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `user` | User | Link | User |  |  |  |
| `guid` | GUID | Small Text |  |  |  |  |
| `item_table` | Item Table | Table | Table Item |  |  |  |

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Import |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| System Manager | 1 | 1 | 1 | 1 |  |  |  | 1 | 1 |  |

### CBMS Sync Log

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/cbms_sync_log/cbms_sync_log.json`
- Module: `Denimnation Ecommerce`
- Single: `0`; Child Table: `None`; Submittable: `0`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `invoice` | Sales Invoice | Link | Sales Invoice |  |  |  |
| `sync_status` | Sync Status | Select | Pending<br>Success<br>Error |  | Pending |  |
| `sync_time` | Sync Time | Datetime |  |  |  |  |
| `column_break_1` |  | Column Break |  |  |  |  |
| `message` | Message / Error | Small Text |  |  |  |  |
| `section_payloads` | Payloads (Debug) | Section Break |  |  |  |  |
| `request_payload` | Request Payload (JSON) | Code | JSON |  |  | 1 |
| `response_payload` | Response Payload (JSON) | Code | JSON |  |  | 1 |

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Import |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| System Manager | 1 |  |  |  |  |  |  |  |  |  |
| Ecommerce Manager | 1 |  |  |  |  |  |  |  |  |  |

### Contact Inquiry

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/contact_inquiry/contact_inquiry.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `None`; Submittable: `0`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `naming_series` | Series | Select | INQ-.YYYY.- |  |  |  |
| `full_name` | Full Name | Data |  | 1 |  |  |
| `email` | Email | Data | Email | 1 |  |  |
| `phone` | Phone | Data |  |  |  |  |
| `subject` | Subject | Data |  |  |  |  |
| `message` | Message | Text |  | 1 |  |  |
| `status` | Status | Select | Open<br>Closed |  | Open |  |

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Import |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| System Manager | 1 | 1 | 1 | 1 |  |  |  | 1 | 1 |  |

### Courier Settlement Batch

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/courier_settlement_batch/courier_settlement_batch.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `None`; Submittable: `1`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `courier` | Courier | Link | Supplier | 1 |  |  |
| `settlement_date` | Settlement Date | Date |  | 1 | Today |  |
| `company` | Company | Link | Company | 1 |  |  |
| `custom_bank_transfer_completed` | Bank Transfer Completed | Check |  |  | 0 | 1 |
| `notes` | Notes | Small Text |  |  |  |  |
| `sec_1` | Data Import | Section Break |  |  |  |  |
| `settlement_file` | Settlement CSV | Attach |  |  |  |  |
| `sec_2` | Orders | Section Break |  |  |  |  |
| `orders` | Orders | Table | Courier Settlement Row |  |  |  |
| `sec_3` | Totals | Section Break |  |  |  |  |
| `total_cod` | Total COD | Currency |  |  |  | 1 |
| `total_fees` | Total Fees | Currency |  |  |  | 1 |
| `total_net` | Total Net | Currency |  |  |  | 1 |

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Import |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| System Manager | 1 | 1 | 1 | 1 | 1 | 1 |  | 1 | 1 |  |

### Courier Settlement Row

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/courier_settlement_row/courier_settlement_row.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `vendor_ref_id` | Vendor Ref ID (Order ID) | Data |  |  |  |  |
| `ncm_id` | NCM ID | Data |  |  |  |  |
| `customer` | Customer | Data |  |  |  |  |
| `cod_amount` | COD Amount | Currency |  |  |  |  |
| `delivery_fee` | Delivery Fee | Currency |  |  |  |  |
| `net_settlement` | Net Settlement | Currency |  |  |  |  |
| `sales_invoice` | Sales Invoice | Link | Sales Invoice |  |  |  |
| `status` | Status | Select | Pending<br>Matched<br>Error |  | Pending |  |

### Ecommerce BOGO Rule

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/ecommerce_bogo_rule/ecommerce_bogo_rule.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `buy_item` | If User Buys | Link | Item | 1 |  |  |
| `buy_qty` | Qty | Int |  |  | 1 |  |
| `rule_col` |  | Column Break |  |  |  |  |
| `get_item` | Then Get | Link | Item |  |  |  |
| `get_qty` | Get Qty | Int |  |  | 1 |  |
| `discount_percentage` | Discount % (100=Free) | Float |  |  | 100 |  |

### Ecommerce Collection

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/ecommerce_collection/ecommerce_collection.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `None`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `title` | Title | Data |  | 1 |  |  |
| `route` | Route | Data |  | 1 |  |  |
| `hero_image` | Hero Image | Attach Image |  |  |  |  |
| `description` | Description | Small Text |  |  |  |  |
| `b2b_only` | B2B Only | Check |  |  | 0 |  |
| `column_break_config` |  | Column Break |  |  |  |  |
| `sort_field` | Sort By | Select | creation<br>name<br>standard_rate<br>item_name |  | creation |  |
| `sort_order` | Sort Order | Select | ASC<br>DESC |  | DESC |  |
| `page_limit` | Page Limit | Int |  |  | 12 |  |
| `rules_section` | Rules | Section Break |  |  |  |  |
| `rules` | Rules | Table | Ecommerce Collection Rule |  |  |  |

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Import |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| System Manager | 1 | 1 | 1 | 1 |  |  |  | 1 | 1 |  |

### Ecommerce Collection Rule

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/ecommerce_collection_rule/ecommerce_collection_rule.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `fieldname` | Field | Select | item_code<br>item_name<br>item_group<br>ecommerce_category<br>is_best_seller<br>is_new_arrival<br>is_top_rated<br>standard_rate | 1 |  |  |
| `operator` | Operator | Select | =<br>!=<br><<br>><br><=<br>>=<br>like<br>in<br>not in | 1 |  |  |
| `value` | Value | Data |  | 1 |  |  |

### Ecommerce Item Feature

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/ecommerce_item_feature/ecommerce_item_feature.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `feature` | Feature | Data |  | 1 |  |  |

### Ecommerce Search Analytics

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/ecommerce_search_analytics/ecommerce_search_analytics.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `0`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `search_term` | Search Term | Data |  | 1 |  |  |
| `search_key` | Normalized Key | Data |  | 1 |  |  |
| `search_count` | Search Count | Int |  |  | 0 |  |
| `last_result_count` | Last Result Count | Int |  |  | 0 |  |
| `last_searched_at` | Last Searched At | Datetime |  |  |  |  |

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Import |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| System Manager | 1 | 1 | 1 | 1 |  |  |  |  |  |  |
| Ecommerce Manager | 1 |  |  |  |  |  |  |  |  |  |
| Sales Manager | 1 |  |  |  |  |  |  |  |  |  |

### Ecommerce Settings

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/ecommerce_settings/ecommerce_settings.json`
- Module: `Denimnation Ecommerce`
- Single: `1`; Child Table: `None`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `payment_section` | Payment | Section Break |  |  |  |  |
| `payment_methods` | Allowed Payment Methods | Small Text |  |  | COD<br>eSewa<br>Khalti<br>Bank Transfer |  |
| `default_payment_method` | Default Payment Method | Data |  |  | COD |  |
| `column_break_payment` |  | Column Break |  |  |  |  |
| `enable_guest_checkout` | Enable Guest Checkout | Check |  |  | 1 |  |
| `enable_coupons` | Enable Coupons | Check |  |  | 1 |  |
| `gateway_section` | Payment Gateways | Section Break |  |  |  |  |
| `default_online_gateway` | Default Online Gateway | Select | eSewa<br>Khalti |  | Khalti |  |
| `payment_sandbox_mode` | Sandbox Mode | Check |  |  | 1 |  |
| `payment_portal_base_url` | Payment Portal Base URL | Data |  |  |  |  |
| `payment_callback_url` | Payment Callback URL | Data |  |  |  |  |
| `payment_success_url` | Payment Success URL | Data |  |  |  |  |
| `payment_failure_url` | Payment Failure URL | Data |  |  |  |  |
| `gateway_return_url` | Legacy Gateway Return URL | Data |  |  |  |  |
| `column_break_gateway` |  | Column Break |  |  |  |  |
| `enable_esewa_gateway` | Enable eSewa | Check |  |  | 1 |  |
| `esewa_merchant_code` | eSewa Merchant Code | Data |  |  |  |  |
| `esewa_secret_key` | eSewa Secret Key | Password |  |  |  |  |
| `esewa_base_url` | eSewa Base URL | Data |  |  | https://rc-epay.esewa.com.np |  |
| `enable_khalti_gateway` | Enable Khalti | Check |  |  | 1 |  |
| `khalti_secret_key` | Khalti Secret Key | Password |  |  |  |  |
| `khalti_base_url` | Khalti Base URL | Data |  |  | https://dev.khalti.com/api/v2 |  |
| `order_section` | Order & Stock Control | Section Break |  |  |  |  |
| `min_order_amount` | Minimum Order Amount | Currency |  |  |  |  |
| `payment_pending_order_expiry_hours` | Pending Payment Expiry (Hours) | Int |  |  | 24 |  |
| `column_break_order` |  | Column Break |  |  |  |  |
| `enable_backorders` | Enable Backorders | Check |  |  | 0 |  |
| `low_stock_threshold` | Low Stock Threshold | Int |  |  | 0 |  |
| `ecommerce_warehouse` | Ecommerce Warehouse | Link | Warehouse |  |  |  |
| `delivery_section` | Delivery | Section Break |  |  |  |  |
| `enable_delivery_charges` | Enable Delivery Charges | Check |  |  | 1 |  |
| `default_delivery_charge` | Default Delivery Charge | Currency |  |  | 150 |  |
| `free_delivery_threshold` | Free Delivery Threshold | Currency |  |  | 0 |  |
| `column_break_delivery` |  | Column Break |  |  |  |  |
| `valley_delivery_charge` | Valley Delivery Charge (KTM/LTP/BKT) | Currency |  |  | 100 |  |
| `delivery_types` | Allowed Delivery Types | Small Text |  |  | Door2Door<br>Pickup<br>Express |  |
| `loyalty_section` | Loyalty Program | Section Break |  |  |  |  |
| `enable_loyalty_points` | Enable Loyalty Points | Check |  |  | 1 |  |
| `search_section` | Search | Section Break |  |  |  |  |
| `min_search_length` | Minimum Search Length | Int |  |  | 3 |  |
| `track_top_searches` | Track Top Searches | Check |  |  | 0 |  |
| `search_synonyms` | Search Synonyms | Table | Search Synonym |  |  |  |
| `abandoned_cart_section` | Abandoned Cart Recovery | Section Break |  |  |  |  |
| `enable_abandoned_cart_recovery` | Enable Abandoned Cart Recovery | Check |  |  | 0 |  |
| `recovery_threshold_hours` | Recovery Threshold (Hours) | Int |  |  | 24 |  |
| `column_break_abandoned` |  | Column Break |  |  |  |  |
| `recovery_discount_percentage` | Recovery Coupon Discount (%) | Float |  |  | 5 |  |
| `abandoned_cart_recovery_email` | Recovery Email | Data |  |  |  |  |
| `bogo_section` | Promotions | Section Break |  |  |  |  |
| `enable_bogo_offers` | Enable BOGO Offers | Check |  |  | 0 |  |
| `bogo_rules` | BOGO Rules | Table | Ecommerce BOGO Rule |  |  |  |
| `accounting_section` | Accounting — Payment Income Accounts | Section Break |  |  |  |  |
| `esewa_income_account` | eSewa Income Account | Link | Account |  |  |  |
| `khalti_income_account` | Khalti Income Account | Link | Account |  |  |  |
| `cod_income_account` | COD Clearing Account | Link | Account |  |  |  |
| `bank_transfer_income_account` | Bank Transfer Income Account | Link | Account |  |  |  |
| `column_break_accounting` |  | Column Break |  |  |  |  |
| `default_receivable_account` | Default Receivable Account | Link | Account |  |  |  |
| `delivery_fee_expense_account` | Delivery Fee Expense Account | Link | Account |  |  |  |
| `default_bank_account` | Default Bank Account | Link | Account |  |  |  |
| `cbms_section` | CBMS — Nepal IRD Compliance | Section Break |  |  |  |  |
| `enable_cbms` | Enable CBMS Sync | Check |  |  | 0 |  |
| `cbms_connection_status` | CBMS Connection Status | Select | Not Configured<br>Active<br>Error<br>Suspended |  | Not Configured | 1 |
| `cbms_api_url` | CBMS API URL | Data |  |  |  |  |
| `column_break_cbms` |  | Column Break |  |  |  |  |
| `cbms_pan_number` | PAN Number | Data |  |  |  |  |
| `cbms_fiscal_year` | Fiscal Year (BS) | Data |  |  |  |  |
| `cbms_username` | CBMS Username | Data |  |  | Test_CBMS |  |
| `cbms_password` | CBMS Password | Password |  |  |  |  |
| `cbms_sandbox_mode` | Sandbox / Test Mode | Check |  |  | 1 |  |
| `calendar_mode` | Calendar Mode | Select | <br>AD<br>BS |  |  |  |
| `vat_rate_percent` | VAT Rate (%) | Float |  |  | 13.0 |  |
| `b2b_section` | B2B / B2C Mode | Section Break |  |  |  |  |
| `enable_b2b_mode` | Enable B2B Mode | Check |  |  | 0 |  |
| `b2c_price_list` | B2C Price List | Link | Price List |  |  |  |
| `b2b_price_list` | B2B Price List | Link | Price List |  |  |  |
| `b2b_min_order_amount` | B2B Minimum Order Amount | Currency |  |  |  |  |
| `column_break_b2b` |  | Column Break |  |  |  |  |
| `b2b_payment_terms_template` | Default B2B Payment Terms Template | Link | Payment Terms Template |  |  |  |
| `require_approval_for_b2b` | Require Approval for B2B Orders | Check |  |  | 0 |  |
| `enable_b2b_credit_limit` | Enable B2B Credit Limit Checking | Check |  |  | 0 |  |
| `b2b_credit_payment_method_name` | B2B Credit Payment Method Name | Data |  |  | Pay on Account |  |
| `b2b_default_credit_limit` | Default B2B Credit Limit (Company Fallback) | Currency |  |  |  |  |
| `ecommerce_developer_mode` | Developer Mode (OTP in Response) | Check |  |  | 0 |  |

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Import |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| System Manager | 1 | 1 | 1 | 1 |  |  |  |  |  |  |

### FAQ

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/faq/faq.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `None`; Submittable: `0`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `heading` | Heading | Data |  | 1 |  |  |
| `subheading` | Subheading | Small Text |  | 0 |  |  |
| `questions` | Questions | Table | FAQ Item | 1 |  |  |

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Import |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| System Manager | 1 | 1 | 1 | 1 |  |  |  | 1 | 1 |  |

### FAQ Config

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/faq_config/faq_config.json`
- Module: `Denimnation Ecommerce`
- Single: `1`; Child Table: `None`; Submittable: `0`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `hero_title` | Hero Title | Data |  |  |  |  |
| `hero_subtitle` | Hero Subtitle | Data |  |  |  |  |
| `hero_images` | Hero Images (JSON) | Small Text |  |  |  |  |

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Import |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| System Manager | 1 | 1 | 1 | 1 |  |  |  | 1 | 1 |  |
| Guest | 1 |  |  |  |  |  |  |  |  |  |

### FAQ Item

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/faq_item/faq_item.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `question` | Question | Small Text |  | 1 |  |  |
| `answer` | Answer | Text Editor |  | 1 |  |  |

### Footer Store Item

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/footer_store_item/footer_store_item.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `city` | City | Data |  | 1 |  |  |
| `address` | Address | Data |  |  |  |  |
| `hours` | Opening Hours | Data |  |  |  |  |
| `phone` | Phone | Data |  |  |  |  |

### Homepage Config

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/homepage_config/homepage_config.json`
- Module: `Denimnation Ecommerce`
- Single: `1`; Child Table: `None`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `hero_section` | Hero Section | Section Break |  |  |  |  |
| `hero_slides` | Hero Slides | Table | Homepage Hero Item |  |  |  |
| `hero_video_url` | Fallback Hero Video URL | Data |  |  |  |  |
| `hero_video_poster` | Fallback Hero Video Poster | Attach Image |  |  |  |  |
| `featured_section` | Featured Items Section | Section Break |  |  |  |  |
| `featured_subtitle` | Featured Subtitle | Data |  |  |  |  |
| `featured_title` | Featured Title | Data |  |  |  |  |
| `featured_quote` | Featured Quote | Small Text |  |  |  |  |
| `featured_button_1_label` | Featured Button 1 Label | Data |  |  |  |  |
| `featured_button_1_link` | Featured Button 1 Link | Data |  |  |  |  |
| `featured_button_2_label` | Featured Button 2 Label | Data |  |  |  |  |
| `featured_button_2_link` | Featured Button 2 Link | Data |  |  |  |  |
| `featured_collection_items` | Featured Collection Items | Table | Homepage Featured Collection Item |  |  |  |
| `crafted_section` | Crafted For You Section | Section Break |  |  |  |  |
| `crafted_subtitle` | Crafted Subtitle | Data |  |  |  |  |
| `crafted_title` | Crafted Title | Data |  |  |  |  |
| `crafted_show_best_sellers` | Show Best Sellers Tab | Check |  |  | 1 |  |
| `crafted_show_trending` | Show Trending Tab | Check |  |  | 1 |  |
| `crafted_show_top_rated` | Show Top Rated Tab | Check |  |  | 1 |  |
| `crafted_show_new_arrivals` | Show New Arrivals Tab | Check |  |  | 1 |  |
| `banner_section` | Banner Section | Section Break |  |  |  |  |
| `banner_badge` | Banner Badge | Data |  |  |  |  |
| `banner_title` | Banner Title | Data |  |  |  |  |
| `banner_description` | Banner Description | Small Text |  |  |  |  |
| `banner_button_1_label` | Banner Button 1 Label | Data |  |  |  |  |
| `banner_button_1_link` | Banner Button 1 Link | Data |  |  |  |  |
| `banner_button_2_label` | Banner Button 2 Label | Data |  |  |  |  |
| `banner_button_2_link` | Banner Button 2 Link | Data |  |  |  |  |
| `banner_image` | Banner Image | Attach Image |  |  |  |  |
| `why_section` | Why Denimnation Section | Section Break |  |  |  |  |
| `why_subtitle` | Why Subtitle | Data |  |  |  |  |
| `why_title` | Why Title | Data |  |  |  |  |
| `why_subtitle_2` | Why Subtitle 2 | Small Text |  |  |  |  |
| `why_cards` | Why Cards | Table | Homepage Why Card Item |  |  |  |
| `posts_section` | Posts / Social Section | Section Break |  |  |  |  |
| `posts_subtitle_1` | Posts Subtitle 1 | Data |  |  |  |  |
| `posts_title` | Posts Title | Data |  |  |  |  |
| `posts_subtitle_2` | Posts Subtitle 2 | Small Text |  |  |  |  |
| `posts_button_1_label` | Posts Button 1 Label | Data |  |  |  |  |
| `posts_button_1_link` | Posts Button 1 Link | Data |  |  |  |  |
| `posts` | Posts | Table | Homepage Post Item |  |  |  |

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Import |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| System Manager | 1 | 1 | 1 | 1 |  |  |  | 1 | 1 |  |
| Guest | 1 |  |  |  |  |  |  |  |  |  |

### Homepage Featured Collection Item

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/homepage_featured_collection_item/homepage_featured_collection_item.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `item_code` | Item | Link | Item | 1 |  |  |
| `label` | Label | Data |  |  |  |  |
| `image` | Image | Attach Image |  |  |  |  |
| `href` | Link | Data |  |  |  |  |
| `sort_order` | Order | Int |  |  | 0 |  |

### Homepage Hero Item

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/homepage_hero_item/homepage_hero_item.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `badge` | Badge | Data |  |  |  |  |
| `title` | Title | Data |  | 1 |  |  |
| `subtitle` | Subtitle | Small Text |  |  |  |  |
| `button_1_label` | Button 1 Label | Data |  |  |  |  |
| `button_1_link` | Button 1 Link | Data |  |  |  |  |
| `button_2_label` | Button 2 Label | Data |  |  |  |  |
| `button_2_link` | Button 2 Link | Data |  |  |  |  |
| `content_type` | Content Type | Select | Image<br>Video |  | Image |  |
| `image` | Image | Attach Image |  |  |  |  |
| `video_url` | Video URL | Data |  |  |  |  |
| `video_poster` | Video Poster | Attach Image |  |  |  |  |

### Homepage Post Item

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/homepage_post_item/homepage_post_item.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `post_url` | Post URL | Data |  | 1 |  |  |
| `thumbnail` | Thumbnail | Attach Image |  |  |  |  |
| `caption` | Caption | Small Text |  |  |  |  |

### Homepage Why Card Item

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/homepage_why_card_item/homepage_why_card_item.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `icon` | Icon | Attach Image |  |  |  |  |
| `badge` | Badge | Data |  |  |  |  |
| `title` | Title | Data |  | 1 |  |  |
| `description` | Description | Small Text |  |  |  |  |

### Legal Page

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/legal_page/legal_page.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `None`; Submittable: `0`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `title` | Title | Data |  | 1 |  |  |
| `route` | Route (slug) | Data |  | 1 |  |  |
| `hero_title` | Hero Title | Data |  |  |  |  |
| `hero_subtitle` | Hero Subtitle | Data |  |  |  |  |
| `hero_image` | Hero Image | Attach Image |  |  |  |  |
| `gallery_images` | Gallery Images | Table | Legal Page Gallery Item |  |  |  |
| `content` | Content | Text Editor |  | 1 |  |  |

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Import |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| System Manager | 1 | 1 | 1 | 1 |  |  |  | 1 | 1 |  |
| Guest | 1 |  |  |  |  |  |  |  |  |  |

### Legal Page Gallery Item

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/legal_page_gallery_item/legal_page_gallery_item.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `image` | Image | Attach Image |  | 1 |  |  |
| `caption` | Caption | Data |  |  |  |  |
| `sort_order` | Order | Int |  |  | 0 |  |

### Loyalty Tier

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/loyalty_tier/loyalty_tier.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `tier_name` | Tier Name | Data |  | 1 |  |  |
| `min_spent` | Minimum Spent (NPR) | Currency |  | 1 |  |  |
| `multiplier` | Points Multiplier | Float |  | 1 | 1.0 |  |

### Nav Item

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/nav_item/nav_item.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `label` | Label | Data |  | 1 |  |  |
| `href` | Link (href) | Data |  | 1 |  |  |
| `highlight` | Highlight (e.g. Sale) | Check |  |  | 0 |  |
| `has_mega_menu` | Has Mega Menu | Check |  |  | 0 |  |
| `mega_columns_section` | Mega Menu Columns | Section Break |  |  |  |  |
| `mega_columns_json` | Columns (JSON) | Code |  |  |  |  |
| `mega_cards_section` | Mega Menu Cards | Section Break |  |  |  |  |
| `mega_cards_json` | Cards (JSON) | Code |  |  |  |  |

### Nav Mega Card

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/nav_mega_card/nav_mega_card.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `label` | Card Label | Data |  | 1 |  |  |
| `href` | Link (href) | Data |  | 1 |  |  |
| `image` | Image URL | Data |  |  |  |  |

### Nav Mega Column

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/nav_mega_column/nav_mega_column.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `header` | Column Header | Data |  | 1 |  |  |
| `links` | Links (JSON) | Code | JSON |  |  |  |

### Order Payments Table

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/order_payments_table/order_payments_table.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `payment_method` | Payment Method | Select | <br>eSewa<br>Khalti<br>COD<br>Bank Transfer<br>Other | 1 |  |  |
| `amount` | Amount | Currency |  | 1 |  |  |
| `status` | Status | Select | <br>Pending<br>Paid<br>Failed<br>Refunded |  | Pending |  |
| `reference` | Reference | Data |  |  |  |  |
| `payment_date` | Payment Date | Date |  |  |  |  |

### Payment Log

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/payment_log/payment_log.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `None`; Submittable: `0`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `sales_order` | Sales Order | Link | Sales Order | 1 |  |  |
| `gateway` | Gateway | Select | <br>eSewa<br>Khalti<br>COD<br>Bank Transfer<br>Pay on Account<br>Other | 1 |  |  |
| `status` | Status | Select | <br>Paid<br>Failed<br>Refunded | 1 |  |  |
| `payment_time` | Payment Time | Datetime |  | 1 |  |  |
| `amount` | Amount | Currency |  |  |  |  |
| `reference` | Reference | Data |  |  |  |  |
| `transaction_uid` | Transaction UID | Data |  |  |  |  |
| `message` | Message | Small Text |  |  |  |  |

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Import |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| System Manager | 1 | 1 | 1 | 1 |  |  |  | 1 | 1 |  |

### Pending Verification User

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/pending_verification_user/pending_verification_user.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `None`; Submittable: `0`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `full_name` | Full Name | Data |  |  |  | 1 |
| `contact` | Contact | Data |  |  |  | 1 |
| `phone` | Phone Number | Data |  | 1 |  | 1 |
| `email` | Email | Data |  |  |  | 1 |
| `password` | Password | Password |  |  |  | 1 |
| `otp` | OTP | Data |  |  |  | 1 |
| `status` | Status | Select | Pending<br>Verified |  | Pending |  |

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Import |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| System Manager | 1 | 1 | 1 | 1 |  |  |  | 1 | 1 |  |

### Review

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/review/review.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `0`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `user` | User | Link | User | 1 |  |  |
| `item` | Item | Link | Item | 1 |  |  |
| `rating` | Rating | Int |  | 1 |  |  |
| `comment` | Comment | Small Text |  |  |  |  |

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Import |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| System Manager | 1 | 1 | 1 | 1 |  |  |  | 1 | 1 |  |

### Sales Order Flag Row

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/sales_order_flag_row/sales_order_flag_row.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `rule_name` | Rule | Data |  |  |  |  |
| `reason` | Reason | Small Text |  |  |  |  |
| `timestamp` | Detected At | Datetime |  |  |  |  |

### Sales Order Flag Rule

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/sales_order_flag_rule/sales_order_flag_rule.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `None`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `rule_name` | Rule Name | Data |  | 1 |  |  |
| `is_active` | Active | Check |  |  | 1 |  |
| `rule_section` | Configuration | Section Break |  |  |  |  |
| `condition_field` | Apply to Field | Select | custom_full_name<br>grand_total<br>total_qty<br>custom_esewa_status |  |  |  |
| `operator` | Operator | Select | ><br><<br>contains<br>regex |  |  |  |
| `value` | Threshold Value | Data |  |  |  |  |
| `reason` | Flag Reason Message | Small Text |  |  |  |  |

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Import |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| System Manager | 1 | 1 | 1 | 1 |  |  |  | 1 | 1 |  |

### Search Synonym

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/search_synonym/search_synonym.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `user_input` | User Input (Misspelling/Synonym) | Data |  | 1 |  |  |
| `map_to_keyword` | Map to True Keyword | Data |  | 1 |  |  |

### Site Config

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/site_config/site_config.json`
- Module: `Denimnation Ecommerce`
- Single: `1`; Child Table: `None`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `branding_section` | Branding | Section Break |  |  |  |  |
| `site_name` | Site Name | Data |  | 1 |  |  |
| `site_tagline` | Site Tagline | Data |  |  |  |  |
| `site_description` | Site Description | Small Text |  |  |  |  |
| `logo` | Logo | Attach Image |  |  |  |  |
| `favicon` | Favicon | Attach Image |  |  |  |  |
| `colors_section` | Colors | Section Break |  |  |  |  |
| `primary_color` | Primary Color | Data |  |  |  |  |
| `secondary_color` | Secondary Color | Data |  |  |  |  |
| `accent_color` | Accent Color | Data |  |  |  |  |
| `colors_col_break` |  | Column Break |  |  |  |  |
| `background_color` | Background Color | Data |  |  |  |  |
| `text_color` | Text Color | Data |  |  |  |  |
| `navbar_section` | Navbar | Section Break |  |  |  |  |
| `navbar_announcement_text` | Announcement Bar Text | Small Text |  |  |  |  |
| `navbar_bg_color` | Navbar Background Color | Data |  |  |  |  |
| `navbar_text_color` | Navbar Text Color | Data |  |  |  |  |
| `navbar_col_break` |  | Column Break |  |  |  |  |
| `announcement_bg_color` | Announcement Bar Background Color | Data |  |  |  |  |
| `announcement_text_color` | Announcement Bar Text Color | Data |  |  |  |  |
| `navbar_links_section` | Navigation Links | Section Break |  |  |  |  |
| `navbar_links` | Nav Items | Table | Nav Item |  |  |  |
| `footer_section` | Footer | Section Break |  |  |  |  |
| `footer_link_columns` | Footer Link Columns | Table | Site Config Footer Link Column |  |  |  |
| `footer_link_items` | Footer Link Items | Table | Site Config Footer Link Item |  |  |  |
| `footer_legal_pages_section` | Footer Legal Links | Section Break |  |  |  |  |
| `footer_legal_pages` | Legal Pages | Table | Site Config Legal Page Item |  |  |  |
| `footer_copyright` | Copyright Text | Data |  |  |  |  |
| `footer_contact_email` | Contact Email | Data |  |  |  |  |
| `footer_newsletter_title` | Newsletter Title | Data |  |  |  |  |
| `footer_newsletter_subtitle` | Newsletter Subtitle | Small Text |  |  |  |  |
| `footer_col_break` |  | Column Break |  |  |  |  |
| `footer_bg_color` | Footer Background Color | Data |  |  |  |  |
| `footer_text_color` | Footer Text Color | Data |  |  |  |  |
| `footer_stores_section` | Store Locations | Section Break |  |  |  |  |
| `footer_stores` | Stores | Table | Footer Store Item |  |  |  |
| `contact_info_section` | Contact Info | Section Break |  |  |  |  |
| `contact_phone` | Contact Phone | Data |  |  |  |  |
| `contact_address` | Contact Address | Small Text |  |  |  |  |
| `contact_col_break` |  | Column Break |  |  |  |  |
| `map_embed_url` | Map Embed URL | Data |  |  |  |  |
| `whatsapp_url` | WhatsApp URL | Data |  |  |  |  |
| `social_section` | Social Links | Section Break |  |  |  |  |
| `homepage_media_section` | Homepage Media | Section Break |  |  |  |  |
| `homepage_video_url` | Homepage Video URL | Data |  |  |  |  |
| `homepage_video_poster` | Homepage Video Poster | Attach Image |  |  |  |  |
| `instagram_url` | Instagram URL | Data |  |  |  |  |
| `twitter_url` | Twitter / X URL | Data |  |  |  |  |
| `facebook_url` | Facebook URL | Data |  |  |  |  |
| `youtube_url` | YouTube URL | Data |  |  |  |  |
| `tiktok_url` | TikTok URL | Data |  |  |  |  |
| `components_section` | Homepage Section Visibility & Order | Section Break |  |  |  |  |
| `homepage_sections` | Homepage Sections | Table | Site Config Homepage Section Item |  |  |  |

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Import |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| System Manager | 1 | 1 | 1 | 1 |  |  |  | 1 | 1 |  |
| Guest | 1 |  |  |  |  |  |  |  |  |  |

### Site Config Footer Link Column

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/site_config_footer_link_column/site_config_footer_link_column.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `column_key` | Column Key | Data |  | 1 |  |  |
| `heading` | Heading | Data |  | 1 |  |  |
| `sort_order` | Order | Int |  |  | 0 |  |

### Site Config Footer Link Item

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/site_config_footer_link_item/site_config_footer_link_item.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `column_key` | Column Key | Data |  | 1 |  |  |
| `label` | Label | Data |  | 1 |  |  |
| `href` | Link (href) | Data |  | 1 |  |  |
| `enabled` | Enabled | Check |  |  | 1 |  |
| `sort_order` | Order | Int |  |  | 0 |  |

### Site Config Homepage Section Item

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/site_config_homepage_section_item/site_config_homepage_section_item.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `section_key` | Section Key | Select | hero<br>featured<br>crafted<br>banner<br>why_denimnation<br>posts | 1 |  |  |
| `label` | Label Override | Data |  |  |  |  |
| `enabled` | Enabled | Check |  |  | 1 |  |
| `sort_order` | Order | Int |  |  | 0 |  |

### Site Config Legal Page Item

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/site_config_legal_page_item/site_config_legal_page_item.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `legal_page` | Legal Page | Link | Legal Page | 1 |  |  |
| `label` | Label Override | Data |  |  |  |  |
| `show_in_footer` | Show in Footer | Check |  |  | 1 |  |
| `sort_order` | Order | Int |  |  | 0 |  |

### Suggested Item

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/suggested_item/suggested_item.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `suggested_item` | Suggested Item | Link | Item | 1 |  |  |

### Table Item

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/table_item/table_item.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `item_code` | Item Code | Link | Item | 1 |  |  |
| `qty` | Qty | Float |  |  |  |  |

### Wishlist

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/wishlist/wishlist.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `None`; Submittable: `0`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `user` | User | Link | User | 0 |  |  |
| `guid` | GUID | Data |  |  |  |  |
| `section_break_2` |  | Section Break |  |  |  |  |
| `items` | Items | Table | Wishlist Item |  |  |  |

| Role | Read | Write | Create | Delete | Submit | Cancel | Amend | Report | Export | Import |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| System Manager | 1 | 1 | 1 | 1 |  |  |  | 1 | 1 |  |

### Wishlist Item

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/doctype/wishlist_item/wishlist_item.json`
- Module: `Denimnation Ecommerce`
- Single: `None`; Child Table: `1`; Submittable: `None`

| Field | Label | Type | Options | Required | Default | Read Only |
|---|---|---|---|---:|---|---:|
| `item_code` | Item Code | Link | Item | 1 |  |  |

---

## DenimNation Source API Inventory

### Cataloged Public Endpoint Ownership

| Endpoint | Owner | Source File | Delegated Module |
|---|---|---|---|
| `get_profile` | `trevo_commerce_core` | `api.py` | `profile` |
| `update_profile` | `trevo_commerce_core` | `api.py` | `profile` |
| `get_loyalty_balance` | `trevo_commerce_core` | `api.py` | `profile` |
| `get_provinces` | `trevo_commerce_core` | `api.py` | `profile` |
| `get_cities` | `trevo_commerce_core` | `api.py` | `profile` |
| `get_delivery_locations` | `trevo_commerce_core` | `api.py` | `profile` |
| `subscribe_newsletter` | `trevo_commerce_core` | `api.py` | `profile` |
| `sign_up` | `trevo_commerce_core` | `api.py` | `auth` |
| `verify_otp` | `trevo_commerce_core` | `api.py` | `auth` |
| `login` | `trevo_commerce_core` | `api.py` | `auth` |
| `forgot_password` | `trevo_commerce_core` | `api.py` | `auth` |
| `resend_otp` | `trevo_commerce_core` | `api.py` | `auth` |
| `reset_password` | `trevo_commerce_core` | `api.py` | `auth` |
| `change_password` | `trevo_commerce_core` | `api.py` | `auth` |
| `add_to_cart` | `trevo_commerce_core` | `api.py` | `cart` |
| `get_cart` | `trevo_commerce_core` | `api.py` | `cart` |
| `remove_from_cart` | `trevo_commerce_core` | `api.py` | `cart` |
| `update_cart_qty` | `trevo_commerce_core` | `api.py` | `cart` |
| `clear_cart` | `trevo_commerce_core` | `api.py` | `cart` |
| `toggle_wishlist` | `trevo_commerce_core` | `api.py` | `wishlist` |
| `get_wishlist` | `trevo_commerce_core` | `api.py` | `wishlist` |
| `remove_from_wishlist` | `trevo_commerce_core` | `api.py` | `wishlist` |
| `clear_wishlist` | `trevo_commerce_core` | `api.py` | `wishlist` |
| `get_filters` | `trevo_commerce_core` | `api.py` | `shop` |
| `get_products` | `trevo_commerce_core` | `api.py` | `shop` |
| `get_top_searches` | `trevo_commerce_core` | `api.py` | `search` |
| `get_home_highlights` | `trevo_commerce_core` | `api.py` | `shop` |
| `get_you_may_also_like` | `trevo_commerce_core` | `api.py` | `shop` |
| `get_product` | `trevo_commerce_core` | `api.py` | `shop` |
| `debug_items_count` | `trevo_commerce_core` | `api.py` | `shop` |
| `add_review` | `trevo_commerce_core` | `api.py` | `review_api` |
| `get_reviews` | `trevo_commerce_core` | `api.py` | `review_api` |
| `submit_contact_message` | `trevo_commerce_core` | `api.py` | `contact` |
| `get_legal_page` | `trevo_whitelabel_nepal` | `api.py` | `legal` |
| `get_about_us` | `trevo_whitelabel_nepal` | `api.py` | `legal` |
| `get_privacy_policy` | `trevo_whitelabel_nepal` | `api.py` | `legal` |
| `get_returns_and_exchanges` | `trevo_whitelabel_nepal` | `api.py` | `legal` |
| `get_faqs` | `trevo_whitelabel_nepal` | `api.py` | `legal` |
| `get_site_config` | `split_required` | `api.py` | `config` |
| `get_homepage_config` | `split_required` | `api.py` | `config` |
| `place_order` | `trevo_commerce_core` | `api.py` | `order` |
| `get_orders` | `trevo_commerce_core` | `api.py` | `order` |
| `get_order` | `trevo_commerce_core` | `api.py` | `order` |
| `get_payment_order_details` | `trevo_commerce_core` | `api.py` | `order` |
| `cancel_order` | `trevo_commerce_core` | `api.py` | `order` |
| `create_fulfilment_docs` | `trevo_commerce_ops` | `api.py` | `fulfilment` |
| `get_generated_docs` | `trevo_commerce_ops` | `api.py` | `fulfilment` |
| `get_ecommerce_orders_to_process` | `trevo_commerce_ops` | `api.py` | `fulfilment` |
| `create_bulk_ecommerce_picklists` | `trevo_commerce_ops` | `api.py` | `fulfilment` |
| `trigger_bulk_pdf_generation` | `trevo_commerce_ops` | `api.py` | `fulfilment` |
| `get_bulk_pdf_status` | `trevo_commerce_ops` | `api.py` | `fulfilment` |
| `get_low_stock_items` | `trevo_commerce_core` | `api.py` | `shop` |
| `get_payment_gateways` | `trevo_commerce_payments_nepal` | `api.py` | `payment_controller` |
| `initiate_payment_gateway` | `trevo_commerce_payments_nepal` | `api.py` | `payment_controller` |
| `verify_payment_gateway` | `trevo_commerce_payments_nepal` | `api.py` | `payments` |
| `post_install_health_check` | `trevo_architecture` | `api.py` | `post_install_health_check` |
| `calculate_cart_totals` | `trevo_commerce_core` | `api.py` | `checkout` |
| `validate_checkout` | `trevo_commerce_core` | `api.py` | `checkout` |
| `get_collection` | `trevo_commerce_core` | `api.py` | `collections` |
| `search_products` | `trevo_commerce_core` | `api.py` | `search` |
| `get_b2b_context` | `trevo_commerce_core` | `api.py` | `b2b` |
| `get_credit_summary` | `trevo_commerce_core` | `api.py` | `b2b` |
| `set_customer_credit_limit` | `trevo_commerce_core` | `api.py` | `b2b` |
| `test_cbms_connection` | `trevo_commerce_compliance_nepal` | `api.py` | `cbms` |
| `get_cbms_logs` | `trevo_commerce_compliance_nepal` | `api.py` | `cbms` |
| `esewa_payment_success` | `trevo_commerce_ops` | `api.py` | `fulfilment` |
| `esewa_payment_failure` | `trevo_commerce_ops` | `api.py` | `fulfilment` |
| `get_calendar_mode` | `trevo_commerce_core` | `api/settings.py` | `settings` |

### Source Python API Functions

#### `denimnation_ecommerce/denimnation_ecommerce/api.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `has_app_permission` | `` | `` |  |
| `get_profile` | `` | `frappe.whitelist(), standard_api_response` |  |
| `update_profile` | `full_name, phone` | `frappe.whitelist(), standard_api_response` |  |
| `get_loyalty_balance` | `` | `frappe.whitelist(), standard_api_response` |  |
| `get_provinces` | `` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `get_cities` | `province` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `get_delivery_locations` | `city` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `subscribe_newsletter` | `email` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `sign_up` | `email, full_name, contact, password, phone` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `verify_otp` | `email, otp` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `login` | `usr, pwd, guest_cart_guid` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `forgot_password` | `email` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `resend_otp` | `email, purpose` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `reset_password` | `email, otp, new_password` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `change_password` | `old_password, new_password` | `frappe.whitelist(), standard_api_response` |  |
| `add_to_cart` | `item_code, qty, guid` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `get_cart` | `guid` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `remove_from_cart` | `item_code, guid` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `update_cart_qty` | `item_code, qty, guid` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `clear_cart` | `guid` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `toggle_wishlist` | `item_code, guid` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `get_wishlist` | `guid` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `remove_from_wishlist` | `item_code, guid` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `clear_wishlist` | `guid` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `get_filters` | `` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `get_products` | `` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `get_top_searches` | `limit` | `frappe.whitelist(), standard_api_response` |  |
| `get_home_highlights` | `` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `get_you_may_also_like` | `item_code` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `get_product` | `item_code` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `debug_items_count` | `` | `frappe.whitelist(allow_guest=True), standard_api_response` | Debug endpoint to check database state for items. |
| `add_review` | `item_code, rating, comment` | `frappe.whitelist(), standard_api_response` |  |
| `get_reviews` | `item_code, page, page_size` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `submit_contact_message` | `full_name, email, message, phone, subject` | `frappe.whitelist(allow_guest=True)` |  |
| `get_legal_page` | `route` | `frappe.whitelist(allow_guest=True), standard_api_response` | Dynamic endpoint — works for any Legal Page route. |
| `get_about_us` | `` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `get_privacy_policy` | `` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `get_returns_and_exchanges` | `` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `get_faqs` | `` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `get_site_config` | `` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `get_homepage_config` | `` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `place_order` | `full_name, delivery_location, delivery_type, payment_method, contact, remark, reference_code, cod_value, coupon, loyalty_points, guid` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `get_orders` | `page, page_size` | `frappe.whitelist(), standard_api_response` |  |
| `get_order` | `order_id` | `frappe.whitelist(), standard_api_response` |  |
| `get_payment_order_details` | `order_id` | `frappe.whitelist(), standard_api_response` |  |
| `cancel_order` | `order_id` | `frappe.whitelist(), standard_api_response` |  |
| `create_fulfilment_docs` | `pick_list_name` | `frappe.whitelist()` |  |
| `get_generated_docs` | `pick_list_name` | `frappe.whitelist()` |  |
| `get_ecommerce_orders_to_process` | `` | `frappe.whitelist()` |  |
| `create_bulk_ecommerce_picklists` | `order_names` | `frappe.whitelist()` |  |
| `trigger_bulk_pdf_generation` | `pick_list_name, doctype` | `frappe.whitelist()` |  |
| `get_bulk_pdf_status` | `pick_list_name` | `frappe.whitelist()` |  |
| `get_low_stock_items` | `threshold, warehouse, company, limit` | `frappe.whitelist(), standard_api_response` |  |
| `get_payment_gateways` | `` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `initiate_payment_gateway` | `gateway, amount, order_id, order_name, return_url, customer_info` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `verify_payment_gateway` | `gateway, payload, pidx` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `post_install_health_check` | `` | `frappe.whitelist(), standard_api_response` |  |
| `calculate_cart_totals` | `coupon, delivery_place, loyalty_points, guid` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `validate_checkout` | `delivery_location, delivery_type, payment_method, coupon, guid` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `get_collection` | `collection_id, route` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `search_products` | `query` | `frappe.whitelist(allow_guest=True), standard_api_response` |  |
| `get_b2b_context` | `` | `frappe.whitelist(), standard_api_response` |  |
| `get_credit_summary` | `customer` | `frappe.whitelist(), standard_api_response` | Returns credit limit, outstanding, and available credit for a B2B customer. |
| `set_customer_credit_limit` | `customer, credit_limit, company` | `frappe.whitelist(), standard_api_response` | Admin: Set a per-customer credit limit using ERPNext's native credit_limits table. |
| `test_cbms_connection` | `` | `frappe.whitelist(), standard_api_response` | Admin: Test connectivity to IRD CBMS endpoint. |
| `get_cbms_logs` | `limit` | `frappe.whitelist(), standard_api_response` | Admin: Retrieve recent CBMS sync audit logs. |
| `esewa_payment_success` | `order_id, reference, transaction_uid` | `frappe.whitelist(allow_guest=True), standard_api_response` | Public callback endpoint for eSewa success handling. |
| `esewa_payment_failure` | `order_id, reference, message` | `frappe.whitelist(allow_guest=True), standard_api_response` | Public callback endpoint for eSewa failure handling. |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/auth.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `_generate_otp` | `` | `` |  |
| `_normalize_otp` | `otp` | `` |  |
| `_send_otp_response` | `otp, email, purpose` | `` |  |
| `_enforce_resend_cooldown` | `email, purpose` | `` |  |
| `_set_signup_otp` | `doc` | `` |  |
| `_set_reset_otp` | `email` | `` |  |
| `signup` | `email, full_name, contact, password, phone` | `` |  |
| `verify_signup_otp` | `email, otp` | `` |  |
| `forgot_password` | `email` | `` |  |
| `resend_otp` | `email, purpose` | `` |  |
| `verify_forgot_password_otp` | `email, otp, new_password` | `` |  |
| `change_password` | `old_password, new_password` | `` |  |
| `login` | `usr, pwd, guest_cart_guid` | `` |  |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/b2b.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `get_customer_b2b_context` | `user` | `` | Returns B2B specific metadata for the current user/customer: |
| `_get_company` | `settings` | `` | Resolve company from settings or default. |
| `_get_customer_doc` | `customer` | `` |  |
| `resolve_credit_limit` | `customer, company, settings` | `` | Priority: |
| `get_customer_payment_terms_template` | `customer, settings` | `` |  |
| `get_credit_details` | `customer, company` | `` | Bridge to ERPNext's native credit limit calculation. |
| `get_erpnext_loyalty_context` | `customer, loyalty_program, company` | `` | Use ERPNext's native Loyalty Program infrastructure to return balance. |
| `check_credit_availability` | `customer, order_amount, settings` | `` | Check if order_amount + outstanding exceeds credit limit. |
| `is_b2b_customer` | `customer, user, settings` | `` |  |
| `set_customer_credit_limit` | `customer, credit_limit, company` | `frappe.whitelist()` | Admin API: Set a per-customer credit limit for B2B wholesale accounts. |
| `get_credit_summary` | `customer` | `frappe.whitelist()` | Returns credit summary for a B2B customer. |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/cart.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `_get_cart_identifier` | `user, guid` | `` |  |
| `get_or_create_cart` | `user, guid` | `` |  |
| `add_to_cart` | `item_code, qty, guid` | `` |  |
| `update_cart` | `item_code, qty, guid` | `` |  |
| `clear_cart` | `guid` | `` |  |
| `merge_guest_cart` | `user, guid` | `` |  |
| `get_cart` | `guid` | `` |  |
| `_stock_state` | `item_code, qty` | `` |  |
| `_validate_b2b_credit_for_cart` | `cart, user` | `` |  |
| `_cart_details` | `cart` | `` |  |
| `abandoned_cart_recovery` | `` | `` |  |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/cbms.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `_get_bridge_utils` | `` | `` |  |
| `sync_invoice_to_ird` | `doc, method` | `` | doc_event hook: on_submit of Sales Invoice. |
| `sync_return_to_ird` | `doc, method` | `` | doc_event hook: on_cancel of Sales Invoice. |
| `_sync_to_cbms` | `doc, is_return` | `` | Core logic to build payload and POST to IRD. |
| `build_ird_payload` | `doc, settings, is_return` | `` | Constructs JSON payload for IRD.  |
| `_build_ird_items` | `doc, vat_rate` | `` |  |
| `_get_doc_rows` | `doc, fieldname` | `` |  |
| `_get_cbms_password` | `settings` | `` | Return the plaintext CBMS password, supporting both encrypted and data fields. |
| `_get_bs_date` | `ad_date` | `` | Convert stored AD date to BS for CBMS payloads. |
| `_get_fiscal_year_bs` | `ad_date` | `` | Return the Nepali fiscal year in IRD-friendly format. |
| `_post_to_ird` | `invoice_name, payload, settings` | `` |  |
| `_parse_ird_response` | `resp` | `` |  |
| `_extract_ird_code` | `resp, response_data` | `` |  |
| `_is_successful_ird_response` | `resp, response_data, ird_code` | `` |  |
| `_map_ird_response_code` | `response_data, code` | `` |  |
| `_log_cbms` | `invoice_name, status, message, response_data, payload` | `` |  |
| `_get_cbms_headers` | `` | `` |  |
| `_is_retryable_cbms_error` | `error` | `` |  |
| `_make_json_safe` | `value` | `` |  |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/checkout.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `_is_cbms_active` | `settings` | `` | Return True only when CBMS is enabled AND the connection is verified Active. |
| `_assert_no_zero_rate` | `item_code, rate, context` | `` | Hard-block any line-item rate of zero on a CBMS-active system. |
| `_resolve_price_list` | `customer_name, settings` | `` | Return the correct selling price list for this customer. |
| `_get_item_price_from_list` | `item_code, price_list` | `` | Fetch rate from a specific price list; fall back to standard_rate. |
| `_get_item_value` | `item_code, fieldname` | `` |  |
| `_get_effective_price` | `item_code, price_list` | `` |  |
| `_get_valid_options_from_settings` | `settings, field, fallback` | `` |  |
| `_get_public_payment_methods` | `settings, user` | `` |  |
| `_get_bogo_rules` | `settings` | `` |  |
| `_bogo_offers_active` | `settings` | `` |  |
| `_delivery_charges_enabled` | `settings` | `` |  |
| `_get_cart_doc` | `guid` | `` |  |
| `_apply_weighted_bogo` | `cart_items, bogo_rules, cbms_active` | `` | CBMS-safe BOGO logic. |
| `calculate_cart_totals` | `coupon, delivery_place, loyalty_points, guid, customer_name, price_list` | `` |  |
| `validate_coupon` | `coupon_code, user, total, cart_items, settings` | `` |  |
| `get_delivery_charge` | `location_name, total, settings` | `` |  |
| `calculate_loyalty_discount` | `user, points_to_redeem, settings` | `` | Loyalty discount is always a HEADER-LEVEL amount — it is applied to the |
| `_get_customer_total_spent` | `user` | `` |  |
| `validate_checkout` | `delivery_location, delivery_type, payment_method, coupon, guid` | `` |  |
| `_get_company_from_settings` | `settings` | `` |  |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/collections.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `get_collection` | `collection_id, route` | `` | Fetch products for a collection defined by Ecommerce Collection doctype. |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/config.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `_cache_get` | `key` | `` |  |
| `_cache_set` | `key, value, ttl` | `` |  |
| `_clean_email` | `value` | `` |  |
| `_is_valid_email` | `value` | `` |  |
| `get_default_company_email` | `` | `` | Resolve the best available company-facing email address. |
| `invalidate_config_cache` | `doc, method` | `` |  |
| `_revalue_loyalty_balances` | `old_point_value, new_point_value` | `` |  |
| `handle_ecommerce_settings_update` | `doc, method` | `` |  |
| `_as_lines` | `value` | `` |  |
| `_json_list` | `value` | `` |  |
| `_normalize_mega_columns` | `value` | `` |  |
| `_normalize_mega_cards` | `value` | `` |  |
| `_enabled_gateway_payment_methods` | `settings` | `` |  |
| `_available_payment_methods` | `settings` | `` |  |
| `_normalize_loyalty_tiers` | `settings` | `` |  |
| `_normalize_bogo_rules` | `settings` | `` |  |
| `_normalize_featured_collection_items` | `doc` | `` |  |
| `_value` | `doc, fieldname` | `` |  |
| `_get_single_child_rows` | `doc, fieldname, child_doctype, fields` | `` |  |
| `_get_site_config_rows` | `doc, fieldname, child_doctype, fields` | `` |  |
| `_normalize_legal_links` | `doc` | `` |  |
| `_normalize_footer_link_items` | `doc` | `` |  |
| `_normalize_footer_link_columns` | `doc` | `` |  |
| `_normalize_homepage_components` | `doc` | `` |  |
| `_get_single` | `doctype` | `` | Robustly fetch a Single DocType. Prefer ``get_single`` so tests can |
| `get_site_config` | `` | `` | Returns site-wide config: branding, colors, navbar, footer (with stores), |
| `get_homepage_config` | `` | `` | Returns full homepage content config: hero slides, featured section, |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/contact.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `submit_contact_message` | `full_name, email, message, phone, subject` | `standard_api_response` |  |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/errors.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `handle_api_error` | `e` | `` | Centralized error handler for API whitelisted functions. |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/filters.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `get_available_filters` | `category` | `` | Returns a dictionary of available filter values for the storefront. |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/fulfilment.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `_is_sales_order_ready_for_fulfilment` | `so_doc` | `` | Only allow fulfilment when payment state is actually fulfilment-ready. |
| `create_fulfilment_docs` | `pick_list_name` | `frappe.whitelist()` | For a submitted Pick List: |
| `_make_delivery_note` | `so_name` | `` |  |
| `_make_sales_invoice` | `so_name` | `` |  |
| `ensure_sales_invoice_for_paid_order` | `so_name` | `` | Create and submit the Sales Invoice as soon as payment is confirmed. |
| `_ensure_mode_of_payment_account` | `mop_name, company, account_name` | `` | Ensure the given MOP has a default account row for the company. |
| `get_generated_docs` | `pick_list_name` | `frappe.whitelist()` |  |
| `get_ecommerce_orders_to_process` | `` | `frappe.whitelist()` | Returns all submitted ecommerce Sales Orders that haven't been picked yet. |
| `create_bulk_ecommerce_picklists` | `order_names` | `frappe.whitelist()` | Creates a consolidated Pick List for the provided order names. |
| `move_to_picking` | `so_name` | `frappe.whitelist()` | Bridges the gap between Stock Reservation and Physical Picking. |
| `_unreserve_sales_order` | `so_name` | `` | Cancels all Stock Reservation Entries for a given SO. |
| `_create_pick_list_for_so` | `so_doc` | `` | Helper to create a Pick List for a single Sales Order. |
| `handle_pick_list_handover` | `doc, method` | `` | Global Hook: Runs before Pick List Validation/Submission. |
| `handle_sales_order_flagging` | `doc, method` | `frappe.whitelist()` | Evaluates all active Sales Order Flag Rules against the document. |
| `trigger_bulk_pdf_generation` | `pick_list_name, doctype` | `frappe.whitelist()` | Resolves doc names for the given doctype from a Pick List. |
| `_publish_bulk_pdf_update` | `event_name, payload, user` | `` |  |
| `_get_internal_pdf_base_url` | `` | `` |  |
| `_set_bulk_pdf_status` | `pick_list_name, payload, user, event_name` | `` |  |
| `_enqueue_bulk_pdf_job` | `pick_list_name, doctype, names, user` | `` |  |
| `cancel_sales_order_reservations` | `so_name` | `` | Public wrapper for reservation cleanup used by payment failure flows. |
| `get_bulk_pdf_status` | `pick_list_name` | `frappe.whitelist()` |  |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/legal.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `_cache_get` | `key` | `` |  |
| `_cache_set` | `key, value, ttl` | `` |  |
| `_get_legal_gallery_images` | `page_name` | `` |  |
| `invalidate_legal_cache` | `doc, method` | `` | Clears legal page cache. |
| `invalidate_faq_cache` | `doc, method` | `` | Called from doc_events on FAQ / FAQ Item save/delete. |
| `get_legal_page` | `route` | `` | Dynamic legal page resolver. |
| `get_about_us` | `` | `` |  |
| `get_privacy_policy` | `` | `` |  |
| `get_returns_and_exchanges` | `` | `` |  |
| `_get_page_by_route` | `route` | `` |  |
| `get_faq_config` | `` | `` |  |
| `get_faqs` | `` | `` | Returns all FAQ groups with their questions. Cached for 30 minutes. |
| `get_faqs_payload` | `` | `` |  |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/mailing.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `send_pretty_email` | `recipients, subject, content_html, template_name, sender` | `` | Higher-level wrapper for frappe.sendmail to wrap content in a  |
| `send_otp_email` | `email, otp, purpose` | `` | Send a pretty verification code email. |
| `send_cart_recovery_email` | `email, items, coupon_code, discount_percent, sender` | `` | Send a pretty cart abandonment reminder with a discount. |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/order.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `_get_valid_options` | `field, fallback` | `` | Read allowed values from Ecommerce Settings. |
| `_get_payment_methods` | `settings, user` | `` |  |
| `_get_item_row` | `filters, fields` | `` |  |
| `_get_item_values` | `item_code, fields` | `` |  |
| `_get_effective_price` | `item_code, price_list` | `` |  |
| `place_order` | `full_name, delivery_location, delivery_type, payment_method, contact, remark, reference_code, cod_value, coupon, loyalty_points, guid` | `` |  |
| `ensure_pending_payment_reserves_stock` | `doc, method` | `` | Keep stock reserved for ecommerce orders that are waiting on payment. |
| `get_orders` | `page, page_size` | `` |  |
| `get_order` | `order_id` | `` |  |
| `get_payment_order_details` | `order_id` | `` | Return the payment-relevant fields for the current customer's Sales Order. |
| `cancel_order` | `order_id` | `` |  |
| `_check_stock` | `cart_items, company, settings` | `` |  |
| `_get_or_create_customer` | `user, full_name, contact` | `` |  |
| `_get_user_customer` | `` | `` | Return current user's linked ecommerce Customer name or None. |
| `_get_owned_order` | `order_id` | `` | Return a Sales Order only if it belongs to the current ecommerce customer. |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/payment_controller.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `_get_password_value` | `settings, fieldname, fallback` | `` |  |
| `_get_khalti_secret_key` | `settings` | `` |  |
| `initiate_payment` | `method, amount, order_id` | `frappe.whitelist(allow_guest=True)` | Initiate a payment request for eSewa or Khalti. |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/payments.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `_get_password_value` | `settings, fieldname, fallback` | `` |  |
| `_get_khalti_secret_key` | `settings` | `` |  |
| `_compat_return_url` | `settings` | `` |  |
| `_gateway_enabled` | `settings, gateway` | `` |  |
| `build_payment_portal_url` | `path, query` | `` | Build a URL for the payment portal, incorporating the current site's base URL. |
| `_strip_trailing_slash` | `value` | `` |  |
| `_normalize_absolute_url` | `value` | `` |  |
| `_build_url` | `base_url, path` | `` |  |
| `_resolve_portal_urls` | `settings` | `` |  |
| `get_payment_portal_config` | `` | `` | Return the base configuration for the payment portal. |
| `get_public_gateway_settings` | `` | `` | Return enabled gateways and sandbox mode status. |
| `initiate_payment_gateway` | `gateway, amount, order_id, order_name, return_url, customer_info` | `` | Backward-compatible helper kept for the legacy test and API surface. |
| `_get_base_url` | `` | `` |  |
| `verify_esewa_payment` | `payload` | `` | Verify eSewa v2 payment status. |
| `mark_esewa_payment_success` | `order_id, reference, transaction_uid` | `` |  |
| `mark_esewa_payment_failure` | `order_id, reference, message` | `` |  |
| `lookup_khalti_payment` | `pidx` | `` | Verify Khalti payment status via pidx. |
| `mark_khalti_payment_success` | `order_id, reference, transaction_uid` | `` |  |
| `mark_khalti_payment_failure` | `order_id, reference, message` | `` |  |
| `_mark_order_paid` | `order_id, gateway, reference, transaction_uid` | `` |  |
| `_mark_order_failed` | `order_id, gateway, reference, message` | `` |  |
| `_update_payment_row` | `order_id, gateway, status, reference` | `` |  |
| `_create_payment_log` | `so_doc, gateway, status, reference, transaction_uid, message` | `` |  |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/price_list_manager.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `get_default_currency` | `` | `` |  |
| `get_default_selling_price_list` | `` | `` |  |
| `ensure_price_list` | `price_list_name, currency, enabled, selling` | `` |  |
| `ensure_ecommerce_price_list` | `` | `` |  |
| `get_preferred_b2b_price_list` | `` | `` |  |
| `normalize_ecommerce_settings` | `doc` | `` |  |
| `get_ecommerce_item_rate` | `item_doc` | `` |  |
| `sync_item_to_ecommerce_price_list` | `item_doc, method, item_code` | `` |  |
| `sync_all_items_to_ecommerce_price_list` | `` | `` |  |
| `setup_ecommerce_pricing` | `` | `` |  |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/pricing.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `get_default_selling_price_list` | `` | `` |  |
| `is_ecommerce_price_list` | `price_list` | `` |  |
| `_get_item_rows` | `item_codes` | `` |  |
| `_get_price_lookup` | `item_codes, price_lists` | `` |  |
| `_resolve_price_payload` | `item_row, price_list, fallback_price_list, price_lookup` | `` |  |
| `get_pricing_map` | `item_codes, price_list, fallback_price_list` | `` |  |
| `get_item_pricing` | `item_code, price_list, fallback_price_list` | `` |  |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/profile.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `get_profile` | `` | `` | Returns the logged-in user's profile and loyalty balance. |
| `update_profile` | `full_name, phone` | `` | Updates the logged-in user's name and phone number. |
| `get_loyalty_balance` | `` | `` | Returns the current loyalty points balance for the logged-in user. |
| `get_provinces` | `` | `` | Returns all provinces available for delivery. |
| `get_cities` | `province` | `` | Returns cities, optionally filtered by province. |
| `get_delivery_locations` | `city` | `` | Returns delivery locations with charges, optionally filtered by city. |
| `subscribe_newsletter` | `email` | `` | Subscribe an email to the Denimnation newsletter. |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/promo.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `apply_promotions` | `cart_items, coupon_code` | `` | Main entry point for applying all promotions: |
| `get_loyalty_discount` | `customer, points_to_redeem, total_amount` | `` | Calculates discount from loyalty points based on ERPNext program rules. |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/review_api.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `_recalculate_rating` | `item_code` | `` |  |
| `add_review` | `item_code, rating, comment` | `frappe.whitelist()` | Add or update a review for an item. One review per user per item. |
| `get_reviews` | `item_code, page, page_size` | `frappe.whitelist(allow_guest=True)` | Get paginated reviews for an item. |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/search.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `_settings` | `` | `` |  |
| `_normalize_search_key` | `query` | `` |  |
| `record_search_query` | `query, result_count` | `` | Persist a search query for top-search analytics when tracking is enabled. |
| `get_top_searches` | `limit` | `` |  |
| `search_products` | `query` | `` | Returns up to 10 products ranked by relevance. |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/shop.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `_cache_get` | `key` | `` |  |
| `_cache_set` | `key, value, ttl` | `` |  |
| `_cache_set_compat` | `key, value, ttl, legacy_key` | `` |  |
| `_get_item_fields` | `` | `` |  |
| `_get_item_row` | `filters, fields` | `` |  |
| `_resolve_template_code` | `item_code` | `` | Resolve a variant item to its parent template code when available. |
| `_get_item_rows` | `filters, or_filters, order_by` | `` |  |
| `_get_price_map` | `item_codes` | `` |  |
| `_get_attribute_map` | `item_codes` | `` |  |
| `_get_aggregated_attributes` | `template_code, variant_codes` | `` | Aggregate unique attributes from all variants of a template, using Item Attribute doctype. |
| `_get_attribute_images` | `item_code` | `` | Get attribute images for an item. |
| `_get_item_group_hierarchy` | `item_group` | `` |  |
| `_get_storefront_price_list` | `` | `` |  |
| `_serialize_item_record` | `item, price_map, attr_map, pricing_map` | `` |  |
| `_build_catalog_payload` | `items, page, page_size` | `` |  |
| `_apply_pricing_rows` | `rows, price_list` | `` |  |
| `invalidate_shop_cache` | `doc, method` | `` |  |
| `invalidate_item_suggestions` | `item_code` | `` |  |
| `_get_stock_qty` | `item_code, company` | `` | Returns available to sell qty (actual_qty - reserved_qty). |
| `_get_warehouse_stock` | `item_code, warehouse` | `` | Helper to get stock for a specific warehouse tree (handles group warehouses). |
| `_enrich_with_stock` | `items, company` | `` | Add remaining_qty to a list of item dicts. |
| `_default_stock_warehouse` | `item_code, company` | `` |  |
| `_available_stock_qty` | `item_code, warehouse, company` | `` |  |
| `get_item_stock_status` | `item_code, warehouse, company` | `` |  |
| `get_low_stock_items` | `threshold, warehouse, company, limit` | `` |  |
| `get_filters` | `` | `` |  |
| `get_products` | `` | `` |  |
| `get_product` | `item_code` | `` | Full product detail for the storefront product page. |
| `get_home_highlights` | `` | `` |  |
| `_fetch_curated_suggestion` | `flag, order_by, exclude_codes, category` | `` |  |
| `_get_curated_suggestions` | `template_code, exclude_codes, category` | `` |  |
| `get_you_may_also_like` | `item_code` | `` |  |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/utils.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `clean_response_data` | `data` | `` | Recursively removes internal Frappe fields from dictionaries/lists. |
| `standard_api_response` | `func` | `` | Decorator to ensure consistent API response structure and error handling. |
| `cache_response` | `timeout` | `` | Decorator to cache whitelisted API responses in Frappe's Redis cache. |

#### `denimnation_ecommerce/denimnation_ecommerce/api_logic/wishlist.py`

| Function | Args | Decorators | Notes / Docstring |
|---|---|---|---|
| `_get_wishlist_identifier` | `user, guid` | `` |  |
| `get_or_create_wishlist` | `user, guid` | `` |  |
| `toggle_wishlist` | `item_code, guid` | `` |  |
| `get_wishlist` | `guid` | `` |  |
| `clear_wishlist` | `guid` | `` |  |
| `remove_from_wishlist` | `item_code, guid` | `` |  |
| `_wishlist_details` | `wl` | `` |  |

---

## DenimNation Reports and Desk Surfaces

### Low Stock Items

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/report/low_stock_items/low_stock_items.json`
- Ref DocType: `Item`
- Type: `Script Report`
- Roles: `Ecommerce Manager`, `Sales Manager`, `Stock Manager`, `System Manager`

### Top 5 Ecommerce Best Sellers

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/report/top_5_ecommerce_best_sellers/top_5_ecommerce_best_sellers.json`
- Ref DocType: `Sales Order`
- Type: `Script Report`
- Roles: `Ecommerce Manager`, `Sales Manager`, `Stock Manager`, `System Manager`

### Top 5 Ecommerce Searches

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/report/top_5_ecommerce_searches/top_5_ecommerce_searches.json`
- Ref DocType: `Ecommerce Search Analytics`
- Type: `Script Report`
- Roles: `Ecommerce Manager`, `Sales Manager`, `System Manager`

### Unfulfilled Sales Order Items

- Path: `denimnation_ecommerce/denimnation_ecommerce/denimnation_ecommerce/report/unfulfilled_sales_order_items/unfulfilled_sales_order_items.json`
- Ref DocType: `Sales Order`
- Type: `Script Report`
- Roles: `Ecommerce Manager`, `Sales Manager`, `Stock Manager`, `System Manager`

Additional DenimNation desk surfaces from catalog: dashboard charts `7_day_ecommerce_order_volume`, `top_5_ecommerce_best_sellers`, `top_5_ecommerce_searches`; number cards `abandoned_carts_(24h)`, `low_stock_items`, `today's_ecommerce_orders`, `today's_ecommerce_revenue`; workspace `ecommerce_command_center`.

---

## Nepal Compliance Reference Patterns

These are reference-only pattern surfaces. Do not copy their implementation; implement Trevo-owned alternatives.

| Pattern | Type | Proposed Owner | Notes |
|---|---|---|---|
| `nepal_compliance/doctype/cbms_settings` | doctype_pattern | `trevo_commerce_compliance_nepal` | Reference pattern only. Do not copy GPL DocType JSON directly. |
| `nepal_compliance/doctype/ird_certification` | doctype_pattern | `trevo_commerce_compliance_nepal` | Reference pattern only. Do not copy GPL DocType JSON directly. |
| `nepal_compliance/doctype/nepal_compliance_doctype` | doctype_pattern | `trevo_accounting_nepal` | Reference pattern only. Do not copy GPL DocType JSON directly. |
| `nepal_compliance/doctype/nepal_compliance_role` | doctype_pattern | `trevo_accounting_nepal` | Reference pattern only. Do not copy GPL DocType JSON directly. |
| `nepal_compliance/doctype/nepal_compliance_settings` | doctype_pattern | `trevo_accounting_nepal` | Reference pattern only. Do not copy GPL DocType JSON directly. |
| `api/employee_benefit_claim.py` | api_pattern | `reference_only` | Use naming, validation, and focused helper patterns only. |
| `overrides/custom_sales_invoice.py` | override_pattern | `reference_only` | Shows how to extend ERPNext core documents without cloning the originals. |
| `overrides/employee_benefit_claim.py` | override_pattern | `reference_only` | Shows how to extend ERPNext core documents without cloning the originals. |
| `overrides/salary_slip.py` | override_pattern | `reference_only` | Shows how to extend ERPNext core documents without cloning the originals. |
| `overrides/salary_structure.py` | override_pattern | `reference_only` | Shows how to extend ERPNext core documents without cloning the originals. |
| `custom_code/holiday_list` | custom_code_pattern | `reference_only` | Pattern for domain-specific extension packages. |
| `custom_code/leave_allocation` | custom_code_pattern | `reference_only` | Pattern for domain-specific extension packages. |
| `custom_code/leave_type` | custom_code_pattern | `reference_only` | Pattern for domain-specific extension packages. |
| `custom_code/payroll` | custom_code_pattern | `reference_only` | Pattern for domain-specific extension packages. |
| `nepal_compliance/report/audit_log` | report | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/report/audit_trail` | report | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/report/balance_confirmation` | report | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/report/landing_cost_voucher` | report | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/report/materialized_report` | report | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/report/monthly_purchase_register` | report | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/report/monthly_sales_register` | report | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/report/party_wise_purchase_register` | report | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/report/party_wise_sales_register` | report | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/report/purchase_register_ird` | report | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/report/purchase_return_register_ird` | report | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/report/purchase_return_vat_register` | report | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/report/purchase_vat_register` | report | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/report/sales_cancellation_register` | report | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/report/sales_register_ird` | report | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/report/sales_return_register_ird` | report | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/report/sales_return_vat_register` | report | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/report/sales_vat_register` | report | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/report/vat_return_report` | report | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/workspace/nepal_compliance` | workspace | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/print_format/invoice_nepal_compliance` | print_format | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/print_format/invoice_nepal_compliance_copy` | print_format | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/print_format/purchase_invoice_nepal_compliance` | print_format | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `nepal_compliance/print_format/sales_invoice_nepal_compliance` | print_format | `reference_only` | Useful as reporting/workspace organization pattern only. |
| `setup/install.py` | setup_pattern | `reference_only` | Use setup sequencing and focused install hooks as pattern only. |
| `setup/uninstall.py` | setup_pattern | `reference_only` | Use setup sequencing and focused install hooks as pattern only. |
| `public/css` | public | `reference_only` | Use folder layout and separation ideas only. |
| `public/icon` | public | `reference_only` | Use folder layout and separation ideas only. |
| `public/js` | public | `reference_only` | Use folder layout and separation ideas only. |
| `public/node_modules` | public | `reference_only` | Use folder layout and separation ideas only. |
| `templates/__init__.py` | templates | `reference_only` | Use folder layout and separation ideas only. |
| `templates/pages` | templates | `reference_only` | Use folder layout and separation ideas only. |
| `www/__init__.py` | www | `reference_only` | Use folder layout and separation ideas only. |

### Compliance Concepts to Preserve

- Dedicated compliance settings rather than dumping tax/IRD fields into ecommerce settings.
- Explicit install/uninstall sequencing for custom fields, roles, and workspaces.
- Core document extension through hooks/overrides rather than cloning ERPNext DocTypes.
- IRD/VAT reports organized for Accounts and Compliance roles.
- Nepali date conversion with a robust bridge and fallback behavior.
- Clear public vs private desk surfaces.

---

## Trevo Target App Inventory

### `trevo_accounting_nepal`

- DocTypes: 0
- Reports: 0
- Workspaces: 0
- Python files with functions: 5

#### Python Function Inventory

##### `trevo_architecture/apps/trevo_accounting_nepal/api.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `get_vat_summary` | `` | `frappe.whitelist()` |  |
| `get_sales_vat_register` | `` | `frappe.whitelist()` |  |
| `get_purchase_vat_register` | `` | `frappe.whitelist()` |  |
| `get_bs_date` | `` | `frappe.whitelist(allow_guest=True)` |  |
| `get_accounting_status` | `` | `frappe.whitelist(allow_guest=True)` |  |

##### `trevo_architecture/apps/trevo_accounting_nepal/config/desktop.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `get_data` | `` | `` |  |

##### `trevo_architecture/apps/trevo_accounting_nepal/trevo_accounting_nepal/api_logic/nepali_date.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `ad_to_bs` | `ad_date` | `` | Convert AD date to BS string YYYY.MM.DD |
| `bs_fiscal_year` | `ad_date` | `` | Return BS fiscal year string e.g. 2082.083 |
| `get_current_bs_date` | `` | `` | Return current date in BS as dict {year, month, day} |
| `get_bs_date_api` | `ad_date` | `frappe.whitelist(allow_guest=True)` | API: convert AD date to BS |

##### `trevo_architecture/apps/trevo_accounting_nepal/trevo_accounting_nepal/api_logic/vat.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `_get_settings` | `` | `` |  |
| `get_vat_summary` | `from_date, to_date, company` | `` | Return VAT summary for the given date range. |
| `get_sales_vat_register` | `from_date, to_date, company` | `` | Nepal Sales VAT Register. |
| `get_purchase_vat_register` | `from_date, to_date, company` | `` | Nepal Purchase VAT Register. |
| `validate_nepal_accounting_entry` | `doc, method` | `` | Validate Nepal accounting entries — PAN requirement and backdating. |
| `on_sales_invoice_submit` | `doc, method` | `` | On Sales Invoice submit — add BS date to custom field if present. |
| `_check_pan_for_vat_invoice` | `doc` | `` | Warn if a Sales Invoice above threshold has no buyer PAN. |
| `_check_backdating` | `doc` | `` | Prevent backdated entries beyond allowed threshold. |

##### `trevo_architecture/apps/trevo_accounting_nepal/trevo_accounting_nepal/report/sales_register_ird/sales_register_ird.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `execute` | `filters` | `` | Sales Register IRD - Nepal Compliance Report |
| `get_data` | `filters` | `` |  |
| `get_columns` | `` | `` |  |

### `trevo_commerce_compliance_nepal`

- DocTypes: 0
- Reports: 0
- Workspaces: 0
- Python files with functions: 5

#### Python Function Inventory

##### `trevo_architecture/apps/trevo_commerce_compliance_nepal/api.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `sync_invoice` | `invoice_name` | `frappe.whitelist()` |  |
| `get_compliance_status` | `` | `frappe.whitelist(allow_guest=True)` |  |

##### `trevo_architecture/apps/trevo_commerce_compliance_nepal/config/desktop.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `get_data` | `` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_compliance_nepal/trevo_commerce_compliance_nepal/api_logic/cbms.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `_get_settings` | `` | `` |  |
| `sync_invoice_to_ird` | `doc, method` | `` | doc_event hook: Sales Invoice on_submit. |
| `sync_return_to_ird` | `doc, method` | `` | doc_event hook: Sales Invoice on_cancel. |
| `_sync_to_cbms` | `doc, is_return` | `` |  |
| `_build_ird_payload` | `doc, settings, is_return` | `` |  |
| `_build_ird_items` | `doc, vat_rate` | `` |  |
| `_get_cbms_password` | `settings` | `` |  |
| `_get_bs_date` | `ad_date` | `` | Convert AD date to BS for CBMS payloads. Trevo-owned conversion. |
| `_get_fiscal_year_bs` | `ad_date` | `` |  |
| `_post_to_ird` | `invoice_name, payload, settings` | `` |  |
| `_parse_ird_response` | `resp` | `` |  |
| `_extract_ird_code` | `resp, response_data` | `` |  |
| `_is_successful_ird_response` | `resp, response_data, ird_code` | `` |  |
| `_map_ird_response_code` | `response_data, code` | `` |  |
| `_log_cbms` | `invoice_name, status, message, response_data, payload` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_compliance_nepal/trevo_commerce_compliance_nepal/api_logic/nepali_date_utils.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `ad_to_bs` | `ad_date` | `` | Convert AD (Gregorian) date to BS (Bikram Sambat) date. |
| `bs_to_ad` | `bs_date` | `` | Convert BS (Bikram Sambat) date to AD (Gregorian) date. |
| `_approximate_ad_to_bs` | `ad_date` | `` | Approximate AD to BS conversion (fallback when nepali_date_bridge unavailable). |
| `_approximate_bs_to_ad` | `bs_date` | `` | Approximate BS to AD conversion (fallback). |
| `bs_fiscal_year` | `ad_date` | `` | Get the Nepali fiscal year for a given date. |
| `format_bs_date` | `bs_date, format_string` | `` | Format a BS date string with month names. |
| `format_bs_date_ne` | `bs_date` | `` | Format BS date in Nepali (Devanagari). |
| `get_bs_today` | `` | `` | Get today's date in BS format. |
| `get_bs_month_name` | `month_number` | `` | Get BS month name for a month number (1-12). |
| `get_bs_weekday` | `ad_date` | `` | Get the weekday name for a date in BS calendar. |
| `validate_bs_date` | `bs_date` | `` | Validate a BS date string. |
| `get_fiscal_year_dates` | `fiscal_year` | `` | Get the start and end dates for a Nepali fiscal year. |
| `is_within_fiscal_year` | `ad_date, fiscal_year` | `` | Check if a date falls within a fiscal year. |
| `get_compliance_date_string` | `ad_date, settings` | `` | Get date string formatted for Nepal compliance documents. |

##### `trevo_architecture/apps/trevo_commerce_compliance_nepal/trevo_commerce_compliance_nepal/report/cbms_sync_status/cbms_sync_status.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `execute` | `filters` | `` | CBMS Sync Status Report |
| `get_columns` | `` | `` |  |
| `get_data` | `filters` | `` |  |

### `trevo_commerce_core`

- DocTypes: 0
- Reports: 0
- Workspaces: 0
- Python files with functions: 22

#### Python Function Inventory

##### `trevo_architecture/apps/trevo_commerce_core/api.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `signup` | `` | `frappe.whitelist(allow_guest=True)` |  |
| `verify_signup_otp` | `` | `frappe.whitelist(allow_guest=True)` |  |
| `login` | `` | `frappe.whitelist(allow_guest=True)` |  |
| `forgot_password` | `` | `frappe.whitelist(allow_guest=True)` |  |
| `resend_otp` | `` | `frappe.whitelist(allow_guest=True)` |  |
| `verify_forgot_password_otp` | `` | `frappe.whitelist(allow_guest=True)` |  |
| `change_password` | `` | `frappe.whitelist()` |  |
| `get_cart` | `` | `frappe.whitelist(allow_guest=True)` |  |
| `add_to_cart` | `` | `frappe.whitelist(allow_guest=True)` |  |
| `update_cart` | `` | `frappe.whitelist(allow_guest=True)` |  |
| `clear_cart` | `` | `frappe.whitelist(allow_guest=True)` |  |
| `place_order` | `` | `frappe.whitelist(allow_guest=True)` |  |
| `get_orders` | `` | `frappe.whitelist()` |  |
| `get_order` | `` | `frappe.whitelist()` |  |
| `cancel_order` | `` | `frappe.whitelist()` |  |
| `get_core_status` | `` | `frappe.whitelist(allow_guest=True)` |  |
| `has_app_permission` | `` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_core/config/desktop.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `get_data` | `` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_core/trevo_commerce_core/api_logic/auth.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `_generate_otp` | `` | `` |  |
| `_normalize_otp` | `otp` | `` |  |
| `_send_otp_response` | `otp, email, purpose` | `` |  |
| `_enforce_resend_cooldown` | `email, purpose` | `` |  |
| `signup` | `email, full_name, contact, password, phone` | `` |  |
| `verify_signup_otp` | `email, otp` | `` |  |
| `forgot_password` | `email` | `` |  |
| `resend_otp` | `email, purpose` | `` |  |
| `verify_forgot_password_otp` | `email, otp, new_password` | `` |  |
| `change_password` | `old_password, new_password` | `` |  |
| `login` | `usr, pwd, guest_cart_guid` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_core/trevo_commerce_core/api_logic/b2b.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `_get_settings` | `` | `` |  |
| `_get_company` | `settings` | `` |  |
| `is_b2b_customer` | `customer, user, settings` | `` |  |
| `get_customer_payment_terms_template` | `customer, settings` | `` |  |
| `resolve_credit_limit` | `customer, company, settings` | `` |  |
| `get_credit_details` | `customer, company` | `` |  |
| `check_credit_availability` | `customer, order_amount, settings` | `` |  |
| `get_customer_b2b_context` | `user` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_core/trevo_commerce_core/api_logic/cart.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `_get_stock_qty` | `item_code` | `` |  |
| `_get_cart_identifier` | `user, guid` | `` |  |
| `get_or_create_cart` | `user, guid` | `` |  |
| `add_to_cart` | `item_code, qty, guid` | `` |  |
| `update_cart` | `item_code, qty, guid` | `` |  |
| `clear_cart` | `guid` | `` |  |
| `merge_guest_cart` | `user, guid` | `` |  |
| `get_cart` | `guid` | `` |  |
| `_cart_details` | `cart` | `` |  |
| `expire_pending_payment_orders` | `` | `` | Scheduled: cancel orders with Pending Payment beyond expiry hours. |
| `abandoned_cart_recovery` | `` | `` | Scheduled: send recovery emails for abandoned carts. |

##### `trevo_architecture/apps/trevo_commerce_core/trevo_commerce_core/api_logic/checkout.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `_is_cbms_active` | `settings` | `` | Return True only when CBMS is enabled AND the connection is verified Active. |
| `_assert_no_zero_rate` | `item_code, rate, context` | `` | Hard-block any line-item rate of zero on a CBMS-active system. |
| `_resolve_price_list` | `customer_name, settings` | `` | Return the correct selling price list for this customer. |
| `_get_item_price_from_list` | `item_code, price_list` | `` | Fetch rate from a specific price list; fall back to standard_rate. |
| `_get_item_value` | `item_code, fieldname` | `` |  |
| `_get_effective_price` | `item_code, price_list` | `` | Get effective price for an item considering price lists. |
| `_get_valid_options_from_settings` | `settings, field, fallback` | `` |  |
| `_get_public_payment_methods` | `settings, user` | `` |  |
| `_get_bogo_rules` | `settings` | `` |  |
| `_bogo_offers_active` | `settings` | `` |  |
| `_delivery_charges_enabled` | `settings` | `` |  |
| `_get_cart_doc` | `guid` | `` |  |
| `_apply_weighted_bogo` | `cart_items, bogo_rules, cbms_active` | `` | CBMS-safe BOGO logic. |
| `calculate_cart_totals` | `coupon, delivery_place, loyalty_points, guid, customer_name, price_list` | `` | Calculate cart totals with all discounts and compliance guardrails. |
| `validate_coupon` | `coupon_code, user, total, cart_items, settings` | `` | Validate a coupon code and return discount amount if valid. |
| `get_delivery_charge` | `location_name, total, settings` | `` | Get delivery charge based on location and order total. |
| `calculate_loyalty_discount` | `user, points_to_redeem, settings` | `` | Loyalty discount is always a HEADER-LEVEL amount — it is applied to the |
| `validate_checkout` | `delivery_location, delivery_type, payment_method, coupon, guid` | `` | Validate checkout and return issues if any. |

##### `trevo_architecture/apps/trevo_commerce_core/trevo_commerce_core/api_logic/collections.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `get_collection` | `collection_id, route` | `` |  |
| `get_all_collections` | `` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_core/trevo_commerce_core/api_logic/contact.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `submit_contact_message` | `full_name, email, message, phone, subject` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_core/trevo_commerce_core/api_logic/mailing.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `send_otp_email` | `email, otp, purpose` | `` |  |
| `send_cart_recovery_email` | `email, items, coupon_code, discount_percent, sender` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_core/trevo_commerce_core/api_logic/order.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `place_order` | `full_name, delivery_location, delivery_type, payment_method, contact, remark, reference_code, guid, coupon, loyalty_points` | `` |  |
| `get_orders` | `page, page_size` | `` |  |
| `get_order` | `order_id` | `` |  |
| `cancel_order` | `order_id` | `` |  |
| `ensure_pending_payment_reserves_stock` | `doc, method` | `` |  |
| `_get_or_create_customer` | `user, full_name, contact` | `` |  |
| `_get_user_customer` | `` | `` |  |
| `_get_owned_order` | `order_id` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_core/trevo_commerce_core/api_logic/pricing.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `get_default_selling_price_list` | `` | `` | Get the default selling price list from Selling Settings. |
| `get_item_pricing` | `item_code, price_list, customer, company, qty, fallback_price_list` | `` | Get comprehensive pricing for an item considering: |
| `_get_price_from_price_list` | `item_code, price_list, company` | `` | Get price for an item from a specific price list. |
| `_get_customer_discount` | `customer, item_code` | `` | Get customer-specific discount. |
| `create_price_list` | `price_list_name, selling, buying, currency, company` | `` | Create a new price list if it doesn't exist. |
| `set_item_price` | `item_code, price_list, rate, uo_m, valid_from, valid_upto, company` | `` | Set or update item price for a price list. |
| `get_b2b_price_list` | `` | `` | Get the B2B price list from settings. |
| `get_b2c_price_list` | `` | `` | Get the B2C price list from settings. |
| `apply_bulk_pricing` | `cart_items, price_list, customer` | `` | Apply bulk pricing rules to cart items. |
| `_get_bulk_discount` | `item_code, qty` | `` | Get bulk discount percentage based on quantity. |

##### `trevo_architecture/apps/trevo_commerce_core/trevo_commerce_core/api_logic/profile.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `get_profile` | `` | `` |  |
| `update_profile` | `full_name, phone` | `` |  |
| `get_provinces` | `` | `` |  |
| `get_cities` | `province` | `` |  |
| `get_delivery_locations` | `city` | `` |  |
| `subscribe_newsletter` | `email` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_core/trevo_commerce_core/api_logic/promo.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `create_promo_coupon` | `coupon_code, discount_type, discount_value, min_cart_value, valid_from, valid_upto, one_time_use, customer, applicable_item_category` | `` | Create a new promo coupon. |
| `validate_and_apply_coupon` | `coupon_code, cart_total, cart_items` | `` | Validate a coupon and return discount details. |
| `mark_coupon_as_used` | `coupon_code` | `` | Mark a coupon as used. |
| `get_loyalty_program_details` | `customer_name` | `` | Get loyalty program details for a customer. |
| `calculate_loyalty_points_earned` | `customer_name, amount_spent` | `` | Calculate loyalty points to be earned for a purchase. |
| `redeem_loyalty_points` | `customer_name, points_to_redeem, total_amount` | `` | Redeem loyalty points for a discount. |
| `get_loyalty_discount` | `customer_name, points_to_redeem, total_amount` | `` | Get loyalty discount amount without actually redeeming points. |
| `get_applicable_bogo_rules` | `cart_items` | `` | Get BOGO rules applicable to current cart items. |
| `calculate_bogo_discount` | `cart_items, cbms_active` | `` | Calculate BOGO discount for cart items. |

##### `trevo_architecture/apps/trevo_commerce_core/trevo_commerce_core/api_logic/review.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `_recalculate_rating` | `item_code` | `` |  |
| `add_review` | `item_code, rating, comment` | `` |  |
| `get_reviews` | `item_code, page, page_size` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_core/trevo_commerce_core/api_logic/search.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `_get_settings` | `` | `` |  |
| `_normalize_search_key` | `query` | `` |  |
| `record_search_query` | `query, result_count` | `` |  |
| `get_top_searches` | `limit` | `` |  |
| `search_products` | `query` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_core/trevo_commerce_core/api_logic/shop.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `invalidate_shop_cache` | `doc, method` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_core/trevo_commerce_core/api_logic/wishlist.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `_get_wishlist_identifier` | `user, guid` | `` |  |
| `get_or_create_wishlist` | `user, guid` | `` |  |
| `toggle_wishlist` | `item_code, guid` | `` |  |
| `get_wishlist` | `guid` | `` |  |
| `clear_wishlist` | `guid` | `` |  |
| `remove_from_wishlist` | `item_code, guid` | `` |  |
| `_wishlist_details` | `wl` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_core/trevo_commerce_core/report/low_stock_items/low_stock_items.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `execute` | `filters` | `` | Return items with low stock levels. |
| `get_data` | `filters` | `` |  |
| `get_columns` | `` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_core/trevo_commerce_core/report/top_5_best_sellers/top_5_best_sellers.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `execute` | `filters` | `` | Return the top five ecommerce items by ordered quantity. |
| `get_data` | `filters` | `` |  |
| `get_chart` | `rows` | `` |  |
| `get_columns` | `` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_core/trevo_commerce_core/scripts/setup.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `run` | `` | `` |  |
| `_ensure_trevo_commerce_settings` | `` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_core/trevo_commerce_core/scripts/setup_custom_fields.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `create_custom_fields_for_trevo` | `` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_core/trevo_commerce_core/setup_custom_fields.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `get_custom_fields` | `` | `` | Return list of custom fields to be added to ERPNext doctypes. |
| `create_custom_fields` | `` | `` | Create custom fields defined in get_custom_fields(). |
| `remove_custom_fields` | `` | `` | Remove all Trevo custom fields. |

### `trevo_commerce_ops`

- DocTypes: 0
- Reports: 0
- Workspaces: 0
- Python files with functions: 3

#### Python Function Inventory

##### `trevo_architecture/apps/trevo_commerce_ops/api.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `create_fulfilment_docs` | `` | `frappe.whitelist()` |  |
| `get_ecommerce_orders_to_process` | `` | `frappe.whitelist()` |  |
| `create_bulk_ecommerce_picklists` | `` | `frappe.whitelist()` |  |
| `get_ops_status` | `` | `frappe.whitelist(allow_guest=True)` |  |

##### `trevo_architecture/apps/trevo_commerce_ops/config/desktop.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `get_data` | `` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_ops/trevo_commerce_ops/api_logic/fulfilment.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `_is_order_ready` | `so_doc` | `` |  |
| `create_fulfilment_docs` | `pick_list_name` | `frappe.whitelist()` |  |
| `_make_delivery_note` | `so_name` | `` |  |
| `_make_sales_invoice` | `so_name` | `` |  |
| `_resolve_income_account` | `gateway, company` | `` |  |
| `handle_pick_list_handover` | `doc, method` | `` |  |
| `handle_sales_order_flagging` | `doc, method` | `` |  |
| `get_ecommerce_orders_to_process` | `` | `frappe.whitelist()` |  |
| `create_bulk_ecommerce_picklists` | `order_names` | `frappe.whitelist()` |  |
| `_unreserve_sales_order` | `so_name` | `` |  |

### `trevo_commerce_payments_nepal`

- DocTypes: 0
- Reports: 0
- Workspaces: 0
- Python files with functions: 4

#### Python Function Inventory

##### `trevo_architecture/apps/trevo_commerce_payments_nepal/api.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `get_gateway_settings` | `` | `frappe.whitelist(allow_guest=True)` |  |
| `initiate_payment` | `` | `frappe.whitelist()` |  |
| `esewa_callback` | `` | `frappe.whitelist(allow_guest=True)` |  |
| `khalti_callback` | `` | `frappe.whitelist(allow_guest=True)` |  |
| `get_payments_status` | `` | `frappe.whitelist(allow_guest=True)` |  |

##### `trevo_architecture/apps/trevo_commerce_payments_nepal/config/desktop.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `get_data` | `` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_payments_nepal/trevo_commerce_payments_nepal/api_logic/payments.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `_get_settings` | `` | `` |  |
| `_get_password_value` | `settings, fieldname` | `` |  |
| `_strip_slash` | `value` | `` |  |
| `_normalize_url` | `value` | `` |  |
| `get_portal_urls` | `settings` | `` |  |
| `get_public_gateway_settings` | `` | `` |  |
| `initiate_payment` | `gateway, amount, order_id, order_name, customer_info` | `` |  |
| `verify_esewa_payment` | `payload` | `` |  |
| `lookup_khalti_payment` | `pidx` | `` |  |
| `mark_payment_success` | `order_id, gateway, reference, transaction_uid` | `` |  |
| `mark_payment_failure` | `order_id, gateway, reference, message` | `` |  |
| `_update_payment_row` | `order_id, gateway, status, reference` | `` |  |
| `_create_payment_log` | `order_id, gateway, status, reference, transaction_uid, message` | `` |  |

##### `trevo_architecture/apps/trevo_commerce_payments_nepal/www/payment/callback/index.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `_redirect` | `path, query` | `` |  |
| `get_context` | `context` | `` |  |

### `trevo_hr_nepal`

- DocTypes: 0
- Reports: 0
- Workspaces: 0
- Python files with functions: 4

#### Python Function Inventory

##### `trevo_architecture/apps/trevo_hr_nepal/api.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `get_payroll_summary` | `` | `frappe.whitelist()` |  |
| `get_leave_balance` | `` | `frappe.whitelist()` |  |
| `calculate_ssf` | `` | `frappe.whitelist()` |  |
| `calculate_income_tax` | `` | `frappe.whitelist()` |  |
| `get_hr_status` | `` | `frappe.whitelist(allow_guest=True)` |  |

##### `trevo_architecture/apps/trevo_hr_nepal/config/desktop.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `get_data` | `` | `` |  |

##### `trevo_architecture/apps/trevo_hr_nepal/trevo_hr_nepal/api_logic/leave.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `run_daily_bs_tasks` | `` | `` | Run daily Nepal BS calendar leave tasks. |
| `_expire_leave_allocations` | `` | `` | Mark expired leave allocations as inactive. |

##### `trevo_architecture/apps/trevo_hr_nepal/trevo_hr_nepal/api_logic/payroll.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `calculate_ssf` | `gross_salary` | `` | Calculate Social Security Fund contributions. |
| `calculate_cit` | `gross_salary` | `` | Calculate Citizen Investment Trust deduction. |
| `calculate_income_tax` | `annual_taxable_income, is_married` | `` | Nepal progressive income tax calculation. |
| `get_nepal_payroll_summary` | `employee, month, year` | `` | Return a payroll summary for a Nepal employee for a given month/year. |
| `get_nepal_leave_balance` | `employee` | `` | Return Nepal-specific leave balances. |
| `validate_backdated_entry` | `doc, method` | `` | Prevent backdated HR entries beyond allowed threshold. |

### `trevo_whitelabel_nepal`

- DocTypes: 0
- Reports: 0
- Workspaces: 0
- Python files with functions: 5

#### Python Function Inventory

##### `trevo_architecture/apps/trevo_whitelabel_nepal/api.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `get_site_config` | `` | `frappe.whitelist(allow_guest=True)` |  |
| `get_legal_pages` | `` | `frappe.whitelist(allow_guest=True)` |  |
| `get_faq` | `` | `frappe.whitelist(allow_guest=True)` |  |
| `get_whitelabel_status` | `` | `frappe.whitelist(allow_guest=True)` |  |

##### `trevo_architecture/apps/trevo_whitelabel_nepal/config/desktop.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `get_data` | `` | `` |  |

##### `trevo_architecture/apps/trevo_whitelabel_nepal/trevo_whitelabel_nepal/api_logic/config.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `_cache_get` | `key` | `` |  |
| `_cache_set` | `key, value, ttl` | `` |  |
| `invalidate_config_cache` | `doc, method` | `` |  |
| `invalidate_legal_cache` | `doc, method` | `` |  |
| `invalidate_faq_cache` | `doc, method` | `` |  |
| `get_site_config` | `` | `` |  |
| `get_homepage_config` | `` | `` |  |
| `get_legal_pages` | `` | `` |  |
| `get_legal_page` | `route` | `` |  |
| `get_faq` | `` | `` |  |
| `get_faq_config` | `` | `` |  |

##### `trevo_architecture/apps/trevo_whitelabel_nepal/trevo_whitelabel_nepal/scripts/rebrand.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `run` | `` | `` |  |
| `_set_system_app_name` | `` | `` |  |
| `_apply_translations` | `` | `` |  |
| `_fix_navbar` | `` | `` |  |

##### `trevo_architecture/apps/trevo_whitelabel_nepal/trevo_whitelabel_nepal/scripts/repaint_svgs.py`
| Function | Args | Decorators | Doc summary |
|---|---|---|---|
| `get_bench_path` | `` | `` |  |
| `get_app_paths` | `bench_path` | `` |  |
| `collect_svg_files` | `app_paths` | `` |  |
| `repaint_svg` | `filepath, color_map` | `` |  |
| `run_repainter` | `color_map` | `` |  |
| `run` | `` | `` |  |

---

## Role and Permission Model

| Role | Allow | Restrict |
|---|---|---|
| Guest | Browse public catalog, products, collections, site config, legal pages, FAQ, delivery locations, signup/login/OTP, add/update guest cart/wishlist, initiate payment callbacks where required. | No desk access; cannot view private orders, logs, compliance settings, payment secrets, reports, or admin doctypes. |
| Customer / Cart User | Manage own cart/wishlist, checkout, own orders, own profile, own reviews, own payment flow. | Must be row-level/customer scoped; no global reports/settings. |
| Trevo Commerce User | Internal commerce support: catalog view, customer order support, carts/wishlists where operationally needed. | No payment secrets, no CBMS credentials, no accounting settings. |
| Trevo Commerce Manager | Manage commerce settings, B2B/B2C pricing context, collections, reviews, contact inquiry, commerce reports. | Can configure storefront commerce but not compliance/payment secrets unless also granted corresponding manager role. |
| Trevo Operations Manager / Operations Manager | Pick lists, fulfillment docs, bulk picklists, order flag rules, operational reports, courier settlement operational fields. | No CBMS credentials; accounts settlement posting requires Accounts/Payments role if financial impact occurs. |
| Trevo Payments Manager | Payment Nepal settings, gateway config, payment logs, callbacks, settlement payment state. | Must protect password/secret fields; do not grant to normal commerce users. |
| Trevo Compliance Manager / Compliance Manager | CBMS settings, IRD certification, sync logs, CBMS status report, retry/reconciliation workflows. | No storefront CMS settings unless separately assigned. |
| Trevo Accounts User / Accounts User | VAT reports, sales/purchase registers, accounting workspace, view invoices, PAN warnings. | Read/report oriented; settings changes reserved for manager/system manager. |
| Trevo Accounts Manager / Accounts Manager | Accounting Nepal settings, Nepal compliance settings, tax register profiles, VAT reports, backdating override role management. | Can affect statutory reports; audit carefully. |
| Trevo HR Manager | HR Nepal settings, statutory component profiles, payroll and leave compliance. | No commerce/payment/CBMS settings unless separately assigned. |
| System Manager | Full setup, install, migration, emergency override. | Should not be used for daily operations. |

### Feature Permission Matrix

| Feature | Guest | Customer | Commerce Manager | Operations Manager | Payments Manager | Compliance Manager | Accounts User | Accounts Manager | HR Manager | System Manager |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Public catalog/site content | ✓ | ✓ | ✓ | — | — | — | — | — | — | ✓ |
| Cart/Wishlist | ✓ | ✓ | ✓ | — | — | — | — | — | — | ✓ |
| Checkout/Own Orders | — | ✓ | ✓ | — | — | — | — | — | — | ✓ |
| Reviews | — | ✓ | ✓ | — | — | — | — | — | — | ✓ |
| B2B Credit | — | — | ✓ | — | — | — | — | ✓ | — | ✓ |
| Commerce Settings | — | — | ✓ | — | — | — | — | — | — | ✓ |
| Payment Gateway Settings | — | — | — | — | ✓ | — | — | — | — | ✓ |
| Payment Logs | — | — | — | — | ✓ | — | — | ✓ | — | ✓ |
| Fulfillment/Pick Lists | — | — | — | ✓ | — | — | — | — | — | ✓ |
| Courier Settlement | — | — | — | ✓ | ✓ | — | — | ✓ | — | ✓ |
| CBMS Settings | — | — | — | — | — | ✓ | — | — | — | ✓ |
| CBMS Logs/Reports | — | — | — | — | — | ✓ | — | ✓ | — | ✓ |
| VAT Reports | — | — | — | — | — | ✓ | ✓ | ✓ | — | ✓ |
| Accounting Settings | — | — | — | — | — | — | — | ✓ | — | ✓ |
| Whitelabel/CMS | — | — | ✓ | — | — | — | — | — | — | ✓ |
| HR Nepal | — | — | — | — | — | — | — | — | ✓ | ✓ |

---

## API Endpoint Ownership

### `split_required` (2 endpoints)

| Endpoint | Delegated Module | Source | Guest/Public Guidance |
|---|---|---|---|
| `get_site_config` | `config` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `get_homepage_config` | `config` | `api.py` | Can be guest/public if response is scoped and sanitized. |

### `trevo_architecture` (1 endpoints)

| Endpoint | Delegated Module | Source | Guest/Public Guidance |
|---|---|---|---|
| `post_install_health_check` | `post_install_health_check` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |

### `trevo_commerce_compliance_nepal` (2 endpoints)

| Endpoint | Delegated Module | Source | Guest/Public Guidance |
|---|---|---|---|
| `test_cbms_connection` | `cbms` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `get_cbms_logs` | `cbms` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |

### `trevo_commerce_core` (47 endpoints)

| Endpoint | Delegated Module | Source | Guest/Public Guidance |
|---|---|---|---|
| `get_profile` | `profile` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `update_profile` | `profile` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `get_loyalty_balance` | `profile` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `get_provinces` | `profile` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `get_cities` | `profile` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `get_delivery_locations` | `profile` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `subscribe_newsletter` | `profile` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `sign_up` | `auth` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `verify_otp` | `auth` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `login` | `auth` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `forgot_password` | `auth` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `resend_otp` | `auth` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `reset_password` | `auth` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `change_password` | `auth` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `add_to_cart` | `cart` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `get_cart` | `cart` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `remove_from_cart` | `cart` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `update_cart_qty` | `cart` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `clear_cart` | `cart` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `toggle_wishlist` | `wishlist` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `get_wishlist` | `wishlist` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `remove_from_wishlist` | `wishlist` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `clear_wishlist` | `wishlist` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `get_filters` | `shop` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `get_products` | `shop` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `get_top_searches` | `search` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `get_home_highlights` | `shop` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `get_you_may_also_like` | `shop` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `get_product` | `shop` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `debug_items_count` | `shop` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `add_review` | `review_api` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `get_reviews` | `review_api` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `submit_contact_message` | `contact` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `place_order` | `order` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `get_orders` | `order` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `get_order` | `order` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `get_payment_order_details` | `order` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `cancel_order` | `order` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `get_low_stock_items` | `shop` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `calculate_cart_totals` | `checkout` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `validate_checkout` | `checkout` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `get_collection` | `collections` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `search_products` | `search` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `get_b2b_context` | `b2b` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `get_credit_summary` | `b2b` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `set_customer_credit_limit` | `b2b` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `get_calendar_mode` | `settings` | `api/settings.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |

### `trevo_commerce_ops` (8 endpoints)

| Endpoint | Delegated Module | Source | Guest/Public Guidance |
|---|---|---|---|
| `create_fulfilment_docs` | `fulfilment` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `get_generated_docs` | `fulfilment` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `get_ecommerce_orders_to_process` | `fulfilment` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `create_bulk_ecommerce_picklists` | `fulfilment` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `trigger_bulk_pdf_generation` | `fulfilment` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `get_bulk_pdf_status` | `fulfilment` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `esewa_payment_success` | `fulfilment` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |
| `esewa_payment_failure` | `fulfilment` | `api.py` | Review whitelist in target app; keep guest only for public catalog/auth/payment callbacks. |

### `trevo_commerce_payments_nepal` (3 endpoints)

| Endpoint | Delegated Module | Source | Guest/Public Guidance |
|---|---|---|---|
| `get_payment_gateways` | `payment_controller` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `initiate_payment_gateway` | `payment_controller` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `verify_payment_gateway` | `payments` | `api.py` | Can be guest/public if response is scoped and sanitized. |

### `trevo_whitelabel_nepal` (5 endpoints)

| Endpoint | Delegated Module | Source | Guest/Public Guidance |
|---|---|---|---|
| `get_legal_page` | `legal` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `get_about_us` | `legal` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `get_privacy_policy` | `legal` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `get_returns_and_exchanges` | `legal` | `api.py` | Can be guest/public if response is scoped and sanitized. |
| `get_faqs` | `legal` | `api.py` | Can be guest/public if response is scoped and sanitized. |

---

## Settings Split Plan

`Ecommerce Settings` in DenimNation is mixed-domain and must be split. The following map defines ownership.

| Target Settings DocType | Fields / Concerns |
|---|---|
| Trevo Commerce Settings | `payment_methods`, `default_payment_method`, `enable_guest_checkout`, `enable_coupons`, `min_order_amount`, `payment_pending_order_expiry_hours`, `enable_backorders`, `low_stock_threshold`, `ecommerce_warehouse`, `delivery charges`, `loyalty`, `BOGO rules`, `search synonyms`, `abandoned cart recovery`, `B2B/B2C mode`, `B2B price list`, `B2B credit`, `calendar mode`, `vat_rate_percent as checkout display fallback only` |
| Trevo Payment Nepal Settings | `default_online_gateway`, `payment_sandbox_mode/sandbox_mode`, `payment_portal_base_url`, `payment_callback_url`, `payment_success_url`, `payment_failure_url`, `enable_esewa_gateway`, `esewa_merchant_code`, `esewa_secret_key`, `esewa_base_url`, `enable_khalti_gateway`, `khalti_secret_key`, `khalti_base_url`, `gateway income/clearing accounts`, `default receivable/bank accounts` |
| Trevo Commerce Compliance Settings | `enable_cbms`, `cbms_connection_status`, `cbms_api_url`, `cbms_pan_number`, `cbms_fiscal_year`, `cbms_username`, `cbms_password`, `cbms_sandbox_mode`, `vat_rate_percent for IRD payload` |
| Trevo Commerce Ops Settings | `default_warehouse`, `low_stock_threshold for ops`, `enable_backorders for fulfillment queue behavior`, `courier settlement defaults` |
| Trevo Site Config / Homepage Config / FAQ Config | `branding`, `colors`, `navbar`, `footer`, `stores`, `social links`, `homepage sections`, `legal links`, `FAQ hero` |
| Trevo Accounting Nepal Settings / Nepal Compliance Settings | `company`, `fiscal_year_bs`, `default_vat_account`, `tax template`, `backdating`, `restricted doctypes`, `PAN threshold`, `date format` |

---

## Workflows

### Guest Cart to Login Merge

1. Guest adds item with guid.
2. Cart stored against guid.
3. User logs in with guest_cart_guid.
4. Core auth/login calls merge_guest_cart.
5. Existing user cart and guest cart reconcile quantities.
6. Response returns authenticated user plus merged cart context.

### Checkout Calculation

1. Resolve customer and price list.
2. Load cart items.
3. Apply B2C/B2B price rules.
4. Apply BOGO with CBMS-safe weighted pricing if CBMS active.
5. Validate coupon.
6. Calculate loyalty discount as header discount.
7. Calculate delivery charges/free threshold.
8. Reject zero-rate lines when CBMS active.
9. Return totals and validation messages.

### Order Placement

1. Validate checkout.
2. Create or resolve Customer.
3. Create Sales Order with ecommerce custom fields.
4. Append payment rows.
5. Reserve stock for pending online payment where applicable.
6. For COD/Pay on Account decide fulfillment-ready status.
7. Clear cart after successful order.
8. Return order/payment context.

### Payment Success

1. Gateway callback received.
2. Verify eSewa/Khalti signature/status.
3. Mark order payment row paid.
4. Create Trevo Payment Log.
5. Create/submit Sales Invoice for paid online order if configured.
6. Release/keep reservation appropriately.
7. Expose success page/portal state.

### Payment Failure

1. Callback/failure received.
2. Mark payment failed.
3. Create Trevo Payment Log.
4. Cancel or unreserve pending stock reservation.
5. Expose failure page/portal state.

### Fulfillment

1. Operations queue lists submitted ecommerce Sales Orders not picked.
2. Flag rules categorize risky orders.
3. Clean orders go to bulk picklist.
4. Pick List handover cancels conflicting reservations.
5. Delivery Note and Sales Invoice created per SO.
6. Bulk PDF generation publishes progress and stores status.

### CBMS Sync

1. Sales Invoice submit/cancel hook fires.
2. Check CBMS enabled and Active.
3. Build BillViewModel or BillReturnViewModel.
4. Convert AD posting date to BS and fiscal year.
5. POST to IRD endpoint.
6. Log request/response in Trevo CBMS Sync Log.
7. Map response codes to Success/Error/Pending.
8. Compliance report surfaces status.

### VAT Accounting

1. Sales/Purchase invoice queried by date/company.
2. PAN threshold warnings on submit.
3. BS date custom field populated if present.
4. Backdating checked against Nepal compliance settings.
5. Sales Register IRD and VAT registers show statutory rows.

### Whitelabel Config

1. Public config APIs read Single DocTypes.
2. Normalize child tables and JSON fields.
3. Cache public payloads.
4. Invalidate cache on CMS DocType save/delete.
5. Frontend consumes branding/homepage/nav/footer/legal/FAQ payloads.

---

## Reports

| Report | Owner | Purpose |
|---|---|---|
| Low Stock Items | Commerce/Ops | Items below threshold by warehouse; used by Stock/Commerce/Ops roles. |
| Top 5 Best Sellers | Commerce | Sales Order driven best sellers for dashboard/chart and homepage crafted sections. |
| Top 5 Ecommerce Searches | Commerce | Search analytics from Ecommerce Search Analytics / Trevo Ecommerce Search Analytics. |
| Unfulfilled Sales Order Items | Ops | Submitted ecommerce orders/items not delivered/invoiced or not picked. |
| CBMS Sync Status | Compliance | All CBMS sync logs filtered by status/date/invoice with messages. |
| Sales Register IRD | Accounting | IRD-facing sales register with AD/BS date, invoice/customer/PAN/taxable/VAT/total. |
| VAT Summary / Sales VAT / Purchase VAT | Accounting | Statutory VAT summaries and detailed registers. |
| Courier Settlement | Ops/Payments/Accounts | COD/courier amount reconciliation by batch/courier/date/status. |

---

## Testing and Parity Checklist

- [ ] Auth: signup, OTP verify, resend cooldown, forgot/reset password, change password, login, guest cart merge.
- [ ] Cart: guest and user carts, add/update/remove/clear, stock state, abandoned recovery, B2B credit validation.
- [ ] Wishlist: guest/user wishlist, toggle/remove/clear, merge/scope behavior.
- [ ] Catalog: filters, products pagination, product detail, attributes, suggestions, home highlights, collection routes, search ranking and top searches.
- [ ] Checkout: delivery charges, coupons, loyalty, BOGO, zero-rate guard, B2B/B2C price list selection, min order, payment method validation.
- [ ] Orders: place order, own-order listing/detail, payment order details, cancel order, pending payment reservation/expiry.
- [ ] Payments: gateway settings exposure, eSewa initiation/verification/success/failure, Khalti initiation/lookup/success/failure, COD/Bank Transfer/Pay on Account, payment logs.
- [ ] CBMS: payload build, BS date/fiscal year, success/failure code mapping, invoice submit/cancel hooks, sync log, connection status.
- [ ] Ops: order queue, flag rules, pick list creation, reservation handover, Delivery Note/Sales Invoice generation, bulk PDF status, low stock report.
- [ ] Courier settlement: batch, rows, CSV/import behavior if implemented, totals, settlement status, accounting permissions.
- [ ] Whitelabel: site config, homepage config, nav mega JSON, footer columns/items/stores, legal page routes/galleries, FAQ config/groups, cache invalidation.
- [ ] Accounting Nepal: VAT summary, sales/purchase VAT registers, Sales Register IRD, PAN threshold warnings, backdating prevention, BS date field.
- [ ] HR Nepal: SSF/CIT/income tax calculations, leave balance, BS daily tasks, HR backdating.
- [ ] Permissions: guest cannot access private data; customer scoped to own records; manager roles isolated by domain; System Manager full access.
- [ ] Migration: every catalog endpoint/surface has Trevo owner or explicit review/split/reference-only outcome.

---

## Implementation Backlog

### `trevo_commerce_core`

Implemented/currently cataloged surfaces:
- [x] auth.py
- [x] cart.py
- [x] order.py
- [x] shop.py (cache invalidation)
- [x] mailing.py
- [x] scripts/setup.py

Parity surfaces to verify one by one:
- [ ] Verify/complete `denimnation_ecommerce/doctype/cart`
- [ ] Verify/complete `denimnation_ecommerce/doctype/contact_inquiry`
- [ ] Verify/complete `denimnation_ecommerce/doctype/ecommerce_bogo_rule`
- [ ] Verify/complete `denimnation_ecommerce/doctype/ecommerce_collection`
- [ ] Verify/complete `denimnation_ecommerce/doctype/ecommerce_collection_rule`
- [ ] Verify/complete `denimnation_ecommerce/doctype/ecommerce_item_feature`
- [ ] Verify/complete `denimnation_ecommerce/doctype/ecommerce_search_analytics`
- [ ] Verify/complete `denimnation_ecommerce/doctype/loyalty_tier`
- [ ] Verify/complete `denimnation_ecommerce/doctype/pending_verification_user`
- [ ] Verify/complete `denimnation_ecommerce/doctype/review`
- [ ] Verify/complete `denimnation_ecommerce/doctype/search_synonym`
- [ ] Verify/complete `denimnation_ecommerce/doctype/suggested_item`
- [ ] Verify/complete `denimnation_ecommerce/doctype/wishlist`
- [ ] Verify/complete `denimnation_ecommerce/doctype/wishlist_item`
- [ ] Verify/complete `api_logic/auth.py`
- [ ] Verify/complete `api_logic/b2b.py`
- [ ] Verify/complete `api_logic/cart.py`
- [ ] Verify/complete `api_logic/checkout.py`
- [ ] Verify/complete `api_logic/collections.py`
- [ ] Verify/complete `api_logic/contact.py`
- [ ] Verify/complete `api_logic/filters.py`
- [ ] Verify/complete `api_logic/mailing.py`
- [ ] Verify/complete `api_logic/order.py`
- [ ] Verify/complete `api_logic/price_list_manager.py`
- [ ] Verify/complete `api_logic/pricing.py`
- [ ] Verify/complete `api_logic/profile.py`
- [ ] Verify/complete `api_logic/promo.py`
- [ ] Verify/complete `api_logic/review_api.py`
- [ ] Verify/complete `api_logic/search.py`
- [ ] Verify/complete `api_logic/shop.py`
- [ ] Verify/complete `api_logic/utils.py`
- [ ] Verify/complete `api_logic/wishlist.py`
- [ ] Verify/complete `www/collections/index.html`
- [ ] Verify/complete `www/collections/index.py`
- [ ] Verify/complete `denimnation_ecommerce/report/top_5_ecommerce_best_sellers`
- [ ] Verify/complete `denimnation_ecommerce/report/top_5_ecommerce_searches`
- [ ] Verify/complete `denimnation_ecommerce/dashboard_chart/top_5_ecommerce_best_sellers`
- [ ] Verify/complete `denimnation_ecommerce/dashboard_chart/top_5_ecommerce_searches`

### `trevo_commerce_payments_nepal`

Implemented/currently cataloged surfaces:
- [x] payments.py (eSewa, Khalti, COD)
- [x] esewa_callback
- [x] khalti_callback
- [x] payment_log creation

Parity surfaces to verify one by one:
- [ ] Verify/complete `denimnation_ecommerce/doctype/order_payments_table`
- [ ] Verify/complete `denimnation_ecommerce/doctype/payment_log`
- [ ] Verify/complete `api_logic/payment_controller.py`
- [ ] Verify/complete `api_logic/payments.py`
- [ ] Verify/complete `www/payment/callback/__init__.py`
- [ ] Verify/complete `www/payment/callback/index.html`
- [ ] Verify/complete `www/payment/callback/index.py`
- [ ] Verify/complete `www/payment/failure/__init__.py`
- [ ] Verify/complete `www/payment/failure/index.html`
- [ ] Verify/complete `www/payment/failure/index.py`
- [ ] Verify/complete `www/payment/index.html`
- [ ] Verify/complete `www/payment/index.py`
- [ ] Verify/complete `www/payment/success/__init__.py`
- [ ] Verify/complete `www/payment/success/index.html`
- [ ] Verify/complete `www/payment/success/index.py`

### `trevo_commerce_compliance_nepal`

Implemented/currently cataloged surfaces:
- [x] cbms.py (full IRD sync)
- [x] sync_invoice_to_ird hook
- [x] sync_return_to_ird hook
- [x] CBMS log

Parity surfaces to verify one by one:
- [ ] Verify/complete `denimnation_ecommerce/doctype/cbms_sync_log`
- [ ] Verify/complete `api_logic/cbms.py`

Reference patterns to implement as Trevo-owned behavior:
- [ ] Trevo-owned pattern for `nepal_compliance/doctype/cbms_settings`
- [ ] Trevo-owned pattern for `nepal_compliance/doctype/ird_certification`

### `trevo_commerce_ops`

Implemented/currently cataloged surfaces:
- [x] fulfilment.py
- [x] create_fulfilment_docs
- [x] create_bulk_ecommerce_picklists
- [x] handle_pick_list_handover
- [x] handle_sales_order_flagging
- [x] get_ecommerce_orders_to_process

Parity surfaces to verify one by one:
- [ ] Verify/complete `denimnation_ecommerce/doctype/courier_settlement_batch`
- [ ] Verify/complete `denimnation_ecommerce/doctype/courier_settlement_row`
- [ ] Verify/complete `denimnation_ecommerce/doctype/sales_order_flag_row`
- [ ] Verify/complete `denimnation_ecommerce/doctype/sales_order_flag_rule`
- [ ] Verify/complete `api_logic/fulfilment.py`
- [ ] Verify/complete `denimnation_ecommerce/report/low_stock_items`
- [ ] Verify/complete `denimnation_ecommerce/report/unfulfilled_sales_order_items`
- [ ] Verify/complete `denimnation_ecommerce/dashboard_chart/7_day_ecommerce_order_volume`
- [ ] Verify/complete `denimnation_ecommerce/number_card/abandoned_carts_(24h)`
- [ ] Verify/complete `denimnation_ecommerce/number_card/low_stock_items`
- [ ] Verify/complete `denimnation_ecommerce/number_card/today's_ecommerce_orders`
- [ ] Verify/complete `denimnation_ecommerce/number_card/today's_ecommerce_revenue`
- [ ] Verify/complete `denimnation_ecommerce/workspace/ecommerce_command_center`

### `trevo_whitelabel_nepal`

Implemented/currently cataloged surfaces:
- [x] rebrand.py (Frappe -> Trevo translations, navbar)
- [x] repaint_svgs.py (Emerald palette)
- [x] config.py (site_config, legal, faq cache)
- [x] after_install hooks

Parity surfaces to verify one by one:
- [ ] Verify/complete `denimnation_ecommerce/doctype/faq`
- [ ] Verify/complete `denimnation_ecommerce/doctype/faq_config`
- [ ] Verify/complete `denimnation_ecommerce/doctype/faq_item`
- [ ] Verify/complete `denimnation_ecommerce/doctype/footer_store_item`
- [ ] Verify/complete `denimnation_ecommerce/doctype/homepage_config`
- [ ] Verify/complete `denimnation_ecommerce/doctype/homepage_featured_collection_item`
- [ ] Verify/complete `denimnation_ecommerce/doctype/homepage_hero_item`
- [ ] Verify/complete `denimnation_ecommerce/doctype/homepage_post_item`
- [ ] Verify/complete `denimnation_ecommerce/doctype/homepage_why_card_item`
- [ ] Verify/complete `denimnation_ecommerce/doctype/legal_page`
- [ ] Verify/complete `denimnation_ecommerce/doctype/legal_page_gallery_item`
- [ ] Verify/complete `denimnation_ecommerce/doctype/nav_item`
- [ ] Verify/complete `denimnation_ecommerce/doctype/nav_mega_card`
- [ ] Verify/complete `denimnation_ecommerce/doctype/nav_mega_column`
- [ ] Verify/complete `denimnation_ecommerce/doctype/site_config`
- [ ] Verify/complete `denimnation_ecommerce/doctype/site_config_footer_link_column`
- [ ] Verify/complete `denimnation_ecommerce/doctype/site_config_footer_link_item`
- [ ] Verify/complete `denimnation_ecommerce/doctype/site_config_homepage_section_item`
- [ ] Verify/complete `denimnation_ecommerce/doctype/site_config_legal_page_item`
- [ ] Verify/complete `api_logic/legal.py`
- [ ] Verify/complete `public/dist`
- [ ] Verify/complete `public/images`
- [ ] Verify/complete `public/js`
- [ ] Verify/complete `public/scss`
- [ ] Verify/complete `public/.gitkeep`

### `trevo_hr_nepal`

Implemented/currently cataloged surfaces:
- [x] payroll.py (SSF, CIT, income tax, leave balance)
- [x] leave.py (daily BS tasks)
- [x] validate_backdated_entry hook

### `trevo_accounting_nepal`

Implemented/currently cataloged surfaces:
- [x] vat.py (VAT summary, sales register, purchase register)
- [x] validate_nepal_accounting_entry hook
- [x] PAN validation for invoices above NPR 10,000

Reference patterns to implement as Trevo-owned behavior:
- [ ] Trevo-owned pattern for `nepal_compliance/doctype/nepal_compliance_doctype`
- [ ] Trevo-owned pattern for `nepal_compliance/doctype/nepal_compliance_role`
- [ ] Trevo-owned pattern for `nepal_compliance/doctype/nepal_compliance_settings`

---

## Final Notes for Future Implementers

- Start with source catalog ownership, then work DocType-by-DocType and API-by-API.
- Treat settings split as a prerequisite for clean app boundaries.
- Prefer Frappe hooks/events and extension custom fields over copying ERPNext core doctypes.
- When CBMS is active, line-item rate must never be zero. Use weighted BOGO or header discounts.
- Every public endpoint must sanitize internal Frappe fields and avoid leaking settings/secrets.
- Reports and workspaces are part of feature parity, not afterthoughts.
- Tests must assert roles and permissions, not only business logic.

*End of generated comprehensive context.*
