# trevo_whitelabel Walkthrough

## Internal Flow

1. storefront requests site and homepage configuration
2. app resolves brand assets and layout content
3. frontend renders client-specific navigation, footer, and homepage sections

## Internal Objects

- site config
- homepage config
- brand assets
- navigation and footer child tables

## Why This Boundary Exists

Branding changes frequently and should be deployable without touching checkout, payment verification, or compliance logic.
