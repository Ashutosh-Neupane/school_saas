# Trevo System Guide

This guide explains how and why the future Trevo Cloud suite should be built from the current `denimnation_ecommerce` source app.

## 1. Why We Are Changing The Shape

The current ecommerce app already contains many of the right business features:

- storefront auth and profile flows
- product discovery and collections
- cart, checkout, and promotions
- B2B pricing and credit controls
- payment gateway integration
- fulfilment handover and pick-list tooling
- courier settlement
- CBMS integration
- CMS and branding
- dashboard and reporting

The problem is not missing functionality. The problem is ownership.

Today one app owns too many answers to too many different questions:

- What does the customer see?
- How is a payment verified?
- How do we satisfy Nepal compliance?
- How do we generate fulfilment documents?
- How do we brand the site for multiple clients?
- Where do operational reports live?

That creates three failures:

1. a small change has a large blast radius
2. documentation becomes hard to keep trustworthy
3. release quality drops because there is no clean boundary to test

The Trevo direction fixes the shape before it tries to add more code.

## 2. What We Keep From The Current System

We are not throwing away the current app. We are using it as a source inventory.

We keep:

- existing business requirements
- existing API behavior that already matches the intended storefront
- the working tests as evidence of feature scope
- the Nepal date bridge as reusable infrastructure

We do not keep the current app boundary as the final product boundary.

## 3. The Most Important Design Rule

The system must not have a god app or a god settings DocType.

A god app causes:
- slow onboarding
- accidental coupling
- test fragility
- impossible release ownership

A god settings DocType causes:
- unclear ownership
- migration pain
- dangerous permission scope
- surprise side effects

The future Trevo suite should prefer many focused settings documents over one mega-settings document.

## 4. Target App Model

### `trevo_commerce_core`

This is the customer-facing business engine.

It should own:
- customer sign-up and login support
- profile and delivery context
- cart
- wishlist
- search
- collections
- storefront product read APIs
- checkout validation
- order creation
- review submission and lookup

It should not know how eSewa signs payloads or how CBMS is synchronized. It should publish integration points for those domains.

### `trevo_commerce_payments_nepal`

This is the payment orchestration app.

It should own:
- gateway credentials and toggles
- gateway request builders
- callback verification
- payment state normalization
- payment logs
- refund and failure state modeling
- handoff to invoice/settlement flows

The main benefit of this app is release isolation. Payment integrations change often, carry security risk, and need their own logs and tests.

### `trevo_commerce_compliance_nepal`

This is the Nepal fiscal control app for commerce.

It should own:
- CBMS credentials
- connection status
- invoice sync logic
- compliance logs
- fiscal validation behavior
- reports and desk shortcuts for finance/compliance operators

This app should be strict, heavily documented, and explicit about ledger implications.

### `trevo_commerce_ops`

This is the back-office fulfilment and settlement app.

It should own:
- pick-list work
- fulfilment transitions
- sales order flagging
- low-stock operations
- courier settlement batches
- warehouse-facing dashboards and reports

This keeps warehouse and operations work from being tangled with public storefront APIs.

### `trevo_whitelabel`

This app should own presentation customization only.

It should own:
- logos and brand assets
- navigation structure
- homepage structure
- footer and legal navigation placement
- client-specific text or style injection

It should not own payment logic or compliance logic.

### `trevo_hr_nepal`

This should come later, once commerce is stable. It will own Nepal HR-specific compliance logic and should share the Nepali date bridge.

### `trevo_accounting_nepal`

This should also come later. It should own general Nepal accounting compliance outside commerce-specific flows.

## 5. Dependency Discipline

Dependencies should flow inward toward shared infrastructure, not sideways across random apps.

Good:
- commerce core -> nepali date bridge
- payments -> commerce core
- compliance -> commerce core
- ops -> commerce core
- whitelabel -> commerce core extension points

Bad:
- whitelabel -> payments internals
- compliance -> homepage rendering
- ops -> customer OTP logic

If an app needs many internals from another app, the boundary is probably wrong.

## 6. Proposed Settings Split

The current `Ecommerce Settings` mixes too much. The future system should split it like this:

### `Trevo Commerce Core Settings`

Fields moved here:
- guest checkout
- coupons enabled
- minimum order amount
- delivery charge rules
- delivery types
- search settings
- B2B price-list selectors
- B2B minimum order amount
- abandoned-cart defaults when storefront-owned
- calendar mode if customer-facing storefront depends on it

### `Trevo Payment Nepal Settings`

Fields moved here:
- allowed payment methods
- default payment method
- default online gateway
- payment sandbox mode
- payment portal URLs
- eSewa credentials and base URL
- Khalti credentials and base URL
- gateway return URL compatibility field
- payment expiry hours
- income and fallback account mappings that directly support payment posting

