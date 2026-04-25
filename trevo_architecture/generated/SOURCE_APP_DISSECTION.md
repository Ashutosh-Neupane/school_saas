# Source App Dissection

## Denimnation Ecommerce Intent

`denimnation_ecommerce` is trying to be a full storefront, payments app, compliance app, ops app, CMS app, and brand layer at the same time.

### Key Signals
- api_logic: 25
- dashboard_chart: 3
- doctype: 42
- number_card: 4
- public: 5
- report: 5
- workspace: 1
- www: 24

### Extraction Pressure Points
- `Ecommerce Settings` must be split because it mixes storefront, gateways, accounts, CBMS, warehouse, and branding-adjacent behavior.
- `www/payment` should move fully into the payments app.
- fulfilment and settlement assets belong in ops, not in storefront core.
- CMS and homepage/legal/navigation assets belong in whitelabel.

## Nepal Compliance Reference Intent

`nepal_compliance_reference` is trying to make ERPNext and HRMS legally usable in Nepal through focused settings, overrides, reports, workspaces, and date utilities.

### Useful Patterns To Reuse Conceptually
- focused compliance settings doctypes instead of dumping everything into one ecommerce settings document
- override core ERPNext doctypes when compliance changes behavior of native documents
- separate `api`, `overrides`, `custom_code`, `report`, `workspace`, and `public` concerns clearly
- build Nepal-specific desk surfaces so finance and HR users can see compliance state directly

### Do Not Reuse Directly
- DocType JSON
- Python implementation
- SQL/report definitions
- templates and print formats

## Proposed Trevo Ownership Summary
### reference_only
- Why: Pattern source only. Never copy GPL implementation directly.
- Denimnation surfaces: 0
- Reference patterns: 40

### review_required
- Why: Ambiguous or low-signal source that needs manual review during extraction.
- Denimnation surfaces: 2
- Reference patterns: 0

### split_required
- Why: Source surface must be broken apart before extraction because current ownership is mixed.
- Denimnation surfaces: 2
- Reference patterns: 0

### trevo_accounting_nepal
- Why: Reserved for future Nepal accounting compliance work.
- Denimnation surfaces: 0
- Reference patterns: 3

### trevo_commerce_compliance_nepal
- Why: Owns Nepal fiscal and CBMS-specific compliance behavior.
- Denimnation surfaces: 2
- Reference patterns: 2

### trevo_commerce_core
- Why: Owns customer-facing commerce behavior and core transaction orchestration.
- Denimnation surfaces: 40
- Reference patterns: 0

### trevo_commerce_ops
- Why: Owns fulfilment, pick-list, settlement, and operational dashboards.
- Denimnation surfaces: 13
- Reference patterns: 0

### trevo_commerce_payments_nepal
- Why: Owns gateway integration, payment state, and settlement-ready payment tracking.
- Denimnation surfaces: 25
- Reference patterns: 0

### trevo_whitelabel
- Why: Owns theme, navigation, homepage, legal content presentation, and brand assets.
- Denimnation surfaces: 25
- Reference patterns: 0
