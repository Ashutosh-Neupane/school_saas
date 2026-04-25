# trevo_commerce_core API Reference

## Public API Groups

- auth
- profile
- cart
- wishlist
- catalog
- collections
- checkout
- orders
- reviews
- contact

## Expected Endpoints

- `sign_up`
- `verify_otp`
- `login`
- `forgot_password`
- `get_profile`
- `get_cart`
- `add_to_cart`
- `get_products`
- `get_product`
- `calculate_cart_totals`
- `validate_checkout`
- `place_order`
- `get_orders`
- `get_order`

## Auth Rules

- guest access for read-heavy storefront endpoints
- authenticated access for profile and order history
- payment verification lives outside this app

## Important Side Effects

- order placement creates or updates ecommerce sales documents
- checkout validation can block invalid B2B credit paths
- no gateway verification is performed here
