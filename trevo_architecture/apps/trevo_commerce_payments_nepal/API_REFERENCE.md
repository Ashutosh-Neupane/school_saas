# trevo_commerce_payments_nepal API Reference

## Public API Groups

- gateway availability
- payment initiation
- payment verification
- payment callback handling
- payment status lookup

## Expected Endpoints

- `get_payment_gateways`
- `initiate_payment_gateway`
- `verify_payment_gateway`
- `esewa_payment_success`
- `esewa_payment_failure`

## Auth Rules

- initiation may be storefront-driven
- callback endpoints allow gateway traffic
- manual support and reconciliation endpoints require authenticated desk roles

## Important Side Effects

- updates order payment state
- writes payment logs
- can trigger invoice-ready transitions
- can release or preserve reservations depending on result
