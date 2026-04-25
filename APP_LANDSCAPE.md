# Trevo App Landscape

This file answers one simple question: what does each app do, and why does it exist as its own app?

## Current Source Apps

### `denimnation_ecommerce`

Purpose:
- current ecommerce source app
- owns the existing APIs, storefront logic, operations tooling, payments, branding, and CBMS logic

Why it cannot stay as-is:
- it mixes storefront, operations, compliance, payment integration, branding, and reporting
- `Ecommerce Settings` already acts like a god settings document
- release risk is too high because small changes touch unrelated domains

### `nepali_date_bridge`

Purpose:
- reusable AD/BS conversion utilities
- Nepal-specific date display and API helpers

Why it stays separate:
- date logic is shared infrastructure
- commerce, HR, and accounting can all depend on it without coupling to each other

## Target Trevo Apps

### `trevo_commerce_core`

Owns:
- customer auth
- profile
- cart
- wishlist
- product browsing
- catalog and collections
- search
- checkout validation
- order creation orchestration
- review and contact flows

Does not own:
- gateway-specific payment logic
- CBMS and IRD integration
- courier settlement
- branding and white-label assets
- HR and accounting product areas

### `trevo_commerce_payments_nepal`

Owns:
- eSewa integration
- Khalti integration
- COD and bank-transfer normalization
- callback verification
- payment state transitions
- payment logs
- settlement-ready payment records

Does not own:
- catalog and storefront browsing
- CBMS invoice sync
- homepage/site branding

### `trevo_commerce_compliance_nepal`

Owns:
- CBMS integration
- IRD sync logs
- fiscal validation guardrails
- Nepal tax and invoice compliance extensions for commerce
- auditability around fiscal sync state

Does not own:
- payment gateway initiation
- order-picking operations
- storefront theme and CMS

### `trevo_commerce_ops`

Owns:
- pick-list tooling
- fulfilment workflows
- sales order flagging
- low-stock and fulfilment reporting
- courier settlement and operational exception handling

Does not own:
- storefront page delivery
- payment callback verification
- CBMS integration logic

### `trevo_whitelabel`

Owns:
- logos
- color system and frontend brand assets
- homepage blocks
- navigation and footer structures
- legal-page presentation ownership when site-specific
- text replacement and brand injection

Does not own:
- stock and order logic
- payment verification
- compliance sync

### `trevo_hr_nepal`

Owns:
- Nepal HR compliance features
- payroll-related Nepal rules when implemented
- leave, attendance, and statutory deductions under Nepal-specific rules

Does not own:
- ecommerce storefront
- payments
- generic site theming

### `trevo_accounting_nepal`

Owns:
- Nepal accounting compliance extensions
- VAT reports and fiscal accounting reports
- ledger controls that are not commerce-specific
- shared statutory accounting behaviors

Does not own:
- product catalog
- website CMS
- gateway checkout UX

## Dependency Shape

- `trevo_commerce_core` depends on `nepali_date_bridge`
- `trevo_commerce_payments_nepal` depends on `trevo_commerce_core`
- `trevo_commerce_compliance_nepal` depends on `trevo_commerce_core` and may integrate with `trevo_accounting_nepal` later
- `trevo_commerce_ops` depends on `trevo_commerce_core`
- `trevo_whitelabel` depends on `trevo_commerce_core` for extension points, not business ownership
- `trevo_hr_nepal` depends on `nepali_date_bridge`
- `trevo_accounting_nepal` depends on `nepali_date_bridge`

## Ownership Rule

If a feature needs one sentence to describe its purpose, it should also have one app that clearly owns it. If ownership is ambiguous, the feature is not ready to implement.
