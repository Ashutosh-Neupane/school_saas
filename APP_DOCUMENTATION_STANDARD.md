# App Documentation Standard

Every app in this workspace should ship with a consistent documentation set.

## Required Files

### `README.md`

Must answer:

- what the app does
- who uses it
- major features
- install steps
- dependencies
- setup checklist

### `API_REFERENCE.md`

Must answer:

- public endpoints
- request and response shape
- auth requirements
- validation rules
- error behavior
- important side effects

### `walkthrough.md`

Must answer:

- how the app works internally
- important flows from request to document change
- cache, hooks, scheduler, and background jobs
- where customization points live

### `IMPLEMENTATION_PLAN.md`

Must answer:

- what is already done
- what is in progress
- what is pending
- sequencing of future work
- risks or dependencies

### `LEDGER_IMPACT.md`

Required when an app touches accounting or financial state.

Must answer:

- which documents create ledger entries
- when entries are posted
- when entries are reversed
- payment and refund impact
- settlement impact
- tax and compliance impact
- failure and exception scenarios

## Minimum Quality Rules

- write for maintainers, not just for the original author
- explain both what and why
- include concrete document names and flows
- keep terminology consistent across all apps
- update docs in the same change that updates behavior
- do not let one document pretend to own multiple unrelated business domains
- every ledger-impact statement should say which ERP documents are touched
- every API reference should identify whether the endpoint is guest, authenticated, desk-only, or callback-only

## App Categories And Expected Docs

- `trevo_commerce_core`: all files except `LEDGER_IMPACT.md` only if there is no direct accounting effect
- `trevo_commerce_payments_nepal`: all files including `LEDGER_IMPACT.md`
- `trevo_commerce_compliance_nepal`: all files including `LEDGER_IMPACT.md`
- `trevo_commerce_ops`: all files, plus `LEDGER_IMPACT.md` if settlement or invoicing is included
- `trevo_whitelabel`: `README.md`, `walkthrough.md`, `IMPLEMENTATION_PLAN.md`; API and ledger docs only if the app exposes APIs or accounting effects
- `trevo_hr_nepal`: all files including `LEDGER_IMPACT.md` if payroll postings are included
- `trevo_accounting_nepal`: all files including `LEDGER_IMPACT.md`

## Boundary Rules

- do not create a god settings DocType that mixes storefront, payment, compliance, branding, HR, and accounting fields
- keep app hooks focused on the app's real ownership
- keep logs, reports, and settings inside the app that owns the underlying business truth
