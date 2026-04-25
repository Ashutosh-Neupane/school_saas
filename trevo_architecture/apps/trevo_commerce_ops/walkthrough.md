# trevo_commerce_ops Walkthrough

## Internal Flow

1. operations team requests fulfilment-ready ecommerce orders
2. pick lists are created or reviewed in bulk
3. fulfilment documents are generated from pick context
4. courier settlement files are processed later for collections and fee reconciliation

## Internal Objects

- pick-list automation helpers
- settlement batch and rows
- sales order flag rules
- low-stock and unfulfilled reports

## Why This Boundary Exists

Operations work is highly desk-oriented and changes for warehouse realities, not storefront product decisions. It deserves its own lifecycle.