### `Trevo Commerce Compliance Settings`

Fields moved here:
- enable CBMS
- CBMS connection status
- CBMS API URL
- PAN number
- fiscal year
- username
- password
- sandbox mode
- VAT-rate guardrails and other fiscal validation fields

### `Trevo Commerce Ops Settings`

Fields moved here:
- ecommerce warehouse
- low-stock threshold
- backorders
- courier settlement defaults
- pick/fulfilment workflow flags

### `Trevo Whitelabel Settings`

Fields moved here:
- brand names and logos
- default website sections
- navigation presets
- theme injection toggles

## 7. Extracting The Existing Code

The current extraction should happen in an order that reduces risk.

### Phase 1: Document The Truth

Before moving code, document:
- current APIs
- current hooks
- current DocTypes
- current reports
- current settings fields
- current financial side effects

This phase is already partially present and is extended in this workspace.

### Phase 2: Split The Payment Boundary First

Payments are a good first extraction because:
- they are already conceptually separate
- they involve sensitive keys and callback flows
- they have clear logs and external dependencies
- they do not need to own catalog rendering

### Phase 3: Split Compliance

Compliance should be extracted next because:
- it has the strongest legal and audit requirements
- it benefits from dedicated docs and tests
- it should not be changed casually alongside storefront UI work

### Phase 4: Split Whitelabel

Branding is highly reusable but also highly distracting when mixed into business logic.

### Phase 5: Split Ops

Operations should then be carved out once payments and compliance are no longer muddying the same app boundary.

### Phase 6: Rename The Remaining Core

What remains should then be intentionally renamed and cleaned as `trevo_commerce_core`.

## 8. Ledger Thinking

The future suite needs very clear accounting ownership. A simple rule helps:

- if a feature changes payment state, it belongs in payments
- if a feature changes fiscal legality or invoice sync state, it belongs in compliance
- if a feature changes fulfilment and settlement workflow, it belongs in ops
- if a feature only influences the customer storefront before financial posting, it belongs in core

This does not mean one app performs all ERPNext posting itself. It means one app must clearly own the policy, logs, and documentation for the effect.

## 9. Public API Shape

The existing API style is already usable:

- whitelisted Frappe methods
- standardized response envelopes
- domain helper modules behind top-level API functions

The Trevo version should improve this by grouping public methods by app:

- core app exposes storefront and order APIs
- payments app exposes gateway initiation and verification APIs
- compliance app exposes status/test/log APIs
- ops app exposes pick, fulfilment, and settlement APIs
- whitelabel app exposes site configuration APIs if required

This makes API reference files much easier to trust.

## 10. Hooks Discipline

Hooks should become smaller and more honest.

Today one hooks file wires together:
- dashboard setup
- demo data
- payment accounts
- branding repaint
- Trevo rebrand tasks
- order, invoice, item, legal, and settings events

In the Trevo system:
- each app should register only the hooks for the domain it owns
- install hooks should be domain-local
- scheduled tasks should stay close to the owner app

This reduces migration surprises.

## 11. Testing Strategy

The suite should have three layers of tests.

### Architecture tests

These tests verify:
- every app has the required docs
- ledger-impact docs exist where required
- the architecture manifest stays complete

These are lightweight and run without a Frappe site.

### Domain tests

These tests verify:
- payment gateway behavior
- compliance validations
- checkout and order flow
- fulfilment and settlement transitions

These usually run inside bench/site context.

### Integration tests

These tests verify:
- order to payment to invoice transitions
- payment failure cleanup
- compliance sync lifecycle
- courier settlement lifecycle

These are slower and should be used on the more stable extracted boundaries.

## 12. Documentation Rules

Every app should answer five things:

1. what it owns
2. what it does not own
3. what public surfaces it exposes
4. what side effects it causes
5. what future work is intentionally postponed

That is why each app blueprint now has:
- `README.md`
- `API_REFERENCE.md`
- `walkthrough.md`
- `IMPLEMENTATION_PLAN.md`
- `LEDGER_IMPACT.md` when it changes financial or fiscal state

## 13. Nepal Compliance Without GPL Reuse

The legal rule for this workspace is simple:

We may learn from Nepal Compliance's:
- product decomposition
- checklist coverage
- naming direction
- report/setup mindset

We may not import its implementation into a proprietary product by copy-paste.

So the Trevo implementation should be:
- independently written
- independently documented
- independently tested

## 14. What Success Looks Like

The future system is successful if:

- a payment bug can be fixed without touching homepage code
- a CBMS release can happen without touching cart code
- a new client brand can be launched without touching gateway verification
- operations can evolve pick-list tooling without changing customer auth
- HR and accounting can be added later without bloating commerce

That is the real reason for the split. It is not about making more folders. It is about making change safer.
