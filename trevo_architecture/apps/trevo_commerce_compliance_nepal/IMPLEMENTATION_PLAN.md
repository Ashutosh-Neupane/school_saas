# trevo_commerce_compliance_nepal Implementation Plan

## Done

- target ownership defined
- source compliance module identified
- documentation baseline created

## In Progress

- separate CBMS fields from `Ecommerce Settings`
- define fiscal-validation extension points instead of embedding them inside checkout helpers

## Pending

- create `Trevo Commerce Compliance Settings`
- move CBMS APIs and logs into the new app
- add compliance dashboards and retry support flow
- expand ledger and tax scenarios in tests

## Risks

- current discount logic and checkout logic may depend on inline CBMS checks
- invoice sync timing needs careful verification during extraction
