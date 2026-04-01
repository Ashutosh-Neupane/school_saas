# Implementation Recommendation

This document gives a practical recommendation for how `denimnation_ecommerce` should handle stock, abandoned carts, and accounting.

It is written to match the current app direction in:
- `/Users/ashutoshneupane/Desktop/School_saas/denimnation_ecommerce/LEDGER_IMPACT.md`
- `/Users/ashutoshneupane/Desktop/School_saas/denimnation_ecommerce/ACCOUNTING.md`

## Recommendation

Do not use long-lived cart reservation.

For this app, the best model is:
- Cart is an intent, not a stock lock.
- Stock is checked on add-to-cart.
- Stock is rechecked on cart refresh and checkout.
- Real reservation starts only when the order is placed and a `Sales Order` is submitted.
- Financial accounting starts only at `Delivery Note`, `Sales Invoice`, and `Payment Entry` stages.

This avoids the biggest abandoned-cart problem: stock getting blocked by users who never complete checkout.

## Why Cart Reservation Is Risky

If you reserve stock when an item is added to cart:
- abandoned carts can freeze sellable stock
- popular items can appear out of stock even when nobody is truly buying them
- cleanup jobs become mandatory
- expiry edge cases appear when users refresh, log in on another device, or return after a long gap
- customer support becomes harder because the stock number no longer matches physical reality or warehouse reservation reality

For a Frappe-based ecommerce app, this usually adds a lot of operational complexity before it adds real business value.

## Recommended Stock Model

### Phase 1: Product Listing and Product Detail

Frontend should display live stock from backend responses such as:
- `remaining_qty`
- `in_stock`
- optional future flag: `low_stock`

This stock should come from current warehouse/bin availability and not from stale frontend state.

### Phase 2: Add to Cart

When the user adds to cart:
- validate requested quantity against current available stock
- allow the add only if stock is available
- return the refreshed cart payload from the backend
- show a message like `Stock is confirmed again at checkout`

Important:
- do not create `Stock Reservation Entry`
- do not hit stock ledger
- do not hit general ledger

### Phase 3: Cart Refresh

Whenever cart is opened or quantity changes:
- recompute `remaining_qty`
- flag rows with `exceeds_stock = 1` if stock dropped after the item was added
- block checkout until quantity is reduced or stock is replenished

This gives a truthful customer experience without over-reserving inventory.

### Phase 4: Checkout and Order Placement

At checkout:
- revalidate stock one more time
- create and submit `Sales Order`
- create `Stock Reservation Entry` at this point only

This is the right place for the digital stock lock, because the customer has actually committed to the order.

### Phase 5: Fulfilment

When warehouse starts fulfilment:
- convert the `Sales Order` reservation into the picking/fulfilment flow
- cancel or consume the reservation when `Pick List` is created as per your current design

### Phase 6: Dispatch and Billing

When `Delivery Note` is submitted:
- stock ledger is hit
- inventory leaves the warehouse
- COGS can be recognized if perpetual inventory is enabled

When `Sales Invoice` is submitted:
- revenue is recognized
- tax is recognized
- debtor/advance/POS clearing logic is applied

## What Large Ecommerce Platforms Usually Do

This part is an implementation inference, not a claim about any single company's exact internal code.

Large platforms such as Amazon-like and Daraz-like marketplaces typically do not let ordinary cart adds block stock for a long period.

The common pattern is:
- add to cart is soft
- checkout/payment is hard
- allocation happens close to order placement, payment success, or warehouse wave planning

Why they do this:
- carts are abandoned frequently
- users keep items in cart for days
- marketplace inventory changes very fast
- aggressive cart reservation causes fake stockouts and poor conversion

Some large systems do use short-lived reservation, but usually only in narrower situations:
- during payment authorization
- during checkout finalization
- for flash-sale or limited-drop inventory
- for ticketing or very scarce stock

That is why the safest recommendation for your app is:
- no reservation at cart stage
- strong validation at add-to-cart, cart refresh, and checkout
- real reservation only after `Sales Order`

## Accounting Recommendation

Accounting should follow legal and operational events, not browsing behavior.

### Cart

At cart stage:
- no GL entry
- no stock ledger entry
- no revenue
- no liability

Cart is only shopping intent.

### Optional Cart Hold

Even if you later add a short checkout hold:
- still no GL entry
- still no stock ledger movement

It is only an operational availability control, not an accounting event.

### Sales Order

At `Sales Order` stage:
- operational reservation is allowed
- still no GL entry
- still no revenue recognition

`Sales Order` is a commercial commitment, not yet the revenue event.

### Delivery Note

At `Delivery Note` stage:
- stock ledger moves
- inventory asset decreases
- COGS is recognized if perpetual inventory is enabled

This is the physical goods movement event.

### Sales Invoice

At `Sales Invoice` stage:
- revenue is recognized
- output tax is recognized
- customer receivable or advance settlement is recognized

This is the accounting sales event.

### Payment and Courier Settlement

For prepaid gateways:
- allocate advance against invoice

For COD:
- use debtor or clearing logic until courier settles

For courier remittance:
- move value through a clearing account
- recognize courier charges separately
- settle bank receipt against clearing

This matches the logic already described in `/Users/ashutoshneupane/Desktop/School_saas/denimnation_ecommerce/ACCOUNTING.md`.

## Recommended Implementation for `denimnation_ecommerce`

### Keep

- stock check on add-to-cart
- stock check on order placement
- `remaining_qty`, `in_stock`, and `exceeds_stock` in cart/product APIs
- reservation at `Sales Order`
- stock movement at `Delivery Note`
- accounting at `Sales Invoice` and payment settlement stages

### Improve

- always refresh cart from backend after every quantity update
- show clearer frontend warnings for low stock and stock changes
- block checkout if any cart row has `exceeds_stock = 1`
- show exact available quantity in checkout error messages
- add a small stock status note in API docs so frontend never trusts cached quantities

### Avoid

- reserving stock for abandoned carts
- creating GL entries before invoice/payment events
- reducing stock ledger on cart or checkout draft states

## If You Want a Middle Ground Later

If someday you want stronger protection without full cart reservation, use a checkout-stage hold:
- create a very short hold only after user clicks `Place Order` or enters payment
- expire it quickly if payment fails
- keep it operational only, not financial

This is much safer than open-ended cart reservation.

## Final Recommendation

For your app, the best design is:

1. Cart stays soft.
2. Checkout validates again.
3. `Sales Order` creates reservation.
4. `Delivery Note` moves stock.
5. `Sales Invoice` and settlement create accounting impact.

That gives you:
- fewer abandoned-cart stock problems
- simpler warehouse logic
- cleaner accounting
- behavior that is closer to how large ecommerce systems usually operate
