# trevo_commerce_payments_nepal Walkthrough

## Internal Flow

1. storefront asks which gateways are available
2. app builds gateway-specific initiation payload
3. customer is redirected or hosted by the gateway
4. callback or verification endpoint confirms result
5. app normalizes success, pending, and failure states
6. logs are written for support and reconciliation

## Internal Objects

- payment settings
- payment log
- order payment rows
- gateway callback pages

## Why This Boundary Exists

Credentials, verification logic, and callback security concerns should not live in the same app as homepage blocks and catalog APIs.
