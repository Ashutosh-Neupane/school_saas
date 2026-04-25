# trevo_commerce_compliance_nepal Walkthrough

## Internal Flow

1. commerce transaction reaches an invoice-ready point
2. compliance rules evaluate whether the document is fiscally valid
3. CBMS sync is attempted when enabled
4. success or failure is logged
5. support and finance users inspect logs and retry if appropriate

## Internal Objects

- compliance settings
- CBMS sync log
- fiscal validation helpers

## Why This Boundary Exists

Compliance behavior has a different release rhythm, different support audience, and different legal risk than storefront behavior. It needs its own ownership and documentation.
