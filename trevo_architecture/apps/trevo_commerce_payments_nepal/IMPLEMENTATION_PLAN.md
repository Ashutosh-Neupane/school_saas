# trevo_commerce_payments_nepal Implementation Plan

## Done

- target ownership defined
- payment modules and doctypes identified
- ledger-impact expectations documented

## In Progress

- isolate gateway credentials from `Ecommerce Settings`
- classify current payment hooks and callback pages

## Pending

- create `Trevo Payment Nepal Settings`
- move payment APIs into app-local namespaces
- isolate payment logs and payment-table schema ownership
- add payment reconciliation and refund roadmap

## Risks

- existing order flow may assume payment helpers live inside the main commerce app
- payment posting behavior depends on ERPNext account setup consistency
