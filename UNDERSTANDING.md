# Understanding The Direction

## 1. What We Are Keeping Right Now

The workspace should start from a smaller, easier-to-reason-about base:

- `denimnation_ecommerce`
- `nepali_date_bridge`
- `Dockerfile`
- `docker-compose.enhanced.yml`

Everything else that is not directly supporting this ecommerce baseline should be removed from the top level.

## 2. What We Learned From The Current Ecommerce App

`denimnation_ecommerce` already contains several useful domains, but they are too tightly packed into one app:

- storefront APIs: auth, profile, cart, wishlist, product browsing, search, reviews
- checkout and pricing: coupons, BOGO, loyalty, B2B pricing
- payment orchestration: COD, bank transfer, eSewa, Khalti
- fulfilment operations: pick lists, courier settlement, order flagging
- Nepal-specific logic: CBMS sync and fiscal guardrails
- CMS and branding: homepage, navigation, footer, legal pages, FAQ, branding injection
- reporting and desk workspace: charts, number cards, reports

This makes delivery slower because one app is trying to own product, marketing, operations, compliance, and branding at the same time.

## 3. What We Learned From `nepal-compliance`

The reference repo is useful as a pattern study, not as reusable code.

Useful ideas to keep:

- keep Nepal compliance as a clearly named domain
- use setup hooks, reports, workspace links, and focused DocTypes
- separate reporting concerns from generic utilities
- make compliance features feel first-class in the desk

What we should avoid repeating:

- one large app that mixes many unrelated business domains
- heavy coupling between accounting, HR, payroll, date utilities, and every other feature
- compliance logic that is difficult to extract or reuse independently

## 4. Recommended Target App Split

For a commercial Nepal-compliant ecommerce stack, a better split is:

### A. `trevo_commerce_core`

Purpose:

- catalog
- collections
- search
- cart
- wishlist
- customer auth and profile
- checkout orchestration
- order placement APIs
- reviews

Move here from the current app:

- `api_logic/auth.py`
- `api_logic/profile.py`
- `api_logic/shop.py`
- `api_logic/search.py`
- `api_logic/cart.py`
- `api_logic/checkout.py`
- `api_logic/order.py`
- `api_logic/review_api.py`
- `api_logic/collections.py`
- `api_logic/contact.py`
- `api_logic/legal.py` only if legal pages remain storefront-owned
- core ecommerce doctypes like cart, wishlist, review, collections, search analytics

### B. `trevo_commerce_payments_nepal`

Purpose:

- payment gateway integrations
- gateway configuration
- payment callback verification
- payment logs
- settlement references
- payment status normalization across COD, bank transfer, eSewa, Khalti, and future gateways

Move here:

- `api_logic/payment_controller.py`
- `api_logic/payments.py`
- payment portal pages under `www/payment`
- `Payment Log`
- `Order Payments Table`
- payment account setup helpers

Why separate it:

- payment integrations change frequently
- gateway credentials and callback logic are sensitive
- this app can be reused across multiple commerce implementations

### C. `trevo_commerce_ops`

Purpose:

- pick lists
- fulfilment handover
- courier settlement
- operational dashboards
- low stock and order processing reports
- flagging and exception handling

Move here:

- `api_logic/fulfilment.py`
- operational parts of `api_logic/config.py`
- courier settlement doctypes
- sales order flag doctypes
- reports and command-center workspace assets

Why separate it:

- operations teams need desk tools that evolve differently from storefront APIs
- fulfilment logic should stay independent from branding and payment UI concerns

### D. `trevo_commerce_compliance_nepal`

Purpose:

- CBMS and IRD-specific integrations
- Nepal fiscal safeguards
- invoice sync audit trail
- compliance status and error logs
- future VAT, fiscal numbering, and audit requirements that apply to ecommerce transactions

Move here:

- `api_logic/cbms.py`
- `CBMS Sync Log`
- CBMS-related settings currently inside `Ecommerce Settings`
- future fiscal reports and compliance dashboards

Why separate it:

- compliance should be optional but strict
- accounting-impacting logic needs its own release discipline
- this is the cleanest place to document ledger behavior

### E. `trevo_whitelabel`

Purpose:

- branding
- logos
- CSS and JS theme injection
- site header/footer configuration
- homepage content blocks
- white-label text replacements

Move here:

- `branding.py`
- `inject_branding.py`
- theme assets under `public`
- `Site Config`, `Homepage Config`, navigation, footer, homepage child tables

Why separate it:

- branding should not be deployed as part of compliance or order logic
- this allows one commerce core to support multiple brands cleanly

## 5. Shared Base App We Should Keep

### `nepali_date_bridge`

This should remain a small shared utility app and stay independent.

Role:

- AD <-> BS conversion APIs
- date widgets and bridge helpers
- shared Nepal date foundation for ecommerce, HR, and accounting apps

This app is a good candidate to remain reusable across the whole stack.

## 6. Apps That Should Come Later, Not Inside Ecommerce

These should not be mixed into the ecommerce core:

- `trevo_hr_nepal`
- `trevo_accounting_nepal`
- `trevo_cbms_extensions` if compliance grows large enough to split again

That keeps ecommerce delivery practical while still giving you a long-term suite architecture similar in coverage to `nepal-compliance`, but much cleaner.

## 7. License Decision

`yarsa/nepal-compliance` is GPL-3.0 licensed.

That means:

- studying the product scope is fine
- studying architecture and module boundaries is fine
- reusing ideas and writing your own implementation is fine
- copying their code into your commercial proprietary app is risky and can trigger GPL obligations

Recommended rule for this workspace:

- use the reference repo for product thinking, naming ideas, report categories, and compliance checklists
- do not copy source code, report SQL, DocType JSON, or templates directly

## 8. Documentation Standard We Should Enforce Per App

Every real app should have:

- `README.md`
- `API_REFERENCE.md`
- `walkthrough.md`
- `IMPLEMENTATION_PLAN.md`
- `LEDGER_IMPACT.md` when the app creates, changes, settles, or reverses accounting entries

Practical rule:

- `LEDGER_IMPACT.md` is mandatory for payments, compliance, accounting, settlement, return, refund, and invoice-related apps
- `LEDGER_IMPACT.md` can be omitted for pure UI or branding apps

## 9. Suggested Implementation Order

1. Stabilize `denimnation_ecommerce` as the temporary source app and document what belongs where.
2. Keep `nepali_date_bridge` as the shared Nepal date utility.
3. Extract `trevo_commerce_payments_nepal`.
4. Extract `trevo_commerce_compliance_nepal`.
5. Extract `trevo_whitelabel`.
6. Extract `trevo_commerce_ops`.
7. Rename or rebuild `trevo_commerce_core` from the remaining ecommerce logic.
8. After commerce is stable, start separate HR and accounting apps.

## 10. Immediate Working Rule

For the next implementation steps, we should treat the current `denimnation_ecommerce` repo as the source of truth, but every new change should be classified into one of the smaller target apps above before we code it.
