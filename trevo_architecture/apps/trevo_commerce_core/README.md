# trevo_commerce_core

## What This App Does

This app becomes the main customer-facing commerce engine for Trevo.

It owns:
- catalog browsing
- collections
- search
- customer auth and profile
- cart and wishlist
- checkout validation
- order placement
- review and contact flows

## Who Uses It

- storefront customers
- ecommerce product owners
- frontend teams integrating with the commerce APIs
- support teams tracing customer journey issues

## Key Features

- clean public storefront API surface
- B2C and B2B-aware checkout validation
- consistent pricing and promotion orchestration
- reusable order placement entry points
- domain ownership kept separate from payments and compliance

## Dependencies

- `nepali_date_bridge`
- Frappe / ERPNext commerce foundations

## Setup Checklist

1. install the app
2. configure core storefront settings
3. configure delivery and search defaults
4. connect payments and compliance apps if enabled
5. run storefront smoke tests
