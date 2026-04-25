# trevo_commerce_compliance_nepal Ledger Impact

## This App Affects Ledger-Adjacent State By

- controlling whether invoice flows are considered fiscally valid
- recording CBMS sync state
- supporting tax and audit trail expectations for Nepal commerce

## Primary Concerns

- sales invoice compliance state
- return and cancellation sync behavior
- tax guardrails around discounts and effective line values
- auditability of fiscal failures

## Required Controls

- no silent compliance failures
- sync attempts must be logged
- cancellation and return behavior must be explicitly documented
- any fiscal block should provide operator-readable reasons
