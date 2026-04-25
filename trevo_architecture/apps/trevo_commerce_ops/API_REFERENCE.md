# trevo_commerce_ops API Reference

## Public API Groups

- fulfilment queue lookup
- bulk pick-list generation
- fulfilment document generation
- low-stock reporting
- settlement processing support

## Expected Endpoints

- `get_ecommerce_orders_to_process`
- `create_bulk_ecommerce_picklists`
- `create_fulfilment_docs`
- `get_generated_docs`
- `trigger_bulk_pdf_generation`
- `get_bulk_pdf_status`
- `get_low_stock_items`

## Auth Rules

- desk-only by default
- warehouse and operations roles should be explicit

## Important Side Effects

- creates pick-related documents
- generates delivery and invoice documents
- processes courier settlement batches
- influences stock and settlement workflows
